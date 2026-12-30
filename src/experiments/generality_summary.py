"""Generality and clean-label results next to the main runs (strongly entangling circuit, readout without
BatchNorm, QNN2/QNN3, poisoning 1% / 5%, clean-label poisoning). Mean ± 95% t-interval over the seeds present; '–' where a file is missing.

    python -m experiments.generality_summary --root runs > runs/generality_summary.md
"""
from __future__ import annotations

import argparse
import os

import numpy as np

from experiments.rq3_seeds_report import OURS, P2, QAE_T, REAL, ci, jload

C0 = "C0 label flip only"
OURS_RQ2 = "Shadow, input state, XYZ 1+2-qubit + IF  [ours]"
CONFIGS = [  # (label, folder pattern with {s})
    ("main: QNN1-10, BatchNorm, 10% dirty-label", "rq1/qnn1_d10_p10_s{s}"),
    ("A1: strongly entangling (Schuld 2020), depth 10", "rq1/sel_d10_p10_s{s}"),
    ("QNN2-20 (RZ-RY-RZ + CNOT ring)", "rq1/qnn2_d20_p10_s{s}"),
    ("QNN3-30 (RZX/RXX, Y readout)", "rq1/qnn3_d30_p10_s{s}"),
    ("A3: no BatchNorm", "rq1/qnn1_d10_p10_s{s}_nobn"),
    ("poisoning 5%", "rq1/qnn1_d10_p5_s{s}"),
    ("poisoning 1%", "rq1/qnn1_d10_p1_s{s}"),
    ("A11: clean-label, published trigger", "rq1/qnn1_d10_p10_s{s}_cl"),
    ("full trigger F* = 0.9, dirty-label (RQ3)", "rq3/qnn1_d10_p10_s{s}_full_F0.9"),
    ("full trigger F* = 0.9, clean-label (A11)", "rq3/qnn1_d10_p10_s{s}_full_F0.9_cl"),
    ("full trigger F* = 0.9, strongly entangling (A1)", "rq3/sel_d10_p10_s{s}_full_F0.9"),
    ("real trigger F* = 0.9, dirty-label (RQ3)", "rq3/qnn1_d10_p10_s{s}_real_F0.9"),
    ("real trigger F* = 0.9, clean-label (A11)", "rq3/qnn1_d10_p10_s{s}_real_F0.9_cl"),
    ("real trigger F* = 0.9, strongly entangling (A1)", "rq3/sel_d10_p10_s{s}_real_F0.9"),
]


def get(d, *keys):
    for k in keys:
        if d is None:
            return None
        d = d.get(k) if isinstance(d, dict) else None
    if isinstance(d, list):  # mean_ci rows: [mean, half-width]
        d = d[0]
    return d


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="runs")
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    a = ap.parse_args(argv)
    L = ["# Generality and clean-label checks next to the main runs", "",
         "Mean ± 95% t-interval over the seeds present. Step 0 (pre-registered): ASR ≥ 0.90 and CA drop ≤ 0.05. "
         "RQ1 = QSentry-ICA (oracle d, K), best F1 in the training-set setting. RQ2 = our input-shadow detector, "
         "AUC in the training-set setting (P1). P2 = trigger only; C0 = class mismatch only (≈ 0.5 expected for "
         "clean-label, where poisoned samples are genuine target-class images). Dose-response: victims Detected "
         "at pi = 1, and clean controls passed.", "",
         "| Configuration | seeds | clean CA | ASR | CA drop | Step 0 | unseen models fooled | RQ1 QSentry F1, 1,024 shots | "
         "RQ2 ours P1, 256 copies | ours P2, 1,024 / 4,096 | realness P2, 4,096 | ours C0, 4,096 | QAE++ trusted P2, 4,096 | "
         "dose-response: victims / controls |", "|" + "---|" * 14]
    for label, pat in CONFIGS:
        rows = {}
        for s in a.seeds:
            d = os.path.join(a.root, pat.format(s=s))
            res = jload(os.path.join(d, "results.json"))
            if res is None:
                continue
            rows[s] = {"res": res, "rq2": jload(os.path.join(d, "rq2", "results.json")),
                       "ctl": jload(os.path.join(d, "rq2", "controls.json")),
                       "bl": jload(os.path.join(d, "rq2", "controls_baselines.json")),
                       "dr": jload(os.path.join(d, "rq2", "dose_response.json")),
                       "ind": [jload(os.path.join(d, f"control_s{k}.json")) for k in (1, 2, 3)]}
        if not rows:
            L.append(f"| {label} | – |" + " – |" * 12)
            continue
        at = {s: r["res"]["attack"] for s, r in rows.items()}
        drop = [at[s]["clean_model_CA"] - at[s]["victim_CA"] for s in rows]
        valid = sum(1 for s in rows if at[s]["victim_ASR"] >= 0.90 and at[s]["clean_model_CA"] - at[s]["victim_CA"] <= 0.05)
        ind = [np.mean([c["independent_clean_fooled_by_trigger"] for c in r["ind"]]) if all(r["ind"]) else None
               for r in rows.values()]
        q = [get(r["res"], "defense", "training_set", "1024", "QSentry-ICA (best d,K)", "F1") for r in rows.values()]
        o = [get(r["rq2"], "training_set", "256", OURS_RQ2, "AUC") for r in rows.values()]
        p2 = lambda det, b: [get(r["ctl"], "results", b, det, P2, "AUC") for r in rows.values()]  # noqa: E731
        c0 = [get(r["ctl"], "results", "4096", OURS, C0, "AUC") for r in rows.values()]
        qa = [get(r["bl"], "results", "4096", QAE_T, P2, "AUC") for r in rows.values()]
        drs = [r["dr"] for r in rows.values() if r["dr"]]
        dr_txt = "–"
        if drs:
            vic = sum(d["main_pi1"]["victim"]["detected"] for d in drs)
            ctl = [c["detected"] for d in drs for n, c in d["main_pi1"].items() if n != "victim"]
            dr_txt = f"{vic}/{len(drs)} detected / {len(ctl) - sum(ctl)}/{len(ctl)} passed"
        L.append(f"| {label} | {','.join(map(str, sorted(rows)))} | {ci([at[s]['clean_model_CA'] for s in rows])} | "
                 f"{ci([at[s]['victim_ASR'] for s in rows])} | {ci(drop)} | {valid}/{len(rows)} | {ci(ind)} | {ci(q)} | "
                 f"{ci(o)} | {ci(p2(OURS, '1024'))} / {ci(p2(OURS, '4096'))} | {ci(p2(REAL, '4096'))} | {ci(c0)} | {ci(qa)} | {dr_txt} |")
    print("\n".join(L))


if __name__ == "__main__":
    main()
