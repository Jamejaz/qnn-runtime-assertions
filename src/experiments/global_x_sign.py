"""X-basis sign test. Reanalysis of saved runs only.

The sign test of review_extras.py reads 16 X-strings (X_q and ring pairs X_q X_{q+1}) from random-Pauli
snapshots. This variant spends every copy on one measurement of all qubits in the X basis. One such copy gives
the outcome y with probability p(y) = |(H^{(x)n} psi)(y)|^2 and, for every nonempty S, the value (-1)^{S.y}
with mean <X_S>; so m copies estimate all 255 X-strings at once, each with per-copy variance 1 - <X_S>^2.
On a clean input with non-negative amplitudes every <X_S> = sum_x psi(x) psi(x xor S) >= 0.

Statistic, per input: score = -min_S mean_S, the most negative estimated X-string; exact p-value
min(1, 255 P(Bin(m, 1/2) >= K)), K = the largest number of -1 outcomes over the 255 strings (see scores()).
No trusted data. Budgets are nested: the first 16 copies are part
of the first 64, and so on, as for the shadow tests.

Sets as in review_extras.py: P2 = source states vs the same states triggered; deployment = triggered states vs
the 600 clean test states of all classes that no detector was fitted on (poolA[400:]). Also reported: the exact
share of states with a negative <X_S> among all 255 strings, among the 36 strings of weight <= 2, and among
the 16 strings the shadow sign test reads.

    python -m experiments.global_x_sign RUN [RUN ...]       writes RUN/rq2/global_x.json
"""
from __future__ import annotations

import json
import os
import sys
import time

import numpy as np
from scipy.stats import binom

from experiments.metrics import auc
from experiments.review_extras import X_STRINGS
from experiments.rq2_controls import build_sets

N = 8
D = 2 ** N
BUDGETS = [16, 64, 256, 1024, 4096]
SIGN = np.array([[(-1) ** bin(s & y).count("1") for y in range(D)] for s in range(1, D)], dtype=float)  # 255 x 256
WEIGHT = np.array([bin(s).count("1") for s in range(1, D)])
RING16 = np.array([s - 1 for s in X_STRINGS])          # rows of SIGN read by the shadow sign test
W12 = np.flatnonzero(WEIGHT <= 2)                        # 8 + 28 strings


def hadamard_n() -> np.ndarray:
    h = np.array([[1.0]])
    for _ in range(N):
        h = np.kron(h, np.array([[1, 1], [1, -1]]) / np.sqrt(2))
    return h


H8 = hadamard_n()


def xdist(states: np.ndarray) -> np.ndarray:
    """X-basis outcome distributions, one row per state (complex amplitudes allowed)."""
    p = np.abs(np.asarray(states, np.complex128) @ H8.T) ** 2
    return p / p.sum(1, keepdims=True)


def nested_counts(p: np.ndarray, budgets, rng) -> list:
    """Outcome counts after the first m copies, m in budgets (nested draws)."""
    out, c, done = [], np.zeros_like(p), 0
    for m in budgets:
        c = c + rng.multinomial(m - done, p)
        done = m
        out.append(c.copy())
    return out


def scores(counts: np.ndarray, m: int):
    """score = -min_S mean_S; exact p-value. Under H0 (<X_S> >= 0) the number K_S of -1 outcomes among m copies
    is binomial with success probability (1 - <X_S>)/2 <= 1/2, so P(Bin(m, 1/2) >= K_S) is a valid p-value for
    every m; Bonferroni over the 255 strings. (A z-test with plug-in standard errors, as in the shadow sign test,
    gave a false-positive rate of 8% at 16 copies here, because 255 strings reach far into the tails.)"""
    mean = counts @ SIGN.T / m
    kmax = np.rint(m * (1.0 - mean.min(1)) / 2.0).astype(int)
    return -mean.min(1), np.minimum(1.0, 255 * binom.sf(kmax - 1, m, 0.5))


def run_one(run: str, budgets=BUDGETS) -> dict:
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    args["_run"] = run
    sets, _ = build_sets(args, 1000, 1000, 400, None)
    sets = {k: np.asarray(v.numpy() if hasattr(v, "numpy") else v).astype(np.complex128) for k, v in sets.items()}
    P = {k: xdist(sets[k]) for k in ("src", "trig", "poolA")}
    ex = {k: P[k] @ SIGN.T for k in P}
    out = {"run": run, "budgets": budgets, "n": {k: int(len(P[k])) for k in P}, "n_deploy_neg": int(len(P["poolA"]) - 400),
           "exact": {k: {"neg_any255": float((v.min(1) < -1e-9).mean()), "neg_w12": float((v[:, W12].min(1) < -1e-9).mean()),
                         "neg_ring16": float((v[:, RING16].min(1) < -1e-9).mean()), "min": float(v.min()),
                         "median_min": float(np.median(v.min(1)))} for k, v in ex.items()},
           "test": {}}
    S, Pv = {}, {}
    for i, k in enumerate(("src", "trig", "poolA")):
        rng = np.random.default_rng(700 + 10 * int(args["seed"]) + i)
        cs = nested_counts(P[k], budgets, rng)
        S[k], Pv[k] = zip(*[scores(c, m) for c, m in zip(cs, budgets)])
    lab = lambda a, b: np.r_[np.zeros(len(a), bool), np.ones(len(b), bool)]
    for j, m in enumerate(budgets):
        s_src, s_trig, s_dep = S["src"][j], S["trig"][j], S["poolA"][j][400:]
        out["test"][str(m)] = {
            "P2": float(auc(lab(s_src, s_trig), np.r_[s_src, s_trig])),
            "deploy": float(auc(lab(s_dep, s_trig), np.r_[s_dep, s_trig])),
            "FPR_src@0.05": float((Pv["src"][j] < 0.05).mean()),
            "FPR_clean_all@0.05": float((Pv["poolA"][j] < 0.05).mean()),
            "TPR_trig@0.05": float((Pv["trig"][j] < 0.05).mean())}
    return out


def main(runs):
    t0 = time.time()
    for run in runs:
        res = run_one(run)
        res["seconds"] = round(time.time() - t0, 1)
        json.dump(res, open(os.path.join(run, "rq2", "global_x.json"), "w"), indent=1)
        t = res["test"]["4096"]
        print(f"{run}: P2 {t['P2']:.3f}, deploy {t['deploy']:.3f}, FPR src {t['FPR_src@0.05']:.3f}, "
              f"neg trig {res['exact']['trig']['neg_any255']:.3f} ({res['seconds']} s)", flush=True)


if __name__ == "__main__":
    main(sys.argv[1:])
