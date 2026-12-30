"""Standard control evaluation for one finished run (actions A9, A10, A13, A6; checklist Q01, Q02, Q09, Q10).

Why: in the RQ2/RQ3 protocol, poisoned samples are images of OTHER digits relabelled 0, so a detector that
only notices "this is not a 0" already scores well. Every run is therefore evaluated under three protocols:

  P1  as in RQ2 (training-set setting): negatives = clean pool samples labelled 0, positives = poisoned
      samples (other digits + trigger); trusted set = clean class-0 test states.
  C0  label flip only: as P1, but positives = the SAME source images WITHOUT the trigger.
      High AUC here means the detector separates classes, not triggers.
  P2  trigger only: negatives = the clean source images of the poisoned samples, positives = the same images
      with the trigger; trusted set = clean test states of all classes. Measures the trigger itself.

Detectors (same copy budgets as RQ2: 16 ... 4,096 snapshots per input, plus exact):
  * isolation forest on input-shadow features: ours (X/Y/Z, 1+2-qubit), 1-qubit only, Z only;
  * realness test (A10): unbiased U-statistic estimate of sum_P <P>^2 over the 1- and 2-local Pauli strings
    with an odd number of Y's (Y_q; XY, YX, ZY, YZ on ring pairs). Amplitude-encoded data are real states,
    for which every such <P> is exactly 0, so the score has mean 0 on clean inputs whatever the class.
    The U-statistic, sum_{i != j} x_i x_j / (S(S-1)) over per-snapshot estimates x_i, drops the diagonal
    terms, whose size depends only on how often the random bases matched (pure noise). It needs no trusted
    set and no training. Basis: realness witness of the resource theory of imaginarity (Hickey & Gour 2018;
    Wu et al., PRL 126, 090401, 2021); classical-shadow estimators (Huang, Kueng & Preskill 2020).

Trusted-set sensitivity (A13, A6): for "ours", the trusted set is redrawn (5 independent draws) at sizes
50 / 100 / 200 / 400 (75% used to fit, as in RQ2), under every protocol and budget.

    python -m experiments.rq2_controls --run runs/rq1/qnn1_d10_p10_s0 [--out FILE]
Writes RUN/rq2/controls.json unless --out is given.
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np

from attacks.qsuap import load_generator, poison_dataset, states
from defenses import features, shadows
from defenses.anomaly import OneClassDetector
from experiments.task import load_task, rebuild_poison
from experiments.metrics import auc, tpr_at_fpr

N = 8
PAIRS = features.default_pairs(N)
FEATS = {"ours (XYZ 1+2-qubit)": ("XYZ", True), "1-qubit only": ("XYZ", False), "Z only": ("Z", True)}
OURS = "ours (XYZ 1+2-qubit)"
REAL = "realness test (odd-Y, no trusted set)"
PROTOCOLS = ("P1 (as RQ2)", "C0 label flip only", "P2 trigger only")
ODD_Y_PAIR_BASES = ((0, 1), (1, 0), (2, 1), (1, 2))  # XY, YX, ZY, YZ (0 = X, 1 = Y, 2 = Z)


def odd_y_paulis(pairs=PAIRS):
    """(qubits, bases) of the 1- and 2-local Pauli strings with an odd number of Y's."""
    return [((q,), (1,)) for q in range(N)] + [((a, b), bb) for a, b in pairs for bb in ODD_Y_PAIR_BASES]


def realness_exact(fe: dict) -> np.ndarray:
    """sum_P <P>^2 over odd-Y Paulis, from exact local features."""
    s = (fe["single"][:, :, 1] ** 2).sum(1)
    p = fe["pair"]
    return s + sum((p[:, :, i, j] ** 2).sum(1) for i, j in ODD_Y_PAIR_BASES)


