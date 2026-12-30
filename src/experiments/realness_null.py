"""Realness test with a per-input null distribution: a p-value for each input, no trusted set (action A10).

The realness score of rq2_controls is the U-statistic

    U = sum_P sum_{i != j} x_iP x_jP / (S (S - 1)),

where x_iP is the classical-shadow estimate of Pauli P from snapshot i, and P runs over the 40 one- and two-local
Pauli strings with an odd number of Y's. On a real state (every amplitude-encoded image, every real Hamiltonian
ground state) each <P> is exactly 0, so the kernel h(x_i, x_j) = sum_P x_iP x_jP has a zero first projection:
U is a *degenerate* U-statistic (Serfling 1980, Sec. 5.5.2). Its null moments are then exact for every S:

    E[U] = 0,     Var[U] = 2 tr(C^2) / (S (S - 1)),     C_PQ = E[x_P x_Q].

The diagonal of C is known exactly for every state, C_PP = E[x_P^2] = 3^k for a k-local Pauli (Huang, Kueng &
Preskill 2020), so tr(C) = 8*3 + 32*9 = 312. The off-diagonal terms depend on the state; each C_PQ^2 is estimated
without bias from the input's own snapshots (a second U-statistic). The null distribution of (S-1)U + tr(C) is a
weighted sum of chi-squares (Serfling 1980); it is approximated by a scaled chi-square matching the exact first two
moments (Satterthwaite 1946; Box 1954). So the test needs neither a trusted set nor any reference input.

What this script checks, per run and copy budget:
  * calibration on clean inputs: false-positive rate at nominal alpha = 0.05 / 0.01 / 0.001 on the clean class-0
    pool samples (neg) and on the untriggered source images (src); mean and sd of the standardized statistic
    z = (S-1)U / sd, which should be about 0 and 1 if the variance formula holds;
  * power: the true-positive rate on the triggered inputs (trig) at the same alpha;
  * consistency: the AUCs of U against the realness rows of rq2_controls (same sets, same shadow seeds; they differ
    only where float summation order reorders tied scores, about 1e-4 at 16 copies).

    python -m experiments.realness_null --run runs/rq1/qnn1_d10_p10_s0 [--out FILE]
Writes RUN/rq2/realness_null.json unless --out is given.
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np
from scipy import stats

from attacks.qsuap import load_generator, poison_dataset, states
from defenses import shadows
from experiments.task import load_task, rebuild_poison
from experiments.rq2_controls import N, PROTOCOLS, REAL, metrics, odd_y_paulis

ALPHAS = (0.05, 0.01, 0.001)
SET_SEEDS = {"neg": 62, "trig": 63, "src": 64}  # the seeds rq2_controls gives these sets (60 + position)


def snapshot_estimates(bits: np.ndarray, rec: np.ndarray, paulis) -> np.ndarray:
    """x_iP for every snapshot i and Pauli P: array (c, S, len(paulis)) (bit 0 = +1)."""
    sign = 1 - 2 * bits.astype(np.int8)
    X = np.empty(bits.shape[:2] + (len(paulis),), np.float64)
    for p, (qs, bs) in enumerate(paulis):
        x = np.full(bits.shape[:2], 3.0 ** len(qs))
        for q, b in zip(qs, bs):
            x = x * np.where(rec[:, :, q] == b, sign[:, :, q], 0)
        X[:, :, p] = x
    return X


def realness_test(bits: np.ndarray, rec: np.ndarray, S: int, paulis=None, chunk: int = 32):
    """Per input: U (the realness score), z (standardized under the null) and the p-value. Uses the first S snapshots."""
    paulis = paulis or odd_y_paulis()
    k = np.array([len(qs) for qs, _ in paulis])
    diag2 = 9.0 ** k                      # C_PP^2 = (3^k)^2, exact for every state
    trC = float((3.0 ** k).sum())         # 312 for the 40 odd-Y Paulis
    n = len(bits)
    U, z, p = np.empty(n), np.empty(n), np.empty(n)
    off = ~np.eye(len(paulis), dtype=bool)
    for c in range(0, n, chunk):
        X = snapshot_estimates(bits[c:c + chunk, :S], rec[c:c + chunk, :S], paulis)
        t1 = X.sum(1)
        u = ((t1 ** 2).sum(1) - (X ** 2).sum((1, 2))) / (S * (S - 1))
        Y = np.einsum("csp,csq->cpq", X, X)                  # sum_i x_iP x_iQ
        Y2 = np.einsum("csp,csq->cpq", X ** 2, X ** 2)       # sum_i x_iP^2 x_iQ^2
        C2 = (Y ** 2 - Y2) / (S * (S - 1))                   # unbiased for C_PQ^2
        trC2 = np.maximum(diag2.sum() + (C2 * off).sum((1, 2)), diag2.sum())  # tr(C^2) >= sum of C_PP^2
        var = 2.0 * trC2 * (S - 1) / S                        # Var[(S-1) U] under the null, exact
        a = var / (2.0 * trC)                                 # scaled chi-square a * chi2_nu with matching moments
        nu = trC / a
        M = (S - 1) * u + trC
        U[c:c + chunk], z[c:c + chunk] = u, (S - 1) * u / np.sqrt(var)
        p[c:c + chunk] = stats.chi2.sf(np.maximum(M, 0.0) / a, nu)
    return U, z, p


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--copies", type=int, nargs="*", default=[16, 64, 256, 1024, 4096])
    ap.add_argument("--n-eval", type=int, default=1000)
    ap.add_argument("--data-root", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    t0 = time.time()
    args = json.load(open(os.path.join(a.run, "results.json")))["args"]
    t, seed = args["target"], args["seed"]
    Xtr, ytr, Xte, yte = load_task(args, a.data_root)
    gen = load_generator(os.path.join(a.run, "generator.pt"))
    Xp, yp, is_poison = rebuild_poison(args, Xtr, ytr, gen)
    # Same sets as rq2_controls (same generators, same order of draws).
    pool = np.where(yp == t)[0]
    truth = is_poison[pool]
    r = np.random.default_rng(9)
    neg = r.permutation(pool[~truth])[: a.n_eval]
    pos_idx = r.permutation(pool[truth])[: a.n_eval]
    sets = {"neg": Xp[neg], "trig": Xp[pos_idx], "src": Xtr[pos_idx]}
    banks = {k: shadows.sample_shadows(v, N, max(a.copies), seed=SET_SEEDS[k]) for k, v in sets.items()}
    out = {"run": a.run, "alphas": list(ALPHAS), "results": {},
           "setup": {"n_neg": int(len(neg)), "n_pos": int(len(pos_idx)), "copies": a.copies,
                     "null": "degenerate U-statistic, exact variance, scaled chi-square (Box 1954)"}}
    ctrl_path = os.path.join(a.run, "rq2", "controls.json")
    ctrl = json.load(open(ctrl_path))["results"] if os.path.exists(ctrl_path) else None
    for S in a.copies:
        R = {k: realness_test(banks[k][0], banks[k][1], S) for k in sets}
        U = {k: v[0] for k, v in R.items()}
        aucs = {PROTOCOLS[0]: metrics(U["neg"], U["trig"])["AUC"], PROTOCOLS[1]: metrics(U["neg"], U["src"])["AUC"],
                PROTOCOLS[2]: metrics(U["src"], U["trig"])["AUC"]}
        row = {"AUC": aucs,
               "FPR_neg": [float(np.mean(R["neg"][2] < al)) for al in ALPHAS],
               "FPR_src": [float(np.mean(R["src"][2] < al)) for al in ALPHAS],
               "TPR_trig": [float(np.mean(R["trig"][2] < al)) for al in ALPHAS],
               "z_clean_mean_sd": [float(np.r_[R["neg"][1], R["src"][1]].mean()),
                                   float(np.r_[R["neg"][1], R["src"][1]].std(ddof=1))]}
        if ctrl is not None:  # same sets and snapshots as controls.json; only float summation order differs, which can
            # reorder tied scores at small S (|diff| ~1e-4 at S = 16), so the difference is recorded, not asserted
            row["max_abs_auc_diff_vs_controls"] = float(max(abs(aucs[p] - ctrl[str(S)][REAL][p]["AUC"]) for p in PROTOCOLS))
        out["results"][str(S)] = row
        print(f"S={S}: AUC P1/C0/P2 = " + "/".join(f"{aucs[p]:.3f}" for p in PROTOCOLS)
              + f"; FPR(neg/src) @.05 = {row['FPR_neg'][0]:.3f}/{row['FPR_src'][0]:.3f}"
              + f"; TPR @.05/.01 = {row['TPR_trig'][0]:.3f}/{row['TPR_trig'][1]:.3f}"
              + f"; z clean = {row['z_clean_mean_sd'][0]:+.2f} +- {row['z_clean_mean_sd'][1]:.2f}"
              + (f"; |AUC - controls| <= {row['max_abs_auc_diff_vs_controls']:.1e}" if ctrl is not None else ""),
              flush=True)
    out["setup"]["seconds"] = round(time.time() - t0)
    p_out = a.out or os.path.join(a.run, "rq2", "realness_null.json")
    os.makedirs(os.path.dirname(p_out), exist_ok=True)
    json.dump(out, open(p_out, "w"), indent=1)
    print("saved", p_out, f"({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
