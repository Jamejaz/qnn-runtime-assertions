"""Summary files that the article reads, with every Ising result on the 489 held-out pairs of definite parity.

MNIST values are those of the archive. Ising values come from RUN/rq2/{heldout_dp,heldout_deploy_dp,subspace_checks}
.json (experiments.ising_rescore, experiments.ising_subspace_checks). Writes into --out:
  heldout_p2_long.csv, heldout_summary.{json,md}      experiments.heldout_summary on this population
  journal3_numbers.json, table_detect_rows.tex        experiments.journal_draft3 on this population
  property_checks_{runs,long}.csv, _summary.json      parity (Ising) and blank pixels (MNIST), experiments.property_checks_report
  ising_subspace_runs.csv                             one row per Ising run, check and population
  attackers_runs.csv, attackers_summary.json          the four attackers who keep a property
  ising_population.csv                                all 500 pairs against the 489 pairs, every per-input test

    python -m experiments.article_inputs --manifest MANIFEST.csv --out DIR --shots FILE.json [FILE.json ...]
"""
from __future__ import annotations

import argparse
import csv
import glob
import json
import os
import sys

import numpy as np
import pandas as pd

B = ["16", "64", "256", "1024", "4096"]
DETS = ["ours", "realness", "sign", "signx", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]
SUB = ["parity", "mirror", "support"]
FACTOR = {"QAE++ full (trusted)": 2}
ATTACKERS = [("real", 0.9), ("real", 0.99), ("yz", 0.9), ("yz", 0.99), ("yzm", 0.99), ("yzms", 0.99)]


def rj(*p):
    return json.load(open(os.path.join(*p)))


def dp_property_file(run: str) -> None:
    """RUN/rq2/property_checks_dp.json: the parity check in the format of experiments.property_checks."""
    sc, h = rj(run, "rq2", "subspace_checks.json"), rj(run, "rq2", "heldout_dp.json")
    old = rj(run, "rq2", "property_checks.json")
    d = sc["populations"]["dp"]
    p = d["parity"]
    out = {"run": run, "dataset": "tim", "check": "parity", "n_pairs": d["n_pairs"], "fidelity_mean": d["fidelity_mean"],
           "clean_without_definite_parity": {"sources": 0, "poolA": old["clean_without_definite_parity"]["poolA"]},
           "p_event": {"sources_mean": sc["clean"]["parity"]["sources_dp"]["mean"], "sources_max": sc["clean"]["parity"]["sources_dp"]["max"],
                       "triggered_mean": p["p_triggered"]["mean"]},
           "AUC": p["AUC"], "copies_to_095": p["copies_to_095"],
           "operating_point": {m: dict(rule="any odd outcome", **v) for m, v in p["operating_point"].items()},
           "readout_error": {f"symmetric a={e} b={e}": {m: v for m, v in r["parity"].items() if m != "p_clean_mean"}
                             for e, r in sc["readout_error"].items()}}
    v = h["victim"]
    out["label_rule"] = {"target_rate_src": v["target_rate_src"], "ASR_trig": v["ASR_trig"],
                         "AUC": 0.5 * (1 + v["ASR_trig"] - v["target_rate_src"])}
    json.dump(out, open(os.path.join(run, "rq2", "property_checks_dp.json"), "w"), indent=1)


def subspace_rows(run: str, setting: str) -> list[dict]:
    sc = rj(run, "rq2", "subspace_checks.json")
    rows = []
    for pop, d in sc["populations"].items():
        for c in SUB:
            r = {"run": run, "setting": setting, "seed": sc["seed"], "check": c, "population": pop, "n_pairs": d["n_pairs"],
                 "support_rank": sc["support_rank"]}
            r.update({f"AUC_{m}": d[c]["AUC"][m] for m in B})
            r.update(copies_grid=d[c]["copies_to_095"]["grid"], copies_pow2=d[c]["copies_to_095"]["pow2"],
                     AUC_deploy_4096=d[c]["AUC_deploy_4096"], share_of_deviation=d[c]["share_of_deviation"]["mean"],
                     p_triggered=d[c]["p_triggered"]["mean"], p_clean_max=sc["clean"][c]["sources_dp" if pop == "dp" else "sources_all"]["max"],
                     **{f"{k}_4096": d[c]["operating_point"]["4096"][k] for k in ("TPR", "FPR_src", "FPR_deploy")})
            if pop == "dp" and c != "support":
                r.update({f"RO_{e}_{k}_4096": x[c]["4096"][k] for e, x in sc["readout_error"].items() for k in ("AUC", "TPR", "FPR_src")})
                r.update({f"RO_{e}_p_clean": x[c]["p_clean_mean"] for e, x in sc["readout_error"].items()})
            rows.append(r)
    return rows


