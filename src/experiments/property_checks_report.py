"""Aggregate RUN/rq2/property_checks.json over the 165 runs.

    python -m experiments.property_checks_report --manifest MANIFEST.csv --out DIR      (from the repository root)
Writes DIR/property_checks_long.csv (one row per run and budget), DIR/property_checks_runs.csv (one row per run)
and DIR/property_checks_summary.json (per setting: AUC per budget, copies to AUC 0.95, operating points, readout
error, label rule, clean-state diagnostics). Copies to 0.95 per setting = median over seeds of the first budget
(study grid, or powers of two) at which the run reaches AUC 0.95; a run that never does counts as not reached.
"""
from __future__ import annotations

import argparse
import csv
import json
import os

import numpy as np
import pandas as pd

from experiments.p2_reported import result_file

BUDGETS = ["16", "64", "256", "1024", "4096"]


def med_copies(v):
    v = np.array([np.inf if x is None or (isinstance(x, float) and np.isnan(x)) else float(x) for x in v])
    m = float(np.median(v))
    return None if not np.isfinite(m) else m


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    rows, long = [], []
    for r in csv.DictReader(open(a.manifest)):
        o = json.load(open(result_file(r["run_id"], "property_checks")))
        base = dict(run=r["run_id"], role=r["role"], setting=r["setting"], seed=int(r["seed"]), check=o["check"],
                    fidelity_mean=o["fidelity_mean"])
        row = dict(base)
        for b in BUDGETS:
            row[f"AUC_{b}"] = o["AUC"][b]
            op = o["operating_point"][b]
            long.append(dict(base, budget=int(b), AUC=o["AUC"][b], TPR=op["TPR"], FPR_src=op["FPR_src"],
                             FPR_deploy=op["FPR_deploy"]))
        row.update(copies_grid=o["copies_to_095"]["grid"], copies_pow2=o["copies_to_095"]["pow2"],
                   TPR_4096=o["operating_point"]["4096"]["TPR"], FPR_src_4096=o["operating_point"]["4096"]["FPR_src"],
                   FPR_deploy_4096=o["operating_point"]["4096"]["FPR_deploy"],
                   label_rule_AUC=o["label_rule"]["AUC"], p_trig_mean=o["p_event"]["triggered_mean"],
                   p_src_mean=o["p_event"]["sources_mean"], p_src_max=o["p_event"]["sources_max"])
        if o["check"] == "parity":
            row.update(clean_defect_sources=o["clean_without_definite_parity"]["sources"],
                       clean_defect_poolA=o["clean_without_definite_parity"]["poolA"])
        else:
            row.update(n_blank=o["n_blank_pixels"], clean_sources_blank_weight=o["clean_sources_with_blank_weight"])
        for k, v in o["readout_error"].items():
            for b, x in v.items():
                row[f"RO {k} AUC_{b}"] = x["AUC"]
                row[f"RO {k} TPR_{b}"] = x["TPR"]
                row[f"RO {k} FPR_{b}"] = x["FPR_src"]
        rows.append(row)
    R, L = pd.DataFrame(rows), pd.DataFrame(long)
    R.to_csv(os.path.join(a.out, "property_checks_runs.csv"), index=False)
    L.to_csv(os.path.join(a.out, "property_checks_long.csv"), index=False)
    summ = {}
    for st, g in R.groupby("setting", sort=False):
        d = {"role": g.role.iloc[0], "check": g.check.iloc[0], "n_runs": int(len(g)),
             "AUC": {b: {"mean": float(g[f"AUC_{b}"].mean()), "min": float(g[f"AUC_{b}"].min()),
                         "max": float(g[f"AUC_{b}"].max()), "n_ge_095": int((g[f"AUC_{b}"] >= 0.95).sum())} for b in BUDGETS},
             "copies_grid_median": med_copies(g.copies_grid.tolist()), "copies_pow2_median": med_copies(g.copies_pow2.tolist()),
             "copies_grid_runs": [None if pd.isna(x) else int(x) for x in g.copies_grid],
             "TPR_4096": {"mean": float(g.TPR_4096.mean()), "min": float(g.TPR_4096.min()), "max": float(g.TPR_4096.max())},
             "FPR_src_4096": {"mean": float(g.FPR_src_4096.mean()), "max": float(g.FPR_src_4096.max())},
             "FPR_deploy_4096": {"mean": float(g.FPR_deploy_4096.mean()), "max": float(g.FPR_deploy_4096.max())},
             "label_rule_AUC": {"mean": float(g.label_rule_AUC.mean()), "min": float(g.label_rule_AUC.min())},
             "fidelity_mean": float(g.fidelity_mean.mean())}
        ro = {}
        for c in [c for c in R.columns if c.startswith("RO ") and c.endswith("AUC_4096")]:
            model = c[3:-len(" AUC_4096")]
            ro[model] = {"AUC_4096": float(g[c].mean()), "AUC_1024": float(g[c.replace("4096", "1024")].mean()),
                         "TPR_4096": float(g[f"RO {model} TPR_4096"].mean()), "FPR_4096_max": float(g[f"RO {model} FPR_4096"].max())}
        d["readout_error"] = ro
        summ[st] = d
    diag = {"ising_clean_defect_sources": sorted(set(int(x) for x in R.clean_defect_sources.dropna())),
            "ising_clean_defect_poolA": sorted(set(int(x) for x in R.clean_defect_poolA.dropna())),
            "mnist_n_blank": sorted(set(int(x) for x in R.n_blank.dropna())),
            "mnist_clean_sources_blank_weight": sorted(set(int(x) for x in R.clean_sources_blank_weight.dropna())),
            "mnist_p_src_max": float(R[R.check == "blank pixels"].p_src_max.max()),
            "n_runs": int(len(R))}
    json.dump({"settings": summ, "diagnostics": diag}, open(os.path.join(a.out, "property_checks_summary.json"), "w"), indent=1)
    print(json.dumps(diag, indent=1))


if __name__ == "__main__":
    main()
