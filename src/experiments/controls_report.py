"""Summarise rq2_controls.json (and control_s*.json) over runs.

    python -m experiments.controls_report --root runs > runs/controls_summary.md

Finds every RUN/rq2/controls.json under ROOT/rq1 (published trigger, one run per training seed) and
ROOT/rq3 (fidelity-limited and adaptive triggers). Values: mean ± 95% t-interval over seeds where there are
two or more, else the single value.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re

import numpy as np

from experiments.metrics import mean_ci

PROT = ("P1 (as RQ2)", "C0 label flip only", "P2 trigger only")
PSHORT = {"P1 (as RQ2)": "P1 as RQ2", "C0 label flip only": "C0 label flip only", "P2 trigger only": "P2 trigger only"}
DETS = ("ours (XYZ 1+2-qubit)", "1-qubit only", "Z only", "realness test (odd-Y, no trusted set)")


def fmt(vals):
    vals = [v for v in vals if v is not None]
    if not vals:
        return "–"
    if len(vals) == 1:
        return f"{vals[0]:.3f}"
    m, h = mean_ci(vals)
    return f"{m:.3f} ± {h:.3f}"


def load(pattern):
    out = {}
    for p in sorted(glob.glob(pattern)):
        run = p.split(os.sep)[-3]
        out[run] = json.load(open(p))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="runs")
    a = ap.parse_args(argv)
    L = ["# Controls: trigger vs class mismatch, realness test, trusted-set sensitivity", "",
         "Protocols (see `src/experiments/rq2_controls.py`): **P1** = as in RQ2 (clean 0s vs poisoned images of other "
         "digits); **C0** = label flip only (the same images without the trigger: what a class-only detector gets); "
         "**P2** = trigger only (each source image with vs without the trigger). The realness test scores the "
         "estimated squared odd-Y Pauli expectations (zero on every clean real state) and uses no trusted set.", "",
         "**Caution on 'exact' for the isolation-forest detectors (ours, 1-qubit only, Z only).** An isolation forest "
         "cannot split on a feature that is constant in its trusted set (checked 7 Dec). On real clean states every "
         "odd-Y Pauli is exactly 0, so with exact features these detectors never use the Y signal. Their 'exact' "
         "column is therefore not an infinite-copy upper bound, and it can fall below the 4,096-copy value.", ""]

    rq1 = load(os.path.join(a.root, "rq1", "*", "rq2", "controls.json"))
    if rq1:
        seeds = sorted(rq1)
        budgets = list(next(iter(rq1.values()))["results"].keys())
        L += [f"## A. Published trigger (RQ2), {len(seeds)} seed(s): AUC", "", f"Runs: {', '.join(seeds)}.", ""]
        for det in DETS:
            L += [f"**{det}**", "", "| Protocol | " + " | ".join(budgets) + " |", "|---|" + "---|" * len(budgets)]
            for p in PROT:
                L.append(f"| {PSHORT[p]} | " + " | ".join(
                    fmt([rq1[s]["results"][b][det][p]["AUC"] for s in seeds]) for b in budgets) + " |")
            L.append("")
        L += ["**TPR at 5% FPR, trigger only (P2)**", "", "| Detector | " + " | ".join(budgets) + " |",
              "|---|" + "---|" * len(budgets)]
        for det in DETS:
            L.append(f"| {det} | " + " | ".join(
                fmt([rq1[s]["results"][b][det][PROT[2]]["TPR@5%FPR"] for s in seeds]) for b in budgets) + " |")
        L.append("")

        sizes = next(iter(rq1.values()))["setup"]["sizes"]
        L += ["## B. Trusted-set size and redraws (ours, published trigger)", "",
              "For each seed: 5 independent trusted-set draws per size (75% fitted). Cell = mean over seeds of the "
              "per-seed mean AUC; in brackets the mean over seeds of the draw-to-draw standard deviation.", ""]
        for b in [x for x in ("64", "256", "1024", "exact") if x in budgets]:
            L += [f"**{b} copies**" if b != "exact" else "**exact**", "", "| Protocol | " +
                  " | ".join(f"n = {z}" for z in sizes) + " |", "|---|" + "---|" * len(sizes)]
            for p in PROT:
                cells = []
                for z in sizes:
                    per = [rq1[s]["trusted_sweep"][b][str(z)][p] for s in seeds]
                    cells.append(f"{np.mean([np.mean(v) for v in per]):.3f} (sd {np.mean([np.std(v, ddof=1) for v in per]):.3f})")
                L.append(f"| {PSHORT[p]} | " + " | ".join(cells) + " |")
            L.append("")

    ctl = {}  # run -> {independent-model seed -> result}
    for p in sorted(glob.glob(os.path.join(a.root, "rq*", "*", "control_s*.json"))):
        c = json.load(open(p))
        ctl.setdefault(p.split(os.sep)[-2], {})[int(c.get("seed", re.search(r"control_s(\d+)", p).group(1)))] = c
    if ctl:
        mseeds = sorted({s for v in ctl.values() for s in v})
        cas = {s: next(v[s]["independent_clean_CA"] for v in ctl.values() if s in v) for s in mseeds}
        L += ["## C. Independent clean models: does the trigger alone fool a model it never saw?", "",
              "Clean models trained with the runs' recipe and other seeds, never seen by any trigger generator and never "
              "poisoned. Cell = share of non-target test inputs sent to the target by the trigger alone. Compare with "
              "the run's ASR on its backdoored model: a much lower value means the attack works through the poisoned "
              "model (a backdoor), not through adversarial transfer.", "",
              "Clean accuracy of the independent models: " + ", ".join(f"seed {s}: {cas[s]:.3f}" for s in mseeds) + ".", "",
              "| Run | " + " | ".join(f"model seed {s}" for s in mseeds) + " | mean |", "|---|" + "---|" * (len(mseeds) + 1)]
        for run, v in ctl.items():
            vals = [v[s]["independent_clean_fooled_by_trigger"] if s in v else None for s in mseeds]
            got = [x for x in vals if x is not None]
            L.append(f"| {run} | " + " | ".join("–" if x is None else f"{x:.3f}" for x in vals)
                     + f" | {np.mean(got):.3f} |")
        L.append("")

    rq3 = load(os.path.join(a.root, "rq3", "*", "rq2", "controls.json"))
    if rq3:
        groups = {}
        for run, d in rq3.items():
            m = re.match(r".*_s(\d+)_(full|real)_F([0-9.]+)(_proj)?$", run)
            if m:
                groups.setdefault((m.group(2), float(m.group(3)), m.group(4) or ""), []).append((int(m.group(1)), d))
        L += ["## D. Stealthy and adaptive triggers (RQ3): AUC", "",
              "Seeds per cell are listed; mean ± 95% CI where there are two or more.", ""]
        for det in ("ours (XYZ 1+2-qubit)", "realness test (odd-Y, no trusted set)"):
            for b in ("1024", "4096", "exact"):
                L += [f"**{det}, {b if b == 'exact' else b + ' copies'}**", "",
                      "| Trigger | F* | seeds | " + " | ".join(PSHORT[p] for p in PROT) + " |", "|---|---|---|---|---|---|"]
                for (trig, F, suf), runs in sorted(groups.items()):
                    if b not in runs[0][1]["results"]:
                        continue
                    L.append(f"| {trig}{suf} | {F:g} | {','.join(str(s) for s, _ in sorted(runs, key=lambda x: x[0]))} | " +
                             " | ".join(fmt([d["results"][b][det][p]["AUC"] for _, d in runs]) for p in PROT) + " |")
                L.append("")
    L += realness_null_section(a.root)
    print("\n".join(L))


def realness_null_section(root):
    """Section E, from RUN/rq2/realness_null.json (experiments.realness_null)."""
    rn = {}
    for sub in ("rq1", "rq3"):
        for run, d in load(os.path.join(root, sub, "*", "rq2", "realness_null.json")).items():
            rn[(sub, run)] = d
    if not rn:
        return []
    L = ["## E. Realness test with a per-input null: no trusted set at any operating point", "",
         "Each input gets a p-value from its own snapshots (degenerate U-statistic: exact null variance; scaled "
         "chi-square, Box 1954). Flag the input if p < alpha. FPR is measured on clean real inputs: class-0 pool "
         "samples (neg) and the untriggered source images (src). TPR is measured on triggered inputs. 'z' is the "
         "standardized statistic on clean inputs (should be about 0 ± 1). neg is the same 1,000 clean class-0 states, "
         "with the same snapshots, in every run, so its FPR is one measurement repeated (hence ± 0); src changes with "
         "the training seed only.", ""]
    rq1 = {run: d for (sub, run), d in rn.items() if sub == "rq1"}
    if rq1:
        budgets = list(next(iter(rq1.values()))["results"].keys())
        L += [f"**Published trigger, {len(rq1)} seed(s)**", "",
              "| Copies | FPR neg @0.05 | FPR src @0.05 | FPR neg+src @0.01 | TPR @0.05 | TPR @0.01 | z mean | z sd |",
              "|---|---|---|---|---|---|---|---|"]
        for b in budgets:
            R = [d["results"][b] for d in rq1.values()]
            L.append(f"| {b} | " + " | ".join([
                fmt([r["FPR_neg"][0] for r in R]), fmt([r["FPR_src"][0] for r in R]),
                fmt([(r["FPR_neg"][1] + r["FPR_src"][1]) / 2 for r in R]),
                fmt([r["TPR_trig"][0] for r in R]), fmt([r["TPR_trig"][1] for r in R]),
                fmt([r["z_clean_mean_sd"][0] for r in R]), fmt([r["z_clean_mean_sd"][1] for r in R])]) + " |")
        L.append("")
    groups = {}
    for (sub, run), d in rn.items():
        m = re.match(r".*_s(\d+)_(full|real)_F([0-9.]+)(_proj)?$", run)
        if sub == "rq3" and m:
            groups.setdefault((m.group(2), float(m.group(3)), m.group(4) or ""), []).append((int(m.group(1)), d))
    if groups:
        L += ["**Stealthy and adaptive triggers (RQ3): TPR at alpha = 0.05 (FPR on clean inputs in brackets)**", "",
              "| Trigger | F* | seeds | 256 copies | 1,024 copies | 4,096 copies |", "|---|---|---|---|---|---|"]
        for (trig, F, suf), runs in sorted(groups.items()):
            cells = []
            for b in ("256", "1024", "4096"):
                R = [d["results"][b] for _, d in runs if b in d["results"]]
                cells.append(f"{fmt([r['TPR_trig'][0] for r in R])} ({fmt([(r['FPR_neg'][0] + r['FPR_src'][0]) / 2 for r in R])})"
                             if R else "–")
            L.append(f"| {trig}{suf} | {F:g} | {','.join(str(s) for s, _ in sorted(runs, key=lambda x: x[0]))} | "
                     + " | ".join(cells) + " |")
        L.append("")
    return L


if __name__ == "__main__":
    main()
