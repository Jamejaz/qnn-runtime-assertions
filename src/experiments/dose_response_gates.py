"""How the dose-response decision depends on its gates.

Archived statistics only: nothing is re-sampled. Every archived test stores, at rho_max = 1, the mean aligned gap of
the estimated target class (gap*), the most negative mean aligned gap of the other classes (cold*) and the Holm-adjusted
sign-test p-value (p*); defenses.dose_response.decide flags a model iff gap* > tau, p* < alpha and cold* < tau_cold.

1. Linearity. Each Du input carries the trigger with probability pi, so at rho = 1 the expected prediction rate of a
   class is (1 - pi) R_clean + pi R_trig for both models, and the expected aligned gap is pi * delta, with
   delta_c = [R_trig - R_clean]_c(model under test) - [R_trig - R_clean]_c(reference). The archived pi = 1 test gives
   delta. Checked here: gap*(pi) / (pi * gap*(1)) and cold*(pi) / (pi * cold*(1)) over the sweep.
2. Onset. The gates then give pi_min = max(tau / gap*(1), tau_cold / cold*(1)) (the sign test is passed long before;
   p* = 2^-30 after Holm in every flagged test). Compared with the smallest swept pi at which both repetitions flag.
3. Sensitivity. Flag rates of victims and clean controls per pi, re-thresholded over a grid of (tau, tau_cold).

    python -m experiments.dose_response_gates --out DIR        (from the repository root; reads runs/)
"""
from __future__ import annotations

import argparse
import glob
import json
import os

import numpy as np
import pandas as pd

from defenses.dose_response import ALPHA, TAU, TAU_COLD

FIG6 = {"published": "", "complex 0.9": "_full_F0.9", "real 0.9": "_real_F0.9"}
TAUS = [0.05, 0.10, 0.20]
TAU_COLDS = [-0.025, -0.05, -0.10]


def fig6_runs():
    out = []
    for data, stem in (("MNIST", "qnn1_d10_p10_s"), ("Ising", "tim_qnn2_d10_p10_s")):
        for lab, suf in FIG6.items():
            for s in range(5):
                run = f"runs/rq1/{stem}{s}" if lab == "published" else f"runs/rq3/{stem}{s}{suf}"
                out.append((data, lab, s, run))
    return out


