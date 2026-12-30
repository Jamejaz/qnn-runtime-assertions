"""Collect every finished run into tidy tables.

Every number in the final reports is computed from these tables, and the tables are read straight from the
run folders' JSON files, so a reader can trace any value back to one file.

    python -m experiments.final_tables --runs runs --out <folder>

Writes
  runs.csv       one row per run: settings, attack (Step 0), transfer to independent clean models, Helstrom floor
  detectors.csv  one row per run x source x detector x protocol x budget: AUC, TPR@5%FPR, F1 where reported
  realness.csv   realness test error rates: FPR on clean negatives / source images, TPR on triggered inputs
  dose.csv       dose-response verdicts: main test (pi = 1) and the contamination sweep, per model and repetition
"""
import argparse
import glob
import json
import os

import pandas as pd

SKIP = ("_laptop", "_interrupted", "pilots")
PROT = {"P1 (as RQ2)": "P1", "C0 label flip only": "C0", "P2 trigger only": "P2"}
LAM2 = {"mnist": 0.8, "tim": 0.0}


def load(path):
    with open(path) as fh:
        return json.load(fh)


def settings(a):
    data = a.get("data", "mnist")
    s = dict(data=data, arch=a.get("arch", "qnn1"), depth=int(a.get("depth", 10)), rate=float(a.get("rate", 0.1)),
             readout=a.get("readout_norm", "batchnorm"), poison=a.get("poison", "dirty"),
             lam1=float(a.get("lam1", 0.2)), lam2=float(a.get("lam2", LAM2[data]) if a.get("lam2") is not None else LAM2[data]),
             fidelity=a.get("fidelity"), trigger=a.get("trigger") or "published", seed=int(a["seed"]))
    s["fidelity"] = float(s["fidelity"]) if s["fidelity"] is not None else None
    model = {"qnn1": "QNN1", "qnn2": "QNN2", "qnn3": "QNN3", "sel": "SEL"}[s["arch"]] + f"-{s['depth']}"
    parts = ["MNIST" if data == "mnist" else "Ising", model]
    if s["readout"] != "batchnorm":
        parts.append("no BatchNorm")
    parts.append(f"{s['rate'] * 100:g}% " + ("clean-label" if s["poison"] == "clean" else "dirty-label"))
    if s["lam1"] != 0.2:
        parts.append(f"KD loss {s['lam1']:g}")
    if s["lam2"] != LAM2[data]:
        parts.append(f"freq loss {s['lam2']:g}")
    parts.append("published" if s["fidelity"] is None else f"{s['trigger']} F*={s['fidelity']:g}")
    s["setting"] = " | ".join(parts)
    return s


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    folders = sorted(os.path.dirname(p) for p in glob.glob(os.path.join(a.runs, "rq[13]", "*", "results.json")))
    folders = [f for f in folders if not any(k in f for k in SKIP)]
    runs, det, real, dose = [], [], [], []
    for f in folders:
        r = load(os.path.join(f, "results.json"))
        s = settings(r["args"])
        run = os.path.relpath(f, os.path.dirname(a.runs.rstrip("/")) or ".")
        row = dict(run=run, **s)
        at = r["attack"]
        for k, v in at.items():
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                row[k] = v
            elif isinstance(v, dict) and all(isinstance(x, (int, float)) for x in v.values()):
                for q, x in v.items():
                    row[f"{k}_{q}"] = x
        row["CA_drop"] = row["clean_model_CA"] - row["victim_CA"]
        row["step0_valid"] = bool(row["victim_ASR"] >= 0.90 and row["CA_drop"] <= 0.05)
        fooled = [load(p)["independent_clean_fooled_by_trigger"] for p in sorted(glob.glob(os.path.join(f, "control_s[123].json")))]
        row["independent_fooled_mean"] = sum(fooled) / len(fooled) if fooled else None
        row["n_independent"] = len(fooled)
        d = r["defense"]
        row["inference_skipped"] = d.get("inference_skipped")
        hp = os.path.join(f, "rq2", "helstrom.json")
        if os.path.isfile(hp):
            h = load(hp)["P2"]
            row["helstrom_m_star_median"] = h["m_star_quantiles"]["0.5"]
            row["helstrom_m_star_q05"] = h["m_star_quantiles"]["0.05"]
            row["helstrom_m_star_q95"] = h["m_star_quantiles"]["0.95"]
            row["helstrom_budget_mean_error_le_0.05"] = h["smallest_budget_mean_error_le_0.05"]
            row["P2_pair_fidelity_mean"] = h["fidelity_mean"]
        runs.append(row)
        # RQ1: output-based training-set detectors at each shot count
        for shots, dets in d["training_set"].items():
            for name, m in dets.items():
                det.append(dict(run=run, source="rq1", detector=name, protocol="training pool", budget=shots,
                                AUC=m.get("AUC"), TPR=m.get("TPR@5%FPR"), F1=m.get("F1")))
        # RQ2: training-pool detection (P1-like, the original RQ2 protocol)
        p2 = os.path.join(f, "rq2", "results.json")
        if os.path.isfile(p2):
            for budget, dets in load(p2)["training_set"].items():
                for name, m in dets.items():
                    det.append(dict(run=run, source="rq2", detector=name, protocol="training pool", budget=budget,
                                    AUC=m.get("AUC"), TPR=m.get("TPR@5%FPR"), F1=m.get("F1 (calibrated threshold)")))
        # controls: ours + ablations + realness (ring pairs), baselines (A16), all 28 pairs (A5)
        for src, fn in (("controls", "controls.json"), ("baselines", "controls_baselines.json"),
                        ("allpairs", "controls_allpairs.json")):
            p = os.path.join(f, "rq2", fn)
            if not os.path.isfile(p):
                continue
            for budget, dets in load(p)["results"].items():
                for name, prots in dets.items():
                    for prot, m in prots.items():
                        # pool-level baselines (QSentry, spectral) store [mean, sd] over pool draws
                        v = {k: (m[k][0] if isinstance(m.get(k), list) else m.get(k)) for k in ("AUC", "TPR@5%FPR", "F1")}
                        sd = m["AUC"][1] if isinstance(m.get("AUC"), list) else None
                        det.append(dict(run=run, source=src, detector=name, protocol=PROT.get(prot, prot), budget=budget,
                                        AUC=v["AUC"], TPR=v["TPR@5%FPR"], F1=v["F1"], AUC_sd_over_draws=sd))
        p = os.path.join(f, "rq2", "realness_null.json")
        if os.path.isfile(p):
            rn = load(p)
            for budget, m in rn["results"].items():
                for i, alpha in enumerate(rn["alphas"]):
                    real.append(dict(run=run, budget=budget, alpha=alpha, FPR_neg=m["FPR_neg"][i],
                                     FPR_src=m["FPR_src"][i], TPR_trig=m["TPR_trig"][i]))
        p = os.path.join(f, "rq2", "dose_response.json")
        if os.path.isfile(p):
            dr = load(p)
            succ = dr["setup"].get("exact_trigger_success_on_Du", {})
            for model, m in dr["main_pi1"].items():
                dose.append(dict(run=run, model=model, pi=1.0, rep="main", detected=m["detected"], c_star=m["c_star"],
                                 gap=m["gap"], p=m["p"], target_localised=m.get("target_localised"),
                                 trigger_success=succ.get(model)))
            for model, by_pi in dr["pi_sweep"].items():
                for pi, reps in by_pi.items():
                    for i, m in enumerate(reps):
                        dose.append(dict(run=run, model=model, pi=float(pi), rep=i, detected=m["detected"],
                                         c_star=m["c_star"], gap=m["gap"], p=m["p"], target_localised=None,
                                         trigger_success=succ.get(model)))
    for name, rows in (("runs", runs), ("detectors", det), ("realness", real), ("dose", dose)):
        pd.DataFrame(rows).to_csv(os.path.join(a.out, f"{name}.csv"), index=False)
        print(f"{name}.csv: {len(rows)} rows")
    print(f"run folders: {len(folders)}")


if __name__ == "__main__":
    main()
