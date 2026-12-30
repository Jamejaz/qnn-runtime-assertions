"""Option B, RQ1: reproduce the QS-UAP quantum-state backdoor (Zhao et al. 2026)
and test whether existing output-based defenses detect it.

Stages (each cached in --out, so a rerun skips finished stages):
  1. clean QNN of the victim architecture (clean accuracy; frozen model for stage 2)
  2. QS-UAP trigger generator, Algorithm 1
  3. poison 10% of the training set, train the backdoored victim from scratch
  4. attack metrics: CA, ASR, trigger fidelity
  5. defenses on the backdoored model, from Z-basis readout at several shot budgets:
     (a) training-set setting (QSentry's): find poisoned samples among those labelled 0
     (b) inference setting: clean class-0 test inputs mixed with triggered inputs

Example (paper setting, QNN1 depth 10):
    python -m experiments.rq1_qsuap --arch qnn1 --depth 10 --seed 0
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np
import torch

from attacks.qsuap import (QSUAPGenerator, batched, fidelities, fooling_rate, load_generator, poison_dataset, predict,
                           save_generator, states, train_qnn, train_qsuap)
from defenses.baselines import qsentry_best, spectral_signature
from defenses.shots import readout_shots
from experiments.metrics import auc, mean_ci, tpr_at_fpr
from experiments.task import DATASETS, LAM1_DEFAULT, LAM2_DEFAULT, load_task, make_model

SHOTS = [128, 1024, 8192, None]


def f1(flags: np.ndarray, truth: np.ndarray) -> float:
    tp = np.sum(flags & truth)
    if tp == 0:
        return 0.0
    p, r = tp / flags.sum(), tp / truth.sum()
    return float(2 * p * r / (p + r))


def detect(R: np.ndarray, truth: np.ndarray, seed: int) -> dict:
    """QSentry (PCA and ICA) and spectral signature on readout matrix R."""
    out = {}
    for red in ("ica", "pca"):  # ICA is QSentry's method (Eq. 15); PCA a secondary variant
        s, flags, cfg = qsentry_best(R, truth, red, seed)  # oracle-tuned over d and K (paper leaves them open)
        out[f"QSentry-{red.upper()} (best d,K)"] = {"F1": f1(flags, truth), "AUC": auc(truth, s),
                                                    "TPR@5%FPR": tpr_at_fpr(truth, s), "config": cfg}
    s = spectral_signature(R)
    k = int(round(1.5 * truth.sum()))  # Tran et al. remove the top 1.5 x (poison budget)
    flags = np.zeros(len(s), dtype=bool)
    flags[np.argsort(-s)[:k]] = True
    out["Spectral signature"] = {"F1": f1(flags, truth), "AUC": auc(truth, s), "TPR@5%FPR": tpr_at_fpr(truth, s)}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--arch", default="qnn1", choices=["qnn1", "qnn2", "qnn3", "sel"])
    ap.add_argument("--depth", type=int, default=10)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--rate", type=float, default=0.10)
    ap.add_argument("--epochs", type=int, default=30)
    ap.add_argument("--gen-epochs", type=int, default=20)
    ap.add_argument("--readout-norm", default="batchnorm", choices=["none", "batchnorm"])
    ap.add_argument("--target", type=int, default=0)
    ap.add_argument("--threads", type=int, default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--data-root", default="data")
    # RQ3 options
    ap.add_argument("--fidelity", type=float, default=None, help="minimum mean trigger fidelity F* (RQ3)")
    ap.add_argument("--trigger", default="full", choices=["full", "real", "yz", "yzm", "yzms"],
                    help="full = QS-UAP (Rot + CZ); real = adaptive RY + CZ, keeps states real (RQ3); "
                         "yz = exp(-i theta Y_j Z_j+1 / 2) ring layers, keep realness and parity; "
                         "yzm = yz with every gate paired with its mirror image, also keeps the mirror symmetry; "
                         "yzms = yzm trained with a penalty on the weight outside the learned support")
    ap.add_argument("--lam-s", type=float, default=None, help="weight of the support term (required for yzms)")
    ap.add_argument("--gen-init", default=None,
                    help="yzms: start the generator from generator.pt of this run (angles before its shrink)")
    ap.add_argument("--support-term", default="share", choices=["share", "weight"],
                    help="yzms: penalise the share of the deviation outside the support, or the weight outside it")
    ap.add_argument("--clean-from", default=None, help="reuse clean.pt from another run (same arch/depth/seed)")
    ap.add_argument("--constraint", default="shrink", choices=["shrink", "project"],
                    help="how F* is enforced: shrink = published stopping rule, then post-hoc shrink of all angles "
                         "(RQ3 runs of 3-4 Dec); project = projected training (pilot of 4 Dec; folder suffix _proj)")
    # 10 Dec 2026 options (defaults reproduce every earlier run and its folder name)
    ap.add_argument("--data", default="mnist", choices=list(DATASETS),
                    help="mnist = MNIST 0-3 (QS-UAP's setting); tim = transverse-field Ising ground states (RQ1-b)")
    ap.add_argument("--poison", default="dirty", choices=["dirty", "clean"],
                    help="dirty = other classes relabelled to the target; clean = target-class samples, labels kept")
    ap.add_argument("--lam2", type=float, default=None,
                    help="weight of QS-UAP's frequency loss; default 0.8 (published) for MNIST, 0 for Ising (no image)")
    ap.add_argument("--lam1", type=float, default=LAM1_DEFAULT,
                    help="weight of QS-UAP's distillation (KD) loss; default 0.2 (published). A4 ablation: 0")
    ap.add_argument("--gen-from", default=None,
                    help="reuse generator.pt from another run (same data/arch/depth/seed), so only the poisoning changes")
    ap.add_argument("--no-defenses", action="store_true",
                    help="skip stage 5 (training-pool methods on the victim's readout); results.json then has no 'defense'")
    ap.add_argument("--print-out", action="store_true", help="print the run folder and exit")
    a = ap.parse_args(argv)
    if a.lam2 is None:
        a.lam2 = LAM2_DEFAULT[a.data]
    assert (a.trigger == "yzms") == (a.lam_s is not None), "--lam-s goes with --trigger yzms"
    if a.threads:
        torch.set_num_threads(a.threads)
    tag = "" if a.fidelity is None and a.trigger == "full" else f"_{a.trigger}_F{a.fidelity}"
    if a.fidelity is not None and a.constraint == "project":
        tag += "_proj"
    extra = ("_nobn" if a.readout_norm == "none" else "") + ("_cl" if a.poison == "clean" else "")
    # A4: a loss weight that differs from the published one gets its own folder, so an ablation can
    # never reuse (or overwrite) the trigger of the main run. Defaults add nothing: earlier folder names are kept.
    if a.lam1 != LAM1_DEFAULT:
        extra += f"_lamkd{a.lam1:g}"
    if a.lam2 != LAM2_DEFAULT[a.data]:
        extra += f"_lamfreq{a.lam2:g}"
    prefix = "" if a.data == "mnist" else f"{a.data}_"
    out = a.out or os.path.join("runs", "rq1" if not tag else "rq3",
                                f"{prefix}{a.arch}_d{a.depth}_p{int(round(a.rate * 100))}_s{a.seed}{tag}{extra}")
    if a.print_out:
        print(out)
        return out
    os.makedirs(out, exist_ok=True)
    logf = open(os.path.join(out, "log.txt"), "a")

    def log(m):
        print(m, flush=True)
        logf.write(m + "\n")
        logf.flush()

    log(f"=== RQ1 run {time.ctime()} args={vars(a)}")
    t = a.target
    # ---------------------------------------------------------------- data (Sec. 5.1.1)
    Xtr, ytr, Xte, yte = load_task(vars(a))
    log(f"data ({a.data}): train {len(ytr)}  test {len(yte)}" + ("  (paper: 24754 / 4157)" if a.data == "mnist" else ""))
    mk = lambda: make_model(vars(a))  # noqa: E731

    # ---------------------------------------------------------------- 1. clean model
    p_clean = os.path.join(out, "clean.pt")
    if a.clean_from and not os.path.exists(p_clean):
        import shutil
        shutil.copy(os.path.join(a.clean_from, "clean.pt"), p_clean)
        log(f"clean model copied from {a.clean_from}")
    clean = mk()
    if os.path.exists(p_clean):
        clean.load_state_dict(torch.load(p_clean))
        clean.eval()
    else:
        log("stage 1: clean QNN")
        torch.manual_seed(a.seed)
        clean = train_qnn(mk(), Xtr, ytr, epochs=a.epochs, seed=a.seed, log=log)
        torch.save(clean.state_dict(), p_clean)
    ca_clean = float(np.mean(predict(clean, Xte) == yte))
    log(f"clean model accuracy: {ca_clean:.4f}")

    # ---------------------------------------------------------------- 2. trigger
    p_gen = os.path.join(out, "generator.pt")
    if a.gen_from and not os.path.exists(p_gen):
        import shutil
        shutil.copy(os.path.join(a.gen_from, "generator.pt"), p_gen)
        log(f"trigger generator copied from {a.gen_from}")
    gen_hist = []
    if os.path.exists(p_gen):
        gen = load_generator(p_gen)
    else:
        log(f"stage 2: QS-UAP generator (Algorithm 1), trigger={a.trigger}, F*={a.fidelity}")
        torch.manual_seed(a.seed)
        gen = QSUAPGenerator(8, 50, gates={"full": "rot", "real": "ry", "yz": "yz", "yzm": "yzm", "yzms": "yzm"}[a.trigger])
        extra_kw = {}
        if a.trigger == "yzms":     # the attacker knows the defender's support: the same 300 trusted fit states
            from defenses.subspace import learned_support
            fit = np.random.default_rng(8).permutation(len(yte))[:1000][:300]
            V = learned_support(Xte[fit].numpy())
            log(f"support term ({a.support_term}): rank {V.shape[1]}, lam_s {a.lam_s:g}")
            if a.gen_init:
                init = load_generator(os.path.join(a.gen_init, "generator.pt"))
                assert init.gates == gen.gates and init.theta.shape == gen.theta.shape
                gen.load_state_dict(init.state_dict())           # `scale` stays 1: the shrink is applied at the end
                log(f"generator starts from {a.gen_init}")
            extra_kw = {"support": torch.from_numpy(V), "lam_s": a.lam_s, "support_term": a.support_term}
        gen_hist = train_qsuap(gen, clean, Xtr[ytr != t], t=t, epochs=a.gen_epochs, seed=a.seed, log=log,
                               f_star=a.fidelity, constraint=a.constraint, lam1=a.lam1, lam2=a.lam2, **extra_kw)
        save_generator(gen, p_gen)
        json.dump(gen_hist, open(os.path.join(out, "generator_history.json"), "w"), indent=1)
    gen.eval()

    # ---------------------------------------------------------------- 3. poisoning + victim
    p_vic = os.path.join(out, "victim.pt")
    rng = np.random.default_rng(a.seed)
    Xp, yp, is_poison = poison_dataset(Xtr, ytr, gen, t, a.rate, rng, mode=a.poison)
    victim = mk()
    if os.path.exists(p_vic):
        victim.load_state_dict(torch.load(p_vic))
        victim.eval()
    else:
        log(f"stage 3: backdoored victim, {is_poison.sum()} poisoned samples ({a.poison}-label)")
        torch.manual_seed(a.seed + 1)
        victim = train_qnn(mk(), Xp, yp, epochs=a.epochs, seed=a.seed + 1, log=log)
        torch.save(victim.state_dict(), p_vic)

    # ---------------------------------------------------------------- 4. attack metrics
    nt = yte != t
    Xte_trig = batched(gen, Xte[nt])
    fid_te = fidelities(Xte[nt], Xte_trig)
    attack = {
        "clean_model_CA": ca_clean,
        "victim_CA": float(np.mean(predict(victim, Xte) == yte)),
        "victim_ASR": float(np.mean(predict(victim, Xte_trig) == t)),
        "clean_model_fooling_rate": float(np.mean(predict(clean, Xte_trig) == t)),
        "trigger_fidelity_mean": float(fid_te.mean()),
        "trigger_fidelity_quantiles": {q: float(np.quantile(fid_te, q)) for q in (0.05, 0.25, 0.5, 0.75, 0.95)},
        # Helstrom interpretation (not a selection rule): copies an optimal detector that knows
        # the clean/triggered pair needs for 5% error, at the median per-input fidelity.
        "helstrom_copies_at_median_fidelity": float(np.log(0.19) / np.log(min(max(np.median(fid_te), 1e-12), 1 - 1e-12))),
        "trigger": a.trigger, "fidelity_target": a.fidelity,
        "constraint": a.constraint if a.fidelity is not None else None,
        "paper_reference": {"qnn1_d10": {"clean": 0.8724, "CA": 0.8381, "ASR": 0.9886}},
    }
    log("attack: " + json.dumps(attack, indent=1))

    if a.no_defenses:
        json.dump({"args": vars(a), "attack": attack}, open(os.path.join(out, "results.json"), "w"), indent=1)
        log("saved results.json (no defenses)")
        return out
    # ---------------------------------------------------------------- 5. defenses
    res = {"training_set": {}, "inference": {}}
    with torch.no_grad():
        pool_idx = np.where(yp == t)[0]
        st_pool, _ = victim.states(Xp[pool_idx]) if len(pool_idx) < 20000 else (None, None)
    truth = is_poison[pool_idx]
    log(f"(a) training-set pool: {len(pool_idx)} samples labelled {t}, {truth.sum()} poisoned")
    for S in SHOTS:
        R = readout_shots(victim, st_pool, S, seed=a.seed)
        res["training_set"][str(S)] = detect(R, truth, a.seed)
        log(f"  shots={S}: " + json.dumps({k: {m: (round(v, 3) if isinstance(v, float) else v) for m, v in d.items()}
                                           for k, d in res["training_set"][str(S)].items()}))

    pred_te = predict(victim, Xte)
    clean_pool = np.where((yte == t) & (pred_te == t))[0]
    succ = predict(victim, Xte_trig) == t
    trig_pool = np.where(succ)[0]
    # 15 Dec 2026: a weak backdoor (low ASR, e.g. a clean-label or high-F* run that fails Step 0) can leave fewer
    # successful triggered test inputs than a contamination rate needs. Then that rate uses all of them (number
    # recorded in res["inference_n_triggered"]); with fewer than 2 the inference setting is skipped and recorded.
    # Runs with enough successful inputs are computed exactly as before.
    res["inference_n_triggered"] = {}
    rates = (0.01, 0.05, 0.10) if len(trig_pool) >= 2 else ()
    if not rates:
        res["inference_skipped"] = f"only {len(trig_pool)} triggered test inputs reach the target class"
        log(f"  (b) inference setting skipped: {res['inference_skipped']}")
    else:
        with torch.no_grad():
            st_clean, _ = victim.states(Xte[clean_pool])
            st_trig, _ = victim.states(Xte_trig[trig_pool])
    for r in rates:
        n_p = min(max(2, int(round(r / (1 - r) * len(clean_pool)))), len(trig_pool))
        res["inference_n_triggered"][str(r)] = int(n_p)
        for S in SHOTS:
            rows = []
            for s in range(5):
                srng = np.random.default_rng(100 + s)
                pick = srng.choice(len(trig_pool), n_p, replace=False)
                st = torch.cat([st_clean, st_trig[pick]])
                truth_i = np.r_[np.zeros(len(clean_pool), bool), np.ones(n_p, bool)]
                rows.append(detect(readout_shots(victim, st, S, seed=s), truth_i, s))
            agg = {}
            for det in rows[0]:
                agg[det] = {m: mean_ci([row[det][m] for row in rows]) for m in rows[0][det] if m != "config"}
            res["inference"][f"r={r}|shots={S}"] = agg
        log(f"  (b) inference r={r}: n_clean={len(clean_pool)} n_poison={n_p} done")

    json.dump({"args": vars(a), "attack": attack, "defense": res}, open(os.path.join(out, "results.json"), "w"), indent=1)
    log("saved results.json")


if __name__ == "__main__":
    main()