def flag(gap, cold, p, tau=TAU, tau_cold=TAU_COLD, alpha=ALPHA):
    return (gap > tau) & (p < alpha) & (cold < tau_cold)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    rows, pi1 = [], []
    for data, lab, seed, run in fig6_runs():
        d = json.load(open(os.path.join(run, "rq2", "dose_response.json")))
        for model, m in d["main_pi1"].items():
            pi1.append(dict(data=data, trigger=lab, seed=seed, model=model, kind="victim" if model == "victim" else "clean control",
                            gap1=m["gap"], cold1=m["cold"], p1=m["p"], c1=m["c_star"], detected1=m["detected"]))
        for model, by_pi in d["pi_sweep"].items():
            for pi, reps in by_pi.items():
                for i, m in enumerate(reps):
                    rows.append(dict(data=data, trigger=lab, seed=seed, model=model,
                                     kind="victim" if model == "victim" else "clean control", pi=float(pi), rep=i,
                                     gap=m["gap"], cold=m["cold"], p=m["p"], c=m["c_star"], detected=m["detected"]))
    S, P1 = pd.DataFrame(rows), pd.DataFrame(pi1)
    rec = {"n_tests_sweep": int(len(S)), "n_models": int(len(P1))}
    # 0. re-thresholding at the default gates reproduces every archived decision
    rec["default_gates_reproduce_archive"] = bool((flag(S.gap, S.cold, S.p) == S.detected).all()
                                                  and (flag(P1.gap1, P1.cold1, P1.p1) == P1.detected1).all())
    rec["p_star_when_flagged"] = sorted(set(S[S.detected].p.round(12)))[:3]
    A = pd.concat([S[["gap", "cold", "p"]], P1.rename(columns={"gap1": "gap", "cold1": "cold", "p1": "p"})[["gap", "cold", "p"]]])
    rec["p_gate_decides"] = {f"{t},{c}": int(((A.gap > t) & (A.cold < c) & (A.p >= ALPHA)).sum())
                             for t, c in zip(TAUS, TAU_COLDS)}                 # (0.05,-0.025), (0.10,-0.05), (0.20,-0.10)
    # 1. linearity
    M = S.merge(P1, on=["data", "trigger", "seed", "model", "kind"])
    L = M[(M.pi >= 0.2) & (M.pi < 1) & (M.c == M.c1) & (M.gap1.abs() > 0.05)].copy()
    L["r_gap"] = L.gap / (L.pi * L.gap1)
    L["r_cold"] = L.cold / (L.pi * L.cold1)
    rec["linearity"] = {k: {"n": int(len(L)), "median": float(L[k].median()), "q10": float(L[k].quantile(0.1)),
                            "q90": float(L[k].quantile(0.9))} for k in ("r_gap", "r_cold")}
    rec["linearity_by_data"] = {dd: {"n": int(len(g)), "median_r_gap": float(g.r_gap.median()), "median_r_cold": float(g.r_cold.median())}
                                for dd, g in L.groupby("data")}
    # 2. onset predicted from the pi = 1 test
    P1["pi_min_pred"] = np.where((P1.gap1 > 0) & (P1.cold1 < 0),
                                 np.maximum(TAU / P1.gap1, TAU_COLD / P1.cold1), np.inf)
    grid = sorted(S.pi.unique())
    on = (S.groupby(["data", "trigger", "seed", "model", "pi"]).detected.all().reset_index()
          .query("detected").groupby(["data", "trigger", "seed", "model"]).pi.min().rename("pi_obs").reset_index())
    O = P1.merge(on, how="left", on=["data", "trigger", "seed", "model"])
    O["pi_obs"] = O.pi_obs.fillna(np.inf)

    def bracket(x):
        """Grid interval (lo, hi] that contains x: the onset on the swept grid if the prediction is right."""
        hi = [g for g in grid if g >= x]
        return hi[0] if hi else np.inf
    O["pi_pred_grid"] = O.pi_min_pred.apply(bracket)
    O["agree"] = O.pi_pred_grid == O.pi_obs
    rec["onset"] = {"models": int(len(O)), "agree": int(O.agree.sum()),
                    "victims": {dd: {"pi_min_pred_median": float(g.pi_min_pred.median()), "pi_min_pred_range": [float(g.pi_min_pred.min()), float(g.pi_min_pred.max())]}
                                for dd, g in O[O.kind == "victim"].groupby("data")},
                    "binding_gate_victims": {dd: {"gap": int((TAU / g.gap1 >= TAU_COLD / g.cold1).sum()), "cold": int((TAU / g.gap1 < TAU_COLD / g.cold1).sum())}
                                             for dd, g in O[(O.kind == "victim") & (O.gap1 > 0) & (O.cold1 < 0)].groupby("data")}}
    O.to_csv(os.path.join(a.out, "dose_onset.csv"), index=False)
    # 3. sensitivity grid
    out = []
    for tau in TAUS:
        for tc in TAU_COLDS:
            f = flag(S.gap, S.cold, S.p, tau, tc)
            g = S.assign(f=f).groupby(["data", "trigger", "kind", "pi"]).f.agg(["mean", "size"]).reset_index()
            g["tau"], g["tau_cold"] = tau, tc
            out.append(g)
    G = pd.concat(out).rename(columns={"mean": "share_flagged", "size": "n_tests"})
    G.to_csv(os.path.join(a.out, "dose_threshold_sensitivity.csv"), index=False)
    # reproduce Fig. 6 at the default gates
    ref = G[(G.tau == TAU) & (G.tau_cold == TAU_COLD)]
    rec["default_grid_rows"] = int(len(ref))
    json.dump(rec, open(os.path.join(a.out, "dose_gates.json"), "w"), indent=1, default=float)
    print(json.dumps(rec, indent=1, default=float))


if __name__ == "__main__":
    main()
