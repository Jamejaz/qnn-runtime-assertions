"""Generality runs on the held-out P2 pairs. Saved models only.

heldout_p2.py was run on the 65 generality runs (13 MNIST settings x 5 seeds), with the sources, seeds and
budgets of the main analysis. This script tabulates P2 AUC at 4,096 copies (mean and 95% t-interval over seeds,
formatted as final_report.ci) for the six compared per-input tests, for every generality setting and for the
main-run rows that generality_summary.md repeats for comparison, beside the training-pair means of
generality_summary.md (Shadow + IF, realness, QAE++ fid., readout + IF; the sign tests were not run there).

    python -m experiments.generality_heldout --runs runs --out DIR
Writes DIR/generality_heldout.json and DIR/generality_heldout.md.
"""
from __future__ import annotations

import argparse
import glob
import json
import os

import numpy as np
import pandas as pd

from experiments import final_report as fr

DETS = ["ours", "realness", "sign", "signx", "QAE++ fid. (trusted)", "readout+IF"]
TRAINPAIR = {"ours": 1, "realness": 2, "QAE++ fid. (trusted)": 3, "readout+IF": 4}     # columns of section 3


def md_rows(text: str, header: str):
    lines = text.split(header, 1)[1].split("\n")
    out = []
    for l in lines[1:]:
        if l.startswith("## "):
            break
        if l.startswith("| ") and not l.startswith("| setting"):
            out.append([c.strip() for c in l.strip().strip("|").split("|")])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", required=True)
    ap.add_argument("--partial", action="store_true", help="layout test only: use the seeds done so far")
    a = ap.parse_args(argv)
    R = pd.read_csv(os.path.join(a.runs, "final_tables", "runs.csv"))
    gen = open(os.path.join(a.runs, "generality_summary.md")).read()
    step0 = md_rows(gen, "## 1. Attack (Step 0)")
    p2tp = {r[0]: r for r in md_rows(gen, "## 3. Trigger-only detection (P2), AUC at 4,096 copies")}
    H = {}
    for f in glob.glob(os.path.join(a.runs, "*", "*", "rq2", "heldout.json")):
        d = json.load(open(f))
        H[d["run"]] = d
    out, lines = {}, []
    for r in step0:
        label = r[0]
        st = label.replace(" · ", " | ")
        runs = sorted(R[R.setting == st].run)
        assert len(runs) == 5, (label, len(runs))
        missing = [x for x in runs if x not in H]
        assert a.partial or not missing, (label, missing)
        runs = [x for x in runs if x in H]
        if not runs:
            continue
        cell = {}
        for det in DETS:
            v = [H[x]["P2"]["4096"][det]["AUC"] for x in runs]
            cell[det] = {"per_seed": v, "mean": float(np.mean(v)), "ci": fr.ci(v), "min": float(min(v)), "max": float(max(v))}
        tp = {det: p2tp[label][i] for det, i in TRAINPAIR.items()}
        diff = {det: cell[det]["mean"] - float(tp[det].split(" ± ")[0]) for det in TRAINPAIR}
        out[label] = {"runs": runs, "heldout_4096": cell, "trainpair_4096": tp, "heldout_minus_trainpair": diff,
                      "victim_ASR_heldout": float(np.mean([H[x]["victim"]["ASR_trig"] for x in runs])),
                      "qae_k": sorted({int(H[x].get("qae_k", 7)) for x in runs})}
        lines.append(f"| {label} | " + " | ".join(cell[d]["ci"] for d in DETS) + " | "
                     + " | ".join(f"{diff[d]:+.3f}" for d in TRAINPAIR) + " |")
    name = "generality_heldout_partial" if a.partial else "generality_heldout"
    json.dump(out, open(os.path.join(a.out, name + ".json"), "w"), indent=1)
    hdr = ("| setting | " + " | ".join(DETS) + " | " + " | ".join(f"Δ {d}" for d in TRAINPAIR) + " |\n"
           + "|---" * (1 + len(DETS) + len(TRAINPAIR)) + "|")
    md = ["# Generality runs on the held-out P2 pairs (P2 AUC at 4,096 copies, mean ± 95% t-interval over 5 seeds)", "",
          "Δ: held-out mean minus the training-pair mean of generality_summary.md (same seeds and models).", "", hdr] + lines
    open(os.path.join(a.out, name + ".md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