def first_reach(auc: dict, factor: int = 1) -> float:
    return next((int(m) * factor for m in B if auc[m] >= 0.95), np.inf)


def attacker_row(run: str, shots: dict) -> dict:
    res, h, sc = rj(run, "results.json"), rj(run, "rq2", "heldout_dp.json"), rj(run, "rq2", "subspace_checks.json")
    att, d = res["attack"], sc["populations"]["dp"]
    ctrl = [rj(run, f"control_s{m}.json")["independent_clean_fooled_by_trigger"] for m in (1, 2, 3)]
    gh = os.path.join(run, "generator_history.json")
    hist = rj(gh) if os.path.exists(gh) else []
    r = {"run": run, "seed": res["args"]["seed"], "trigger": res["args"]["trigger"], "fstar": res["args"]["fidelity"],
         "lam_s": res["args"].get("lam_s"), "support_term": res["args"].get("support_term") if res["args"].get("lam_s") else None,
         "generator_epochs": max(0, len(hist) - 1), "F_mean_test": att["trigger_fidelity_mean"], "F_mean_heldout": h["fidelity"]["mean"],
         "F_q05_heldout": h["fidelity"]["quantiles"]["0.05"], "F_q95_heldout": h["fidelity"]["quantiles"]["0.95"],
         "clean_CA": att["clean_model_CA"], "victim_CA": att["victim_CA"], "ASR": att["victim_ASR"],
         "clean_model_fooling": att["clean_model_fooling_rate"], "transfer_indep_mean": float(np.mean(ctrl)),
         "kt_copies": h["known_trigger"]["copies_needed"]}
    for k in ("exact", "1024", "4096"):
        s = shots[run]["shots"][k]
        r.update({f"valid_{k}": bool(s["step0_valid"]), f"ASR_{k}": s["ASR"], f"dCA_{k}": s["dCA"]})
    for c in SUB:
        r[f"share_{c}"], r[f"p_{c}"] = d[c]["share_of_deviation"]["mean"], d[c]["p_triggered"]["mean"]
        r[f"copies_pow2_{c}"] = d[c]["copies_to_095"]["pow2"]
        r[f"TPR_{c}"], r[f"FPR_{c}"] = d[c]["operating_point"]["4096"]["TPR"], d[c]["operating_point"]["4096"]["FPR_src"]
        r.update({f"AUC_{c}_{m}": d[c]["AUC"][m] for m in B})
    for t in DETS:
        r.update({f"AUC_{t}_{m}": h["P2"][m][t]["AUC"] for m in B})
    return r


