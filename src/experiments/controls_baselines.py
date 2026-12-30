"""Action A16: the baselines under the same three protocols as our detectors (rq2_controls).

RQ2 scored QAE++ and the output-based detectors only in the training-set setting (P1), where poisoned
samples are other digits and "this is not a 0" already helps. Plan section 5f asks for the copies each
detector needs to reach AUC 0.95, for each F*. So every baseline is scored here on exactly the sets of
rq2_controls.build_sets:

  P1  neg (clean target-labelled samples) vs trig (poisoned samples)
  C0  neg vs src (the poisoned samples' source images, no trigger): class mismatch only
  P2  src vs trig: the trigger only; one-class detectors use a trusted set of ALL classes

Detectors (budgets S = 16 ... 4,096 copies per input, plus exact):
  * QAE++ (Andrews, Sanjaya & Mishra, IEEE QCE 2026): fidelity only (S copies) and full score (2S copies),
    latent size k as chosen in the run's RQ2, two training sets:
      "as designed: clean training set" (all classes, from RQ2, rq2/qae_clean_k{k}.pt): every protocol;
      "trusted set": for P1/C0 the class-0 trusted set (RQ2's rq2/qae_trusted_k{k}.pt); for P2 the same
      number of trusted states of all classes (new: rq2/qae_trustedall_k{k}.pt, same initial parameters and
      the same number of gradient steps as RQ2's trusted QAE).
  * Readout + IF: isolation forest on S-shot estimates of the model's readout observables, fitted on the
    trusted set (class 0 for P1/C0, all classes for P2). Output-based, with a clean reference.
  * QSentry-ICA / -PCA (best d, K; oracle-tuned, as in RQ1) and spectral signature: unsupervised
    pool-level methods, so they are scored on pools at the run's poisoning prevalence (positives
    subsampled to rate / (1 - rate) of the negatives), 5 draws, mean and 95% CI.

    python -m experiments.controls_baselines --run runs/rq3/qnn1_d10_p10_s0_real_F0.9
Writes RUN/rq2/controls_baselines.json.
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np
import torch

from attacks.qsuap import batched
from defenses.anomaly import OneClassDetector
from defenses.baselines import qsentry_best, spectral_signature
from defenses.qae import QAE, qae_scores, train_qae
from defenses.shots import readout_shots
from experiments.metrics import auc, mean_ci, tpr_at_fpr
from experiments.rq2_controls import PROTOCOLS, build_sets
from experiments.task import make_model

N = 8
P1, C0, P2 = PROTOCOLS


def f1(flags, truth):
    tp = np.sum(flags & truth)
    if tp == 0:
        return 0.0
    p, r = tp / flags.sum(), tp / truth.sum()
    return float(2 * p * r / (p + r))


def one_class(neg, pos):
    y = np.r_[np.zeros(len(neg), bool), np.ones(len(pos), bool)]
    s = np.r_[neg, pos]
    return {"AUC": auc(y, s), "TPR@5%FPR": tpr_at_fpr(y, s)}


def pool_level(R_neg, R_pos, rate, draws=5):
    """QSentry (ICA, PCA; oracle d, K) and spectral signature on pools at the poisoning prevalence."""
    n_p = max(2, int(round(rate / (1 - rate) * len(R_neg))))
    rows = {}
    for d in range(draws):
        pick = np.random.default_rng(100 + d).choice(len(R_pos), min(n_p, len(R_pos)), replace=False)
        R = np.r_[R_neg, R_pos[pick]]
        y = np.r_[np.zeros(len(R_neg), bool), np.ones(len(pick), bool)]
        for red in ("ica", "pca"):
            s, flags, _ = qsentry_best(R, y, red, d)
            rows.setdefault(f"QSentry-{red.upper()} (best d,K)", []).append((auc(y, s), tpr_at_fpr(y, s), f1(flags, y)))
        s = spectral_signature(R)
        flags = np.zeros(len(s), bool)
        flags[np.argsort(-s)[: int(round(1.5 * len(pick)))]] = True
        rows.setdefault("Spectral signature", []).append((auc(y, s), tpr_at_fpr(y, s), f1(flags, y)))
    return {name: {m: mean_ci([v[i] for v in vals]) for i, m in enumerate(("AUC", "TPR@5%FPR", "F1"))}
            for name, vals in rows.items()}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--copies", type=int, nargs="*", default=[16, 64, 256, 1024, 4096])
    ap.add_argument("--n-ref", type=int, default=400)
    ap.add_argument("--n-eval", type=int, default=1000)
    ap.add_argument("--pool-all", type=int, default=1000)
    ap.add_argument("--draws", type=int, default=5)
    ap.add_argument("--data-root", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    t0 = time.time()
    args = json.load(open(os.path.join(a.run, "results.json")))["args"]
    args["_run"] = a.run
    seed = args["seed"]
    sets, ix = build_sets(args, a.n_eval, a.pool_all, a.n_ref, a.data_root)
    n_fit = int(0.75 * a.n_ref)
    victim = make_model(args)
    victim.load_state_dict(torch.load(os.path.join(a.run, "victim.pt")))
    victim.eval()
    with torch.no_grad():
        post = {k: batched(lambda x: victim.states(x)[0], v) for k, v in sets.items()}

    # ------------------------------------------------------------ QAE++ models
    rq2 = json.load(open(os.path.join(a.run, "rq2", "results.json")))
    k = rq2["setup"]["qae_k"]
    qdir = os.path.join(a.run, "rq2")

    def load_qae(name):
        q = QAE(N, k, 4)
        q.load_state_dict(torch.load(os.path.join(qdir, name)))
        return q

    p_all = os.path.join(qdir, f"qae_trustedall_k{k}.pt")
    steps = 10 * int(np.ceil(len(ix["Xtr"]) / 64))  # RQ2's rule: same number of gradient steps as "as designed"
    epochs = int(np.ceil(steps / np.ceil(n_fit / 64)))
    if not os.path.exists(p_all):
        torch.manual_seed(seed + k)  # same initial parameters as RQ2's QAEs
        q = QAE(N, k, 4)
        train_qae(q, sets["poolA"][:n_fit], epochs=epochs, seed=seed)
        torch.save(q.state_dict(), p_all)
    qaes = {"as designed: clean training set": {p: load_qae(f"qae_clean_k{k}.pt") for p in PROTOCOLS},
            "trusted set": {P1: load_qae(f"qae_trusted_k{k}.pt"), C0: load_qae(f"qae_trusted_k{k}.pt"),
                            P2: load_qae(f"qae_trustedall_k{k}.pt")}}

    out = {"run": a.run, "setup": {"n_neg": len(sets["neg"]), "n_pos": len(sets["trig"]), "n_fit": n_fit,
                                   "qae_k": k, "qae_trustedall_epochs": epochs, "copies": a.copies,
                                   "pool_level_prevalence": args["rate"], "draws": a.draws,
                                   "qae_full_copies": "2S (S for the trash fidelity, S for the readout)"},
           "results": {}}
    for S in list(a.copies) + [None]:
        key = "exact" if S is None else str(S)
        res = {}
        for tag, by_p in qaes.items():
            sc = {}
            for prot, (neg_k, pos_k) in ((P1, ("neg", "trig")), (C0, ("neg", "src")), (P2, ("src", "trig"))):
                q = by_p[prot]
                s_neg, s_pos = (qae_scores(q, victim, sets[x], S, seed=17) for x in (neg_k, pos_k))
                for part, label in (("fidelity", "QAE++ fidelity only"), ("full", "QAE++ full score")):
                    res.setdefault(f"{label} [{tag}]", {})[prot] = one_class(s_neg[part], s_pos[part])
        R = {x: readout_shots(victim, post[x], S, seed=5) for x in sets}
        d0 = OneClassDetector("iforest", seed=seed).fit(R["pool0"][:n_fit])
        dA = OneClassDetector("iforest", seed=seed).fit(R["poolA"][:n_fit])
        res["Readout + IF (output, clean reference)"] = {
            P1: one_class(d0.score(R["neg"]), d0.score(R["trig"])), C0: one_class(d0.score(R["neg"]), d0.score(R["src"])),
            P2: one_class(dA.score(R["src"]), dA.score(R["trig"]))}
        for prot, (neg_k, pos_k) in ((P1, ("neg", "trig")), (C0, ("neg", "src")), (P2, ("src", "trig"))):
            for name, v in pool_level(R[neg_k], R[pos_k], args["rate"], a.draws).items():
                res.setdefault(name, {})[prot] = v
        out["results"][key] = res
        print(f"copies={key}: " + "; ".join(f"{n.split(' [')[0][:22]}{' [' + n.split(' [')[1][:7] if ' [' in n else ''}"
                                             f" P2={v[P2]['AUC'] if isinstance(v[P2]['AUC'], float) else v[P2]['AUC'][0]:.3f}"
                                             for n, v in res.items()), flush=True)
    out["setup"]["seconds"] = round(time.time() - t0)
    p_out = a.out or os.path.join(a.run, "rq2", "controls_baselines.json")
    json.dump(out, open(p_out, "w"), indent=1)
    print("saved", p_out, f"({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
