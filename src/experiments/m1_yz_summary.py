"""Summary of the parity-preserving attacker (experiments.m1_yz), beside the trained real (RY + CZ) trigger at the same
bounds. Conventions as Table 4 / heldout_summary: mean P2 AUC over the 5 seeds on the held-out pairs; copies needed =
median over seeds of the first budget with AUC >= 0.95 (not reached = inf), QAE++ full counted at 2m copies; Step 0 =
ASR >= 0.90 and clean-accuracy drop <= 0.05, from exact readout and from 1,024 / 4,096 shots (finite_shot_validity).

    python -m experiments.m1_yz_summary --out DIR      (reads runs/rq3/tim_qnn2_d10_p10_s*_{yz,real}_F{0.9,0.99})
Writes DIR/m1_yz_summary.json, DIR/m1_yz_runs.csv, DIR/m1_yz_summary.md.
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd
from scipy import stats

BUDGETS = [16, 64, 256, 1024, 4096]
DETS = ["ours", "ours 1-qubit", "ours Z only", "realness", "sign", "signx", "QAE++ fid. (trusted)",
        "QAE++ full (trusted)", "readout+IF", "parity"]
FACTOR = {"QAE++ full (trusted)": 2}
SEEDS = [0, 1, 2, 3, 4]
FSTARS = [0.9, 0.99]


def ci(v):
    v = np.asarray(v, float)
    return float(v.mean()), float(stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)))


def first_reach(aucs: dict, factor: int = 1) -> float:
    return next((b * factor for b in BUDGETS if aucs.get(b, 0) >= 0.95), np.inf)


def run_record(run: str, shots: dict) -> dict:
    res = json.load(open(os.path.join(run, "results.json")))
    att = res["attack"]
    h = json.load(open(os.path.join(run, "rq2", "heldout.json")))
    pc = json.load(open(os.path.join(run, "rq2", "property_checks.json")))
    dose = json.load(open(os.path.join(run, "rq2", "dose_response.json")))
    ctrl = [json.load(open(os.path.join(run, f"control_s{m}.json")))["independent_clean_fooled_by_trigger"] for m in (1, 2, 3)]
    rec = {"run": run, "seed": res["args"]["seed"], "trigger": res["args"]["trigger"], "fstar": res["args"]["fidelity"],
           "F_mean_test": att["trigger_fidelity_mean"], "F_mean_heldout": h["fidelity"]["mean"],
           "F_q05_heldout": h["fidelity"]["quantiles"]["0.05"], "F_q95_heldout": h["fidelity"]["quantiles"]["0.95"],
           "clean_CA": att["clean_model_CA"], "victim_CA": att["victim_CA"], "ASR": att["victim_ASR"],
           "clean_model_fooling": att["clean_model_fooling_rate"], "transfer_indep_mean": float(np.mean(ctrl)),
           "ASR_heldout": h["victim"]["ASR_trig"], "kt_copies": h["known_trigger"]["copies_needed"],
           "helstrom_budget": h["helstrom"]["smallest_budget_mean_error_le_0.05"],
           "parity_p_event_trig_mean": pc["p_event"]["triggered_mean"], "parity_copies_pow2": pc["copies_to_095"]["pow2"],
           "dose_victim": bool(dose["main_pi1"]["victim"]["detected"]),
           "dose_controls": int(sum(v["detected"] for k, v in dose["main_pi1"].items() if k != "victim")),
           "dose_n_controls": int(sum(1 for k in dose["main_pi1"] if k != "victim"))}
    s = shots.get(run)
    for key in ("exact", "1024", "4096"):
        rec[f"step0_{key}"] = None if s is None else bool(s["shots"][key]["step0_valid"])
        rec[f"ASR_{key}"] = None if s is None else s["shots"][key]["ASR"]
        rec[f"dCA_{key}"] = None if s is None else s["shots"][key]["dCA"]
    for m in BUDGETS:
        for d in DETS:
            rec[f"AUC_{d}_{m}"] = float(pc["AUC"][str(m)]) if d == "parity" else float(h["P2"][str(m)][d]["AUC"])
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--shots-yz", default=None, help="finite_shot_validity output of the yz runs")
    ap.add_argument("--shots-real", default="results/aggregate/round2/finite_shot.json")
    a = ap.parse_args(argv)
    shots = {}
    for f in (a.shots_yz or os.path.join(a.out, "finite_shot_yz.json"), a.shots_real):
        if f and os.path.exists(f):
            shots.update(json.load(open(f)))
    rows = []
    for trig in ("yz", "real"):
        for fs in FSTARS:
            for s in SEEDS:
                run = f"runs/rq3/tim_qnn2_d10_p10_s{s}_{trig}_F{fs}"
                if os.path.exists(os.path.join(run, "rq2", "dose_response.json")) and \
                        os.path.exists(os.path.join(run, "rq2", "property_checks.json")):
                    rows.append(run_record(run, shots))
    R = pd.DataFrame(rows)
    R.to_csv(os.path.join(a.out, "m1_yz_runs.csv"), index=False)
    summ = {}
    for (trig, fs), g in R.groupby(["trigger", "fstar"]):
        key = f"{trig}_F{fs}"
        e = {"n_seeds": int(len(g)), "F_mean": float(g.F_mean_test.mean()), "ASR_mean": float(g.ASR.mean()),
             "F_range_max": float((g.F_q95_heldout - g.F_q05_heldout).max()),
             "ASR_min": float(g.ASR.min()), "dCA_max_exact": float((g.clean_CA - g.victim_CA).max()),
             "clean_model_fooling_mean": float(g.clean_model_fooling.mean()),
             "transfer_indep_mean": float(g.transfer_indep_mean.mean()),
             "kt_copies_median": float(np.median([c if (c and np.isfinite(c)) else np.inf for c in g.kt_copies])),
             "kt_seeds_reaching": int(sum(bool(c and np.isfinite(c)) for c in g.kt_copies)),
             "helstrom_budget_median": float(np.median(g.helstrom_budget)),
             "parity_p_event_trig_max": float(g.parity_p_event_trig_mean.max()),
             "dose_victims_flagged": int(g.dose_victim.sum()), "dose_controls_flagged": int(g.dose_controls.sum()),
             "dose_controls_n": int(g.dose_n_controls.sum()), "dets": {}}
        for k in ("exact", "1024", "4096"):
            col = g[f"step0_{k}"]
            e[f"step0_valid_{k}"] = None if col.isna().any() else int(col.sum())
        for d in DETS:
            per_seed = {r["seed"]: {m: r[f"AUC_{d}_{m}"] for m in BUDGETS} for _, r in g.iterrows()}
            mean4096, hw = ci([v[4096] for v in per_seed.values()])
            firsts = [first_reach(v, FACTOR.get(d, 1)) for v in per_seed.values()]
            e["dets"][d] = {"AUC_mean": {str(m): float(np.mean([v[m] for v in per_seed.values()])) for m in BUDGETS},
                            "AUC4096_halfwidth": hw, "AUC4096_min": float(min(v[4096] for v in per_seed.values())),
                            "AUC4096_max": float(max(v[4096] for v in per_seed.values())),
                            "copies_needed_median": float(np.median(firsts)),
                            "seeds_reaching_095": int(sum(np.isfinite(firsts)))}
        best = max((d for d in DETS), key=lambda d: e["dets"][d]["AUC_mean"]["4096"])
        e["best_4096"] = {"det": best, "AUC_mean": e["dets"][best]["AUC_mean"]["4096"]}
        summ[key] = e
    json.dump(summ, open(os.path.join(a.out, "m1_yz_summary.json"), "w"), indent=1, default=float)
    L = ["# Parity-preserving (yz) attacker vs the real (RY + CZ) trigger, Ising, held-out P2 pairs", ""]
    for key, e in summ.items():
        L.append(f"## {key}: {e['n_seeds']} seeds, F {e['F_mean']:.4f}, ASR mean {e['ASR_mean']:.3f} (min {e['ASR_min']:.3f}), "
                 f"max dCA {e['dCA_max_exact']:.3f}; Step 0 exact/1024/4096: {e['step0_valid_exact']}/{e['step0_valid_1024']}/"
                 f"{e['step0_valid_4096']}; clean-model fooling {e['clean_model_fooling_mean']:.3f}, independent clean models "
                 f"{e['transfer_indep_mean']:.3f}; known trigger {e['kt_copies_median']:g}; dose victims {e['dose_victims_flagged']}/"
                 f"{e['n_seeds']}, controls {e['dose_controls_flagged']}/{e['dose_controls_n']}")
        L += ["", "| test | AUC@4096 mean (min-max) | copies (median) | seeds ≥0.95 |", "|---|---|---|---|"]
        for d, v in e["dets"].items():
            L.append(f"| {d} | {v['AUC_mean']['4096']:.3f} ({v['AUC4096_min']:.3f}-{v['AUC4096_max']:.3f}) | "
                     f"{v['copies_needed_median']:g} | {v['seeds_reaching_095']} |")
        L.append("")
    open(os.path.join(a.out, "m1_yz_summary.md"), "w").write("\n".join(L))
    print("\n".join(L))


if __name__ == "__main__":
    main()