def realness_shadow(bits: np.ndarray, rec: np.ndarray, S: int, paulis=None, chunk: int = 256) -> np.ndarray:
    """Unbiased U-statistic estimate of sum_P <P>^2 from the first S snapshots (bit 0 = +1)."""
    paulis = paulis or odd_y_paulis()
    out = np.zeros(len(bits))
    for c in range(0, len(bits), chunk):
        sign = 1 - 2 * bits[c:c + chunk, :S].astype(np.int8)
        r = rec[c:c + chunk, :S]
        tot = np.zeros(len(sign))
        for qs, bs in paulis:
            x = np.ones(sign.shape[:2], np.float64) * 3.0 ** len(qs)
            for q, b in zip(qs, bs):
                x = x * np.where(r[:, :, q] == b, sign[:, :, q], 0)
            t1, t2 = x.sum(1), (x ** 2).sum(1)
            tot += (t1 ** 2 - t2) / (S * (S - 1))
        out[c:c + chunk] = tot
    return out


def metrics(neg: np.ndarray, pos: np.ndarray) -> dict:
    y = np.r_[np.zeros(len(neg), bool), np.ones(len(pos), bool)]
    s = np.r_[neg, pos]
    return {"AUC": auc(y, s), "TPR@5%FPR": tpr_at_fpr(y, s)}