def attackers(out: str, shot_files: list[str]) -> None:
    shots = {}
    for f in shot_files:
        shots.update(rj(f))
    rows = [attacker_row(f"runs/rq3/tim_qnn2_d10_p10_s{s}_{t}_F{f}", shots) for t, f in ATTACKERS for s in range(5)]
    R = pd.DataFrame(rows)
    R.to_csv(os.path.join(out, "attackers_runs.csv"), index=False)
    summ = {}
    for (t, f), g in R.groupby(["trigger", "fstar"]):
        assert sorted(g.seed) == [0, 1, 2, 3, 4], (t, f)
        kt = [np.inf if c is None or not np.isfinite(c) else c for c in g.kt_copies]
        e = {"n_seeds": 5, "F_mean": float(g.F_mean_test.mean()), "F_heldout_mean": float(g.F_mean_heldout.mean()),
             "F_range_max": float((g.F_q95_heldout - g.F_q05_heldout).max()), "ASR_mean": float(g.ASR.mean()), "ASR_min": float(g.ASR.min()),
             "dCA_max_exact": float((g.clean_CA - g.victim_CA).max()), "clean_model_fooling_mean": float(g.clean_model_fooling.mean()),
             "transfer_indep_mean": float(g.transfer_indep_mean.mean()), "kt_copies_median": float(np.median(kt)),
             "kt_seeds_reaching": int(np.isfinite(kt).sum()), "dets": {}}
        for k in ("exact", "1024", "4096"):
            e[f"valid_{k}"] = int(g[f"valid_{k}"].sum())
        for c in SUB:
            e[f"share_{c}"] = {"mean": float(g[f"share_{c}"].mean()), "min": float(g[f"share_{c}"].min()), "max": float(g[f"share_{c}"].max())}
        for t_ in SUB + DETS:
            A = [{m: r[f"AUC_{t_}_{m}"] for m in B} for _, r in g.iterrows()]
            first = [first_reach(a, FACTOR.get(t_, 1)) for a in A]
            e["dets"][t_] = {"AUC_mean": {m: float(np.mean([a[m] for a in A])) for m in B},
                             "AUC_min": {m: float(min(a[m] for a in A)) for m in B}, "AUC_max": {m: float(max(a[m] for a in A)) for m in B},
                             "copies_needed_median": float(np.median(first)), "seeds_reaching_095": int(np.isfinite(first).sum())}
            if t_ in SUB:
                p2 = [np.inf if x is None or not np.isfinite(x) else x for x in g[f"copies_pow2_{t_}"]]
                e["dets"][t_]["copies_pow2_median"] = float(np.median(p2))
                e["dets"][t_]["TPR_4096"], e["dets"][t_]["FPR_4096"] = float(g[f"TPR_{t_}"].mean()), float(g[f"FPR_{t_}"].max())
        summ[f"{t}_F{f}"] = e
    json.dump(summ, open(os.path.join(out, "attackers_summary.json"), "w"), indent=1, default=float)


def population_table(out: str, runs: list[tuple[str, str]]) -> float:
    rows = []
    for run, st in runs:
        h, sc = rj(run, "rq2", "heldout_dp.json"), rj(run, "rq2", "subspace_checks.json")
        for t in SUB:
            rows.append({"run": run, "setting": st, "test": t, "AUC_all_500": sc["populations"]["all"][t]["AUC"]["4096"],
                         "AUC_489": sc["populations"]["dp"][t]["AUC"]["4096"]})
        for t in DETS:
            rows.append({"run": run, "setting": st, "test": t, "AUC_all_500": h["all_500"]["P2"]["4096"][t]["AUC"],
                         "AUC_489": h["P2"]["4096"][t]["AUC"]})
    pd.DataFrame(rows).to_csv(os.path.join(out, "ising_population.csv"), index=False)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--shots", nargs="+", required=True, help="finite_shot_validity outputs of the main and attacker runs")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    os.environ["QSB_ISING_POPULATION"], os.environ["REVISION_DIR"] = "dp", a.out
    man = list(csv.DictReader(open(a.manifest)))
    col = "run_id" if "run_id" in man[0] else "run"
    ising = [(r[col], r["setting"]) for r in man if os.path.basename(r[col]).startswith("tim_") and r["role"].startswith("main")]
    assert len(ising) == 55, len(ising)
    att = [(f"runs/rq3/tim_qnn2_d10_p10_s{s}_{t}_F{f}", f"Ising | QNN2-10 | 10% dirty-label | {t} F*={f}")
           for t, f in ATTACKERS if t != "real" for s in range(5)]
    for run, _ in ising:
        dp_property_file(run)
    pd.DataFrame([r for run, st in ising + att for r in subspace_rows(run, st)]).to_csv(os.path.join(a.out, "ising_subspace_runs.csv"), index=False)
    population_table(a.out, ising + att)
    attackers(a.out, a.shots)
    from experiments import heldout_summary, journal_draft3, property_checks_report
    heldout_summary.main(["--out", a.out])
    st_file = os.path.join(a.out, "heldout_structure.json")
    journal_draft3.main(["--primary", "heldout", "--out", a.out, "--structure", st_file])
    tmp = os.path.join(a.out, "_manifest_165.csv")          # the format that property_checks_report reads
    with open(tmp, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["run_id", "role", "setting", "seed"])
        w.writerows([[r[col], "main" if r["role"].startswith("main") else "generality", r["setting"], r["seed"]] for r in man
                     if "_yz" not in r[col]])
    property_checks_report.main(["--manifest", tmp, "--out", a.out])
    os.remove(tmp)
    print("wrote", a.out)


if __name__ == "__main__":
    main(sys.argv[1:])
