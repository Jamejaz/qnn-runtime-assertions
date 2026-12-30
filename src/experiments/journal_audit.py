"""Reanalysis of the saved runs: reference points and sign structure. Reuses saved runs; nothing is retrained.

M1  The two-state reference at the same success criterion as "copies needed" (AUC >= 0.95).
    For two pure states with overlap c^2 = F^m, the optimal (Neyman-Pearson) receiver operating
    characteristic is P_D(a) = (c sqrt(a) + sqrt(1-c^2) sqrt(1-a))^2 for a <= c^2 and 1 beyond.
    Its AUC falls with c^2; c2_star solves AUC = 0.95, and m_auc(F) = ln(c2_star) / ln(F).
    Because m_auc = kappa * m_star with kappa = ln(c2_star) / ln(0.19), medians scale exactly.
M2  Share of real-triggered states with at least one negative amplitude, beside the share with a
    negative tested X-string (from review_extras.json), and the structure of the clean inputs.
M3  Deployment AUC next to P2 AUC at 4,096 copies, per test and setting, where scored.
"""
import argparse
import glob
import json
import os

import numpy as np
from scipy import integrate, optimize

from experiments import final_report as fr
from experiments.review_report import MAIN_PREFIX, load_rx
from experiments.rq2_controls import build_sets


def auc_two_pure(c2: float) -> float:
    c, s = np.sqrt(c2), np.sqrt(1.0 - c2)
    f = lambda a: (c * np.sqrt(a) + s * np.sqrt(1.0 - a)) ** 2
    part, _ = integrate.quad(f, 0.0, c2, limit=200)
    return float(part + (1.0 - c2))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", default="runs/final_tables")
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", required=True)
    ap.add_argument("--skip-nonneg", action="store_true")
    a = ap.parse_args(argv)
    out = {}

    # ---------------- M1
    c2_star = optimize.brentq(lambda c2: auc_two_pure(c2) - 0.95, 0.05, 0.95, xtol=1e-12)
    kappa = np.log(c2_star) / np.log(0.19)
    out["M1"] = {"auc_at_c2_0.19": auc_two_pure(0.19), "c2_star_auc095": c2_star, "kappa": kappa,
                 "m_auc_at_F": {str(F): float(np.log(c2_star) / np.log(F)) for F in (0.5, 0.75, 0.9, 0.99, 0.999)},
                 "m_star_at_F": {str(F): float(np.log(0.19) / np.log(F)) for F in (0.5, 0.75, 0.9, 0.99, 0.999)}}
    R, D, C, Rn, Dz = fr.load(a.tables)
    MAIN = [s for s in R.setting.unique() if (s.startswith(MAIN_PREFIX) and s.count("|") == 3) or s.startswith("Ising")]
    order = fr.order_settings(MAIN)
    X = load_rx(a.runs, R)
    kt = X[X.kind == "kt"].copy()
    kt["c"] = kt.copies.astype(float).fillna(np.inf)
    ktm = kt.groupby("setting").c.median()
    rows = {}
    for st in order:
        r = R[R.setting == st]
        ms = float(r.helstrom_m_star_median.median())
        valid = int(r.step0_valid.sum())
        k = float(ktm.get(st, np.inf))
        rows[st] = {"m_star": ms, "m_auc": ms * kappa, "kt": k, "valid": valid,
                    "kt_over_m_auc": (k / (ms * kappa)) if np.isfinite(k) else None}
    out["M1"]["settings"] = rows
    ratios = [v["kt_over_m_auc"] for v in rows.values() if v["valid"] >= 3 and v["kt_over_m_auc"] and v["m_auc"] >= 1]
    out["M1"]["kt_over_m_auc_valid_min_max"] = [min(ratios), max(ratios)]
    out["M1"]["kt_over_m_auc_valid_n"] = len(ratios)

    # ---------------- M3 deployment
    dep = X[(X.kind == "deploy") & (X.budget.astype(float) == 4096)]
    P2 = C[C.protocol.eq("P2") & (C.budget.astype(str) == "4096")]
    name = {"Shadow + IF": "ours", "Realness test": "realness", "QAE++ fidelity [trusted]": "QAE++ fid. (trusted)",
            "QAE++ full [trusted]": "QAE++ full (trusted)", "Readout + IF": "readout+IF"}
    T = {}
    for st in order:
        cell = {}
        for det_dep, det_p2 in name.items():
            d = dep[(dep.setting == st) & (dep.det == det_dep)].AUC.astype(float)
            if len(d):
                p = P2[(P2.setting == st) & (P2.det == det_p2)].AUC.astype(float)
                cell[det_dep] = {"deploy": float(d.mean()), "P2": float(p.mean()), "n": int(len(d))}
        sg = X[(X.kind == "sign") & (X.setting == st) & (X.budget.astype(float) == 4096)]
        cell["Sign test"] = {"deploy": float(sg.deploy.astype(float).mean()), "P2": float(sg.P2.astype(float).mean()),
                             "n": int(len(sg))}
        T[st] = cell
    out["M3"] = T

    # ---------------- M2 non-negativity of real-triggered states
    if not a.skip_nonneg:
        M2 = {}
        for st in [s for s in order if "| real" in s]:
            runs = sorted(R[R.setting == st].run.unique())
            per = []
            for run in runs:
                args = json.load(open(os.path.join(run, "results.json")))["args"]
                args["_run"] = run
                sets, _ = build_sets(args, 1000, 1000, 400, None)
                tr = np.asarray(sets["trig"]).astype(np.complex128)
                src = np.asarray(sets["src"]).astype(np.complex128)
                assert np.abs(tr.imag).max() < 1e-5, run
                re_ = tr.real
                neg_any = (re_.min(1) < -1e-6)
                neg_mass = (np.clip(-re_, 0, None) ** 2).sum(1)
                xs = json.load(open(os.path.join(run, "rq2", "review_extras.json")))["sign_exact"]["trig"]["frac_min_negative"]
                per.append({"run": run, "frac_neg_amplitude": float(neg_any.mean()),
                            "median_neg_mass": float(np.median(neg_mass)), "frac_neg_xstring": float(xs),
                            "src_frac_zero_amp": float((np.abs(src.real) < 1e-12).mean()),
                            "src_min_amp": float(src.real.min())})
            M2[st] = {k: float(np.mean([p[k] for p in per])) for k in per[0] if k != "run"}
            M2[st]["n_runs"] = len(per)
            print(st, {k: round(v, 4) for k, v in M2[st].items()}, flush=True)
        out["M2"] = M2
    json.dump(out, open(a.out, "w"), indent=1, default=float)
    print("wrote", a.out)


if __name__ == "__main__":
    main()
