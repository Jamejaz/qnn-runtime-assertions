"""Action A18: the Helstrom floor per input, as plan section 5f specifies ("applied per input, using each
input's own fidelity"), on exactly the trigger-only (P2) pairs of rq2_controls.build_sets.

For one pair of pure states with fidelity F = |<psi|V psi>|^2, the best possible error with m copies and
equal priors is P_err(m) = (1 - sqrt(1 - F^m)) / 2 (Helstrom 1976; Nielsen & Chuang Sec. 9.2). It reaches
5% at m* = ln(0.19) / ln F. Any detector, including one that knows both states, needs at least this many
copies for that error on that pair; ours knows neither state, so the gap to m* is the price of not knowing
the clean state. It is an error rate, not an AUC: shown for scale.

Writes RUN/rq2/helstrom.json: quantiles of F_i and m*_i, the mean P_err over pairs at each budget, the
share of pairs with m*_i <= S, and the smallest power-of-two budget whose mean P_err is <= 0.05.

    python -m experiments.helstrom_per_input --run runs/rq3/qnn1_d10_p10_s0_real_F0.9
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np

from attacks.qsuap import fidelities
from experiments.rq2_controls import build_sets

BUDGETS = [2**j for j in range(0, 13)]  # 1 ... 4,096
QS = (0.05, 0.25, 0.5, 0.75, 0.95)


def helstrom_error(F: np.ndarray, m: float) -> np.ndarray:
    return 0.5 * (1 - np.sqrt(np.clip(1 - F**m, 0, 1)))


def m_star(F: np.ndarray) -> np.ndarray:
    F = np.clip(F, 1e-15, 1 - 1e-15)
    return np.log(0.19) / np.log(F)


def summary(F: np.ndarray) -> dict:
    ms = m_star(F)
    err = {str(m): float(helstrom_error(F, m).mean()) for m in BUDGETS}
    first = next((m for m in BUDGETS if err[str(m)] <= 0.05), None)
    return {"n": int(len(F)), "fidelity_quantiles": {str(q): float(np.quantile(F, q)) for q in QS},
            "fidelity_mean": float(F.mean()),
            "m_star_quantiles": {str(q): float(np.quantile(ms, q)) for q in QS},
            "mean_error_at_budget": err, "share_of_pairs_with_m_star_le_budget":
                {str(m): float(np.mean(ms <= m)) for m in BUDGETS},
            "smallest_budget_mean_error_le_0.05": first}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--n-eval", type=int, default=1000)
    ap.add_argument("--data-root", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    args = json.load(open(os.path.join(a.run, "results.json")))["args"]
    args["_run"] = a.run
    sets, _ = build_sets(args, a.n_eval, data_root=a.data_root)
    F = fidelities(sets["src"], sets["trig"])
    out = {"run": a.run, "pairs": "P2 pairs of rq2_controls (poisoned training samples with vs without the trigger)",
           "P2": summary(np.asarray(F, float))}
    p_out = a.out or os.path.join(a.run, "rq2", "helstrom.json")
    json.dump(out, open(p_out, "w"), indent=1)
    s = out["P2"]
    print(f"{a.run}: median F {s['fidelity_quantiles']['0.5']:.3f}, m* median {s['m_star_quantiles']['0.5']:.1f} "
          f"(5-95%: {s['m_star_quantiles']['0.05']:.1f}-{s['m_star_quantiles']['0.95']:.1f}); mean error <= 5% from "
          f"{s['smallest_budget_mean_error_le_0.05']} copies")


if __name__ == "__main__":
    main()
