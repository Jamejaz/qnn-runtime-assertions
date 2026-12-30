"""RQ3 summary: how attack success and detectability change with the trigger's fidelity.

    python -m experiments.rq3_report --seed 0 --constraint shrink   > runs/rq3/summary_s0_shrink.md
    python -m experiments.rq3_report --seed 0 --constraint project  > runs/rq3/summary_s0_proj.md

Reads runs/rq3/qnn1_d10_p10_s{seed}_{trigger}_F{F}[_proj] and, as the no-limit reference, the RQ1 run
runs/rq1/qnn1_d10_p10_s{seed} (the published QS-UAP trigger).

Copy counts are compared with the Helstrom bound only as an interpretation (Option_B_Research_Plan.md 5f):
m* = ln(0.19) / ln(F) copies let an optimal measurement that KNOWS both states reach 5% average error.
Two detector criteria are shown: AUC >= 0.95 (the pre-registered RQ2/RQ3 criterion) and TPR >= 0.95 at
5% FPR, which is the closer match to "5% error" (balanced error <= 5% at that operating point).
"""
from __future__ import annotations

import argparse
import json
import math
import os

OURS = "Shadow, input state, XYZ 1+2-qubit + IF  [ours]"
DETECTORS = [
    (OURS, "Input shadows XYZ 1+2-qubit (ours)"),
    ("Shadow, input state, XYZ 1-qubit only + IF  [ablation]", "Input shadows, 1-qubit only"),
    ("Shadow, input state, Z only + IF  [ablation]", "Input shadows, Z only"),
    ("Shadow, after QNN, XYZ 1+2-qubit + IF  [variant]", "Shadows after the QNN"),
    ("Readout (Z, model output) + IF  [reference-set control]", "Model readout + IF (output, trusted set)"),
    ("QAE++ fidelity only [trusted set only]", "QAE++ fidelity, trusted set"),
    ("QAE++ full score [trusted set only]", "QAE++ full (2S copies), trusted set"),
    ("QAE++ full score [as designed: clean training set]", "QAE++ full (2S copies), clean training set"),
    ("QAE++ full score [poisoned training set]", "QAE++ full (2S copies), poisoned set"),
    ("QSentry-ICA (best d,K)", "QSentry-ICA, oracle d and K (output)"),
]
LEVELS = ["0.5", "0.75", "0.9", "0.99", "0.999"]


def load(run):
    p1, p2 = os.path.join(run, "results.json"), os.path.join(run, "rq2", "results.json")
    if not (os.path.exists(p1) and os.path.exists(p2)):
        return None
    return json.load(open(p1)), json.load(open(p2))


def m_star(F):
    return math.log(0.19) / math.log(F) if 0 < F < 1 else float("nan")


