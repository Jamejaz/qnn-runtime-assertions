"""Would a sign test that measures every copy in the global X basis catch the
real-gate triggers? Reanalysis of saved runs only.

For a state psi, measuring all qubits in the X basis gives outcome y with p(y) = |(H^{(x)n} psi)(y)|^2, and
<X_S> = sum_y p(y) (-1)^{S.y} for all 255 nonempty S at once, each with variance 1 - <X_S>^2 per copy.
Exact part: share of states with any negative <X_S> (all 255 strings). Sampled part: m copies per input,
z_S = mean / se for all S, score = -min_S z_S, Bonferroni p = min(1, 255 Phi(min z)); P2 AUC (source vs
triggered) and the false-positive rate at alpha = 0.05 on the source states.
"""
import json
import os
import sys

import numpy as np
from scipy.stats import norm
from sklearn.metrics import roc_auc_score

from experiments.rq2_controls import build_sets

N = 8
D = 2 ** N
Y = np.arange(D)
SIGN = np.array([[(-1) ** bin(s & y).count("1") for y in Y] for s in range(1, D)], dtype=float)  # 255 x 256


def xdist(states):
    """X-basis outcome distributions of real states (rows)."""
    h = np.array([[1.0]])
    for _ in range(N):
        h = np.kron(h, np.array([[1, 1], [1, -1]]) / np.sqrt(2))
    a = states.real @ h.T
    p = a ** 2
    return p / p.sum(1, keepdims=True)


def score(p, m, rng):
    counts = np.array([rng.multinomial(m, row) for row in p], dtype=float)
    mean = counts @ SIGN.T / m                           # empirical <X_S>, states x 255
    se = np.sqrt(np.clip(1 - mean ** 2, 1.0 / m, None) / m)
    zmin = (mean / se).min(1)
    return -zmin, np.minimum(1.0, 255 * norm.cdf(zmin))


def main(runs, budgets=(1024, 4096), seed=0):
    out = []
    for run in runs:
        args = json.load(open(os.path.join(run, "results.json")))["args"]
        args["_run"] = run
        sets, _ = build_sets(args, 1000, 1000, 400, None)
        src = np.asarray(sets["src"]).astype(np.complex128)
        trig = np.asarray(sets["trig"]).astype(np.complex128)
        ps, pt = xdist(src), xdist(trig)
        ex_t = pt @ SIGN.T
        ex_s = ps @ SIGN.T
        row = {"run": run, "exact_neg_any255_trig": float((ex_t.min(1) < -1e-9).mean()),
               "exact_neg_any255_src": float((ex_s.min(1) < -1e-9).mean()),
               "median_min_xs_trig": float(np.median(ex_t.min(1)))}
        rng = np.random.default_rng(seed)
        for m in budgets:
            s_s, p_s = score(ps, m, rng)
            s_t, p_t = score(pt, m, rng)
            row[f"auc_{m}"] = float(roc_auc_score(np.r_[np.zeros(len(s_s)), np.ones(len(s_t))], np.r_[s_s, s_t]))
            row[f"fpr_{m}"] = float((p_s < 0.05).mean())
            row[f"tpr_{m}"] = float((p_t < 0.05).mean())
        print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
        out.append(row)
    return out


if __name__ == "__main__":
    main(sys.argv[1:])
