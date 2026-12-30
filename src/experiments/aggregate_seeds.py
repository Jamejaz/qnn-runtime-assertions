"""Combine RQ1 and RQ2 results over training seeds: mean ± 95% t-interval.

    python -m experiments.aggregate_seeds runs/rq1/qnn1_d10_p10_s0 runs/rq1/qnn1_d10_p10_s1 ...
Writes the summary to stdout (markdown).
"""
from __future__ import annotations

import json
import os
import sys

from experiments.metrics import mean_ci


def cell(vals, fmt="{:.3f}"):
    m, h = mean_ci(vals)
    return (fmt.format(m) + (" ± " + fmt.format(h) if h == h else "")) if vals else "–"


def main(runs):
    r1 = [json.load(open(os.path.join(r, "results.json"))) for r in runs]
    r2 = [json.load(open(os.path.join(r, "rq2", "results.json"))) for r in runs if os.path.exists(os.path.join(r, "rq2", "results.json"))]
    out = [f"# Results over {len(r1)} training seeds (RQ2: {len(r2)} seeds)", "",
           "Seeds: " + ", ".join(str(r["args"]["seed"]) for r in r1) + ". Values: mean ± 95% t-interval.", "",
           "## RQ1: attack", "", "| Metric | Value |", "|---|---|"]
    for k, label in (("clean_model_CA", "Clean-model accuracy"), ("victim_CA", "Backdoored CA"), ("victim_ASR", "ASR"),
                     ("clean_model_fooling_rate", "Trigger alone on the model it was optimised against"),
                     ("trigger_fidelity_mean", "Trigger fidelity (mean)")):
        out.append(f"| {label} | {cell([r['attack'][k] for r in r1])} |")
    out += ["", "## RQ1: output-based defenses, training-set setting (F1)", "",
            "| Detector | 128 shots | 1,024 shots | 8,192 shots | exact |", "|---|---|---|---|---|"]
    for det in r1[0]["defense"]["training_set"]["None"]:
        row = [cell([r["defense"]["training_set"][S][det]["F1"] for r in r1]) for S in ("128", "1024", "8192", "None")]
        out.append(f"| {det} | " + " | ".join(row) + " |")
    best = lambda r, S: max(v["F1"] for k, v in r["defense"]["training_set"][S].items() if k.startswith("QSentry"))  # noqa: E731
    out += ["", "Best QSentry F1 per seed (1,024 / 8,192 shots / exact): "
            + "; ".join(f"seed {r['args']['seed']}: {best(r, '1024'):.2f} / {best(r, '8192'):.2f} / {best(r, 'None'):.2f}" for r in r1), ""]
    if r2:
        budgets = list(r2[0]["training_set"].keys())
        out += ["## RQ2: training-set setting, AUC by copies per input", "",
                "| Detector | " + " | ".join(budgets) + " |", "|---|" + "---|" * len(budgets)]
        for det in r2[0]["training_set"][budgets[0]]:
            row = [cell([r["training_set"][S][det]["AUC"] for r in r2 if det in r["training_set"][S]]) for S in budgets]
            out.append(f"| {det} | " + " | ".join(row) + " |")
        ours = "Shadow, input state, XYZ 1+2-qubit + IF  [ours]"
        first = []
        for r in r2:
            hits = [int(S) for S in budgets if S != "exact" and r["training_set"][S][ours]["AUC"] >= 0.95]
            first.append(min(hits) if hits else None)
        out += ["", "Copies at which our detector first reaches AUC ≥ 0.95, per seed: " + ", ".join(str(x) for x in first), ""]
    print("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1:])