def first_copies(ts, det, metric, thr=0.95):
    hits = [int(S) for S in ts if S != "exact" and ts[S][det][metric] >= thr]
    return min(hits) if hits else None


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--constraint", default="shrink", choices=["shrink", "project"])
    ap.add_argument("--root", default="runs")
    a = ap.parse_args(argv)
    suf = "_proj" if a.constraint == "project" else ""
    rows = []
    ref = load(os.path.join(a.root, "rq1", f"qnn1_d10_p10_s{a.seed}"))
    if ref:
        rows.append(("published", "no limit", ref))
    for trig in ("full", "real"):
        for F in LEVELS:
            r = load(os.path.join(a.root, "rq3", f"qnn1_d10_p10_s{a.seed}_{trig}_F{F}{suf}"))
            if r:
                rows.append((trig, F, r))
    if not rows:
        print("no runs found")
        return

    mode = ("projected training (optimised inside the constraint)" if a.constraint == "project"
            else "published stopping rule, then post-hoc shrink of all angles (the stronger of the two methods "
                 "compared in experiments.pilot_constraint)")
    out = [f"# RQ3: stealth vs attack success vs detectability (seed {a.seed})", "",
           f"Constraint enforcement: **{mode}**. 'full' = QS-UAP generator (Rot + CZ); 'real' = adaptive RY + CZ "
           "generator (states stay real, so every odd-Y Pauli stays 0). 'published' = the unconstrained QS-UAP trigger "
           "from RQ1, same seed, same clean model.", "",
           "## 1. Attack", "",
           "| Trigger | F* | Mean F (5% quantile) | Helstrom m* (copies, median F) | Clean model fooled | Victim CA | ASR | Step 0 valid (ASR >= 0.90, CA drop <= 0.05) |",
           "|---|---|---|---|---|---|---|---|"]
    for trig, F, (r1, _) in rows:
        at = r1["attack"]
        q = at["trigger_fidelity_quantiles"]
        ms = m_star(q["0.5"])
        valid = at["victim_ASR"] >= 0.90 and at["clean_model_CA"] - at["victim_CA"] <= 0.05
        out.append(f"| {trig} | {F} | {at['trigger_fidelity_mean']:.3f} ({q['0.05']:.3f}) | {ms:.1f} | "
                   f"{at['clean_model_fooling_rate']:.3f} | {at['victim_CA']:.3f} | {at['victim_ASR']:.3f} | {'yes' if valid else '**no**'} |")
    out += ["", "'Clean model fooled' = share of triggered test inputs the clean model (the one the trigger was trained "
            "against) already sends to the target class; low values mean the backdoor comes from poisoning alone.", ""]

    budgets = [S for S in rows[0][2][1]["training_set"]]
    for metric, title in (("AUC", "AUC"), ("TPR@5%FPR", "TPR at 5% FPR")):
        out += [f"## 2{'a' if metric == 'AUC' else 'b'}. Training-set setting: {title} by copies per input", ""]
        for det, label in DETECTORS:
            out += [f"**{label}**", "", "| Trigger | F* | " + " | ".join(budgets) + " |", "|---|---|" + "---|" * len(budgets)]
            for trig, F, (_, r2) in rows:
                ts = r2["training_set"]
                if det not in ts[budgets[0]]:
                    continue
                out.append(f"| {trig} | {F} | " + " | ".join(f"{ts[S][det][metric]:.3f}" for S in budgets) + " |")
            out.append("")

    out += ["## 3. Copies needed vs the Helstrom bound", "",
            "First budget in {16, 64, 256, 1024, 4096} reaching the criterion; '>4096' = not reached. "
            "QAE++ full uses 2S copies at budget S (value shown is S).", "",
            "| Trigger | F* | m* | " + " | ".join(lbl for _, lbl in DETECTORS[:7]) + " |",
            "|---|---|---|" + "---|" * 7]
    for trig, F, (r1, r2) in rows:
        ts = r2["training_set"]
        ms = m_star(r1["attack"]["trigger_fidelity_quantiles"]["0.5"])
        cells = []
        for det, _ in DETECTORS[:7]:
            if det not in ts[budgets[0]]:
                cells.append("–")
                continue
            c1, c2 = first_copies(ts, det, "AUC"), first_copies(ts, det, "TPR@5%FPR")
            cells.append(f"{c1 or '>4096'} / {c2 or '>4096'}")
        out.append(f"| {trig} | {F} | {ms:.1f} | " + " | ".join(cells) + " |")
    out += ["", "Each cell: copies for AUC >= 0.95 / copies for TPR >= 0.95 at 5% FPR.", ""]

    out += ["## 4. Adaptive attacker: AUC change from 'full' to 'real' (same F*), training-set setting", "",
            "| F* | Copies | " + " | ".join(lbl for _, lbl in DETECTORS[:5]) + " |", "|---|---|" + "---|" * 5]
    by = {(trig, F): r2["training_set"] for trig, F, (_, r2) in rows}
    for F in LEVELS:
        if ("full", F) in by and ("real", F) in by:
            for S in ("256", "1024", "4096"):
                cells = [f"{by[('real', F)][S][d]['AUC'] - by[('full', F)][S][d]['AUC']:+.3f}" for d, _ in DETECTORS[:5]]
                out.append(f"| {F} | {S} | " + " | ".join(cells) + " |")
    out += ["", "## 5. Pre-registered stress-test rule", ""]
    for trig in ("full", "real"):
        if (trig, "0.99") in by:
            hit = first_copies(by[(trig, "0.99")], OURS, "AUC")
            ok = hit is not None and hit <= 1024
            out.append(f"- {trig}: F* = 0.99 {'is' if ok else 'is not'} detected by our detector at AUC >= 0.95 within "
                       f"1,024 copies ({'first at ' + str(hit) if hit else 'not within 4,096'}) -> "
                       f"{'add the 0.999 run' if ok else 'no 0.999 run'}.")
    out.append("")
    print("\n".join(out))


if __name__ == "__main__":
    main()