def build_sets(args: dict, n_eval: int = 1000, pool_all: int = 1000, n_ref: int = 400, data_root=None):
    """The control sets of one run (shared by rq2_controls, controls_baselines and helstrom_per_input).

    pool0 = clean target-class test states (trusted set for P1/C0, first n_ref = the default draw, as in RQ2);
    poolA = clean test states of all classes (trusted set for P2); neg = clean target-labelled training
    samples; trig = poisoned samples; src = the same samples before the trigger."""
    t = args["target"]
    Xtr, ytr, Xte, yte = load_task(args, data_root)
    gen = load_generator(os.path.join(args["_run"], "generator.pt"))
    Xp, yp, is_poison = rebuild_poison(args, Xtr, ytr, gen)
    perm0 = np.random.default_rng(7).permutation(np.where(yte == t)[0])        # all clean class-0 test states
    permA = np.random.default_rng(8).permutation(len(yte))[: max(pool_all, n_ref)]  # clean test states, all classes
    pool = np.where(yp == t)[0]
    truth = is_poison[pool]
    r = np.random.default_rng(9)
    neg = r.permutation(pool[~truth])[:n_eval]
    pos_idx = r.permutation(pool[truth])[:n_eval]
    sets = {"pool0": Xte[perm0], "poolA": Xte[permA], "neg": Xp[neg], "trig": Xp[pos_idx], "src": Xtr[pos_idx]}
    return sets, {"perm0": perm0, "permA": permA, "neg": neg, "pos_idx": pos_idx, "Xtr": Xtr, "Xte": Xte,
                  "ytr": ytr, "yte": yte, "gen": gen}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--copies", type=int, nargs="*", default=[16, 64, 256, 1024, 4096])
    ap.add_argument("--n-ref", type=int, default=400)
    ap.add_argument("--n-eval", type=int, default=1000, help="negatives and positives per protocol (subsample)")
    ap.add_argument("--sizes", type=int, nargs="*", default=[50, 100, 200, 400])
    ap.add_argument("--draws", type=int, default=5)
    ap.add_argument("--pool-all", type=int, default=1000, help="test states of all classes to draw P2 trusted sets from")
    ap.add_argument("--data-root", default=None)
    ap.add_argument("--pairs", default="ring", choices=["ring", "all"],
                    help="two-qubit observables on the 8 ring neighbours (default, as in RQ2) or on all 28 pairs "
                         "(action A5, sensitivity; written to rq2/controls_allpairs.json unless --out is given)")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    t0 = time.time()
    pair_list = PAIRS if a.pairs == "ring" else [(i, j) for i in range(N) for j in range(i + 1, N)]
    paulis = odd_y_paulis(pair_list)
    args = json.load(open(os.path.join(a.run, "results.json")))["args"]
    args["_run"] = a.run
    t, seed = args["target"], args["seed"]
    # Trusted-set pools. Index 0..n_ref-1 of each permutation = the default draw (same as RQ2 / control_class).
    sets, ix = build_sets(args, a.n_eval, a.pool_all, a.n_ref, a.data_root)
    perm0, permA, neg, pos_idx = ix["perm0"], ix["permA"], ix["neg"], ix["pos_idx"]
    n_fit = int(0.75 * a.n_ref)

    banks = {k: shadows.sample_shadows(v, N, max(a.copies), seed=60 + i) for i, (k, v) in enumerate(sets.items())} \
        if a.copies else {}
    t_shadow = time.time() - t0
    out = {"run": a.run, "setup": {"n_neg": int(len(neg)), "n_pos": int(len(pos_idx)), "trusted_default": a.n_ref,
                                   "n_fit_default": n_fit, "pool_class0": int(len(perm0)), "pool_all": int(len(permA)),
                                   "sizes": a.sizes, "draws": a.draws, "copies": a.copies,
                                   "odd_y_paulis": len(paulis), "pairs": a.pairs, "n_pairs": len(pair_list)},
           "results": {}, "trusted_sweep": {}}

    for S in [None] + list(a.copies):
        key = "exact" if S is None else str(S)
        if S is None:
            fe = {k: features.exact_local_features(v, N, pair_list) for k, v in sets.items()}
            real = {k: realness_exact(fe[k]) for k in ("neg", "trig", "src")}
        else:
            fe = {k: shadows.estimate_local(banks[k][0][:, :S], banks[k][1][:, :S], pair_list) for k in sets}
            real = {k: realness_shadow(banks[k][0], banks[k][1], S, paulis) for k in ("neg", "trig", "src")}
        res = {}
        for name, (bases, pairs) in FEATS.items():
            F = {k: features.flatten(fe[k], bases, pairs=pairs) for k in sets}
            d0 = OneClassDetector("iforest", seed=seed).fit(F["pool0"][:n_fit])
            dA = OneClassDetector("iforest", seed=seed).fit(F["poolA"][:n_fit])
            sn, st, ss = d0.score(F["neg"]), d0.score(F["trig"]), d0.score(F["src"])
            res[name] = {PROTOCOLS[0]: metrics(sn, st), PROTOCOLS[1]: metrics(sn, ss),
                         PROTOCOLS[2]: metrics(dA.score(F["src"]), dA.score(F["trig"]))}
            if name == OURS:  # trusted-set size and redraw sweep
                F_ours = F
        res[REAL] = {PROTOCOLS[0]: metrics(real["neg"], real["trig"]), PROTOCOLS[1]: metrics(real["neg"], real["src"]),
                     PROTOCOLS[2]: metrics(real["src"], real["trig"])}
        out["results"][key] = res

        sweep = {}
        for size in a.sizes:
            fit = max(2, int(0.75 * size))
            rows = {p: [] for p in PROTOCOLS}
            for d in range(a.draws):
                g = np.random.default_rng(10_000 + 100 * size + d)
                i0 = g.choice(len(perm0), size, replace=False)[:fit]
                iA = g.choice(len(permA), size, replace=False)[:fit]
                d0 = OneClassDetector("iforest", seed=seed + d).fit(F_ours["pool0"][i0])
                dA = OneClassDetector("iforest", seed=seed + d).fit(F_ours["poolA"][iA])
                sn, st, ss = d0.score(F_ours["neg"]), d0.score(F_ours["trig"]), d0.score(F_ours["src"])
                rows[PROTOCOLS[0]].append(metrics(sn, st)["AUC"])
                rows[PROTOCOLS[1]].append(metrics(sn, ss)["AUC"])
                rows[PROTOCOLS[2]].append(metrics(dA.score(F_ours["src"]), dA.score(F_ours["trig"]))["AUC"])
            sweep[str(size)] = rows
        out["trusted_sweep"][key] = sweep
        print(f"copies={key}: " + "; ".join(
            f"{n.split(' (')[0]} P1/C0/P2 = " + "/".join(f"{res[n][p]['AUC']:.3f}" for p in PROTOCOLS) for n in res),
            flush=True)

    out["setup"]["seconds"] = {"shadow_sampling": round(t_shadow), "total": round(time.time() - t0)}
    p_out = a.out or os.path.join(a.run, "rq2", "controls.json" if a.pairs == "ring" else "controls_allpairs.json")
    os.makedirs(os.path.dirname(p_out), exist_ok=True)
    json.dump(out, open(p_out, "w"), indent=1)
    print("saved", p_out, f"({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
