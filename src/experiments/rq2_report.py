"""Summarise RQ2 and apply the pre-registered RQ3 rule (Option_B_Research_Plan.md, 5c).

    python -m experiments.rq2_report runs/rq1/qnn1_d10_p10_s0/rq2/results.json
"""
from __future__ import annotations

import json
import sys

OURS = "Shadow, input state, XYZ 1+2-qubit + IF  [ours]"


def decide(r):
    ts = r["training_set"]
    # Budgets above 1,024 copies do not count toward E1 (the rule is "within 1,024 copies").
    hits = [int(S) for S in ts if S != "exact" and int(S) <= 1024 and ts[S][OURS]["AUC"] >= 0.95]
    if hits:
        return f"E1: our detector reaches AUC >= 0.95 with {min(hits)} copies (<= 1024) -> RQ3 = stealthy, fidelity-limited attacker"
    return "E2: our detector does not reach AUC 0.95 within 1024 copies -> RQ3 = why it fails"


def main(path):
    r = json.load(open(path))
    ts = r["training_set"]
    budgets = list(ts.keys())
    dets = list(ts[budgets[0]].keys())
    su = r["setup"]
    out = ["# RQ2 results: shadow fingerprints of the input state vs. existing defenses", "",
           f"Training-set pool: {su['pool']} samples labelled 0, {su['poisoned']} poisoned. "
           f"Trusted clean set: {su['n_ref']} class-0 states ({su['n_fit']} to fit, rest to calibrate). "
           f"QAE latent size k = {su['qae_k']} (check: {json.dumps(su['qae_check'])}).", "",
           "## (a) Training-set setting: AUC by copies per input", "",
           "| Detector | " + " | ".join(budgets) + " |", "|---|" + "---|" * len(budgets)]
    for d in dets:
        out.append(f"| {d} | " + " | ".join(f"{ts[S][d]['AUC']:.3f}" for S in budgets) + " |")
    out += ["", "## (a) Training-set setting: TPR at 5% FPR / F1 at the calibrated threshold", "",
            "| Detector | " + " | ".join(budgets) + " |", "|---|" + "---|" * len(budgets)]
    for d in dets:
        out.append(f"| {d} | " + " | ".join(f"{ts[S][d]['TPR@5%FPR']:.2f} / {ts[S][d]['F1 (calibrated threshold)']:.2f}" for S in budgets) + " |")
    inf = r["inference"]
    out += ["", "## (b) Inference setting, 5% contamination: AUC (mean ± 95% CI over draws)", "",
            "| Detector | " + " | ".join(budgets) + " |", "|---|" + "---|" * len(budgets)]
    if f"r=0.05|copies={budgets[0]}" not in inf:  # 15 Dec 2026: skipped for a failed backdoor (see setup)
        out.append(f"| (skipped: {su.get('inference_skipped')}) |" + " |" * len(budgets))
    for d in inf.get(f"r=0.05|copies={budgets[0]}", {}):
        out.append(f"| {d} | " + " | ".join(
            "{:.3f} ± {:.3f}".format(*inf[f"r=0.05|copies={S}"][d]["AUC"]) for S in budgets) + " |")
    cu = r["classical_files_upper_bound"]
    out += ["", f"Transparency check: a detector given the classical amplitude files reaches AUC {cu['AUC']:.3f}.", "",
            "## Which observables move most (exact, input state; poisoned vs clean class 0)", "",
            "| Observable | Cohen's d | Clean mean | Poisoned mean |", "|---|---|---|---|"]
    for e in r["effect_sizes_top"]:
        out.append(f"| {e['observable']} | {e['cohens_d']:+.2f} | {e['clean_mean']:+.3f} | {e['poisoned_mean']:+.3f} |")
    out += ["", "## Pre-registered decision", "", "- " + decide(r), ""]
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1])
