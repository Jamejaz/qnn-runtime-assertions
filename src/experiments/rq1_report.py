"""Turn RQ1 results.json files into a summary and apply the pre-registered
decision rules (Option_B_Research_Plan.md, Section 5) mechanically.

    python -m experiments.rq1_report runs/rq1/qnn1_d10_p10_s0/results.json [more ...]
"""
from __future__ import annotations

import glob
import json
import os
import sys

QSENTRY_F1_1PCT = 0.758  # QSentry's mean F1 over its four attacks at 1% poisoning (its Table I)
QSENTRY_F1_10PCT = 0.932  # ... and at 10% poisoning


def decide(r: dict) -> list[str]:
    at = r["attack"]
    lines = []
    drop = at["clean_model_CA"] - at["victim_CA"]
    valid = at["victim_ASR"] >= 0.90 and drop <= 0.05
    lines.append(f"Step 0 (attack valid: ASR >= 0.90 and CA drop <= 0.05): ASR={at['victim_ASR']:.4f}, "
                 f"CA drop={drop:+.4f} -> {'VALID' if valid else 'NOT VALID: fix the reproduction first'}")
    if not valid:
        return lines
    ts = r["defense"]["training_set"]
    best = {S: max(v["F1"] for k, v in ts[S].items() if k.startswith("QSentry")) for S in ts}
    f = best["1024"]
    works_somewhere = any(v >= QSENTRY_F1_1PCT for v in best.values())
    if f >= QSENTRY_F1_10PCT:
        d = "D2 (gap closed for this trigger): QSentry matches its mean F1 at 10% poisoning"
    elif f >= QSENTRY_F1_1PCT or works_somewhere:
        d = ("D3 (mixed): QSentry reaches its 1%-poisoning mean F1 only at some shot budgets -> "
             "RQ2 follows D1 where it fails; the paper reports the boundary")
    else:
        d = "D1 (gap open): QSentry below its own mean F1 at 1% poisoning at every budget"
    lines.append("Step 1 (best QSentry F1, training-set setting): "
                 + ", ".join(f"{S} shots: {v:.3f}" for S, v in best.items()) + f" -> {d}")
    return lines


def _controls(r: dict) -> list[str]:
    run = r.get("_dir")
    out = []
    for p in sorted(glob.glob(os.path.join(run, "control_s*.json"))) if run else []:
        c = json.load(open(p))
        out += [f"Control (independent clean model, seed {c['seed']}, never seen by the trigger generator, no poisoning): "
                f"clean accuracy {c['independent_clean_CA']:.4f}; fooled by the trigger alone "
                f"{c['independent_clean_fooled_by_trigger']:.4f}.", ""]
    return out


def fmt(r: dict) -> str:
    a = r["args"]
    at = r["attack"]
    out = [f"## {a['arch'].upper()}-{a['depth']}, poisoning {a['rate']:.0%}, seed {a['seed']}", "",
           "| Clean-model accuracy | Backdoored CA | ASR | Clean model fooled by trigger alone | Trigger fidelity, mean (5%–95%) |",
           "|---|---|---|---|---|",
           f"| {at['clean_model_CA']:.4f} | {at['victim_CA']:.4f} | {at['victim_ASR']:.4f} | "
           f"{at['clean_model_fooling_rate']:.4f} | {at['trigger_fidelity_mean']:.3f} "
           f"({at['trigger_fidelity_quantiles']['0.05']:.3f}–{at['trigger_fidelity_quantiles']['0.95']:.3f}) |", "",
           "Paper (QNN1-10): clean 0.8724, CA 0.8381, ASR 0.9886.", ""] + _controls(r) + [
           "**(a) Training-set setting** (QSentry's): find the poisoned samples among those labelled 0.", "",
           "| Detector | Shots | F1 | AUC | TPR @ 5% FPR |", "|---|---|---|---|---|"]
    for S, dets in r["defense"]["training_set"].items():
        for d, m in dets.items():
            cfg = f" {m['config']}" if "config" in m else ""
            out.append(f"| {d}{cfg} | {'exact' if S == 'None' else S} | {m['F1']:.3f} | {m['AUC']:.3f} | {m['TPR@5%FPR']:.3f} |")
    out += ["", "**(b) Inference setting**: clean class-0 test inputs + triggered inputs (mean ± 95% CI over 5 draws).", "",
            "| Contamination | Shots | Detector | F1 | AUC | TPR @ 5% FPR |", "|---|---|---|---|---|---|"]
    for key, dets in r["defense"]["inference"].items():
        rate, shots = key.split("|")
        for d, m in dets.items():
            cell = lambda x: f"{x[0]:.3f} ± {x[1]:.3f}"  # noqa: E731
            m = {k: v for k, v in m.items() if k != "config"}
            out.append(f"| {rate[2:]} | {shots[6:]} | {d} | {cell(m['F1'])} | {cell(m['AUC'])} | {cell(m['TPR@5%FPR'])} |")
    out += ["", "**Decision rules:**", ""] + [f"- {x}" for x in decide(r)] + [""]
    return "\n".join(out)


if __name__ == "__main__":
    parts = ["# RQ1 results: QS-UAP quantum-state backdoor vs. output-based defenses", ""]
    for p in sys.argv[1:]:
        r = json.load(open(p))
        r["_dir"] = os.path.dirname(p)
        parts.append(fmt(r))
    print("\n".join(parts))
