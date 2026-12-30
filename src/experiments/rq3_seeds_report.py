"""RQ3 across seeds: attack validity and trigger-only detection for every (trigger, F*), mean ± 95% t-interval.

    python -m experiments.rq3_seeds_report --root runs > runs/rq3/summary_seeds.md
    python -m experiments.rq3_seeds_report --root runs --family tim_qnn2_d10_p10 > runs/rq3/summary_seeds_tim.md

Reads runs/rq3/qnn1_d10_p10_s{seed}_{trigger}_F{F} (folders with any other suffix are ignored)
and, as the no-limit reference, runs/rq1/qnn1_d10_p10_s{seed} (the published QS-UAP trigger). Uses each run's
results.json (attack), rq2/controls.json (P1/C0/P2), control_s{1,2,3}.json (independent clean models) and
rq2/realness_null.json (per-input p-values). Step 0 (pre-registered): ASR >= 0.90 and CA drop <= 0.05.
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import re

import numpy as np
from scipy import stats

OURS, REAL = "ours (XYZ 1+2-qubit)", "realness test (odd-Y, no trusted set)"
P2 = "P2 trigger only"
QAE_T, QAE_D = "QAE++ fidelity only [trusted set]", "QAE++ fidelity only [as designed: clean training set]"
RIF, QS = "Readout + IF (output, clean reference)", "QSentry-ICA (best d,K)"


def pattern(family: str):
    return re.compile(rf"{re.escape(family)}_s(\d+)(?:_(full|real)_F([0-9.]+))?$")


def ci(v):
    v = np.asarray([x for x in v if x is not None], float)
    if len(v) == 0:
        return "–"
    if len(v) == 1:
        return f"{v[0]:.3f}"
    h = stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / math.sqrt(len(v))
    return f"{v.mean():.3f} ± {h:.3f}"


def jload(p):
    return json.load(open(p)) if os.path.exists(p) else None


def collect(root, family="qnn1_d10_p10"):
    runs = {}
    PAT = pattern(family)
    for d in sorted(glob.glob(os.path.join(root, "rq1", f"{family}_s*")) + sorted(glob.glob(os.path.join(root, "rq3", f"{family}_s*")))):
        m = PAT.match(os.path.basename(d))
        if not m or not os.path.isdir(d):
            continue
        seed, trig, F = int(m.group(1)), m.group(2) or "published", m.group(3) or "none"
        r = {"res": jload(os.path.join(d, "results.json")), "ctl": jload(os.path.join(d, "rq2", "controls.json")),
             "rn": jload(os.path.join(d, "rq2", "realness_null.json")),
             "ind": [jload(os.path.join(d, f"control_s{k}.json")) for k in (1, 2, 3)],
             "bl": jload(os.path.join(d, "rq2", "controls_baselines.json")),
             "hel": jload(os.path.join(d, "rq2", "helstrom.json")),
             "dr": jload(os.path.join(d, "rq2", "dose_response.json"))}
        if r["res"] is None:
            continue
        runs.setdefault((trig, F), {})[seed] = r
    return runs


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default="runs")
    ap.add_argument("--family", default="qnn1_d10_p10", help="run-name stem, e.g. qnn1_d10_p10 (MNIST) or tim_qnn2_d10_p10 (Ising)")
    a = ap.parse_args(argv)
    runs = collect(a.root, a.family)
    order = [("published", "none")] + [(t, F) for t in ("full", "real") for F in ("0.5", "0.75", "0.9", "0.99", "0.999")]
    order = [k for k in order if k in runs]
    L = [f"# RQ3 across seeds ({a.family}): stealth vs attack success vs trigger-only detection", "",
         "Mean ± 95% t-interval over the seeds listed. 'published' = the unconstrained QS-UAP trigger (RQ1 runs). "
         "", "",
         "## 1. Attack (pre-registered Step 0: ASR ≥ 0.90 and clean-accuracy drop ≤ 0.05)", "",
         "F\\* limits the MEAN fidelity |<x|G(x)>|² over non-target inputs (src/attacks/qsuap.py: hinge penalty, then a common "
         "shrink of the generator parameters until the full-set mean ≥ F\\*); single inputs scatter around it (5% quantile column).", "",
         "| Trigger | F\\* | seeds | fidelity (mean) | fidelity 5% quantile | ASR | CA drop | Step 0 valid | own clean model fooled | 3 independent clean models fooled |",
         "|---|---|---|---|---|---|---|---|---|---|"]
    for k in order:
        S = runs[k]
        att = {s: r["res"]["attack"] for s, r in S.items()}
        drop = [att[s]["clean_model_CA"] - att[s]["victim_CA"] for s in S]
        valid = sum(1 for s in S if att[s]["victim_ASR"] >= 0.90 and att[s]["clean_model_CA"] - att[s]["victim_CA"] <= 0.05)
        ind = [np.mean([c["independent_clean_fooled_by_trigger"] for c in r["ind"]]) if all(r["ind"]) else None for r in S.values()]
        L.append(f"| {k[0]} | {k[1] if k[1] != 'none' else 'no limit'} | {','.join(map(str, sorted(S)))} | "
                 f"{ci([att[s]['trigger_fidelity_mean'] for s in S])} | {ci([att[s]['trigger_fidelity_quantiles']['0.05'] for s in S])} | "
                 f"{ci([att[s]['victim_ASR'] for s in S])} | {ci(drop)} | "
                 f"{valid}/{len(S)} | {ci([att[s]['clean_model_fooling_rate'] for s in S])} | {ci(ind)} |")
    L += ["", "## 2. Detecting the trigger itself (P2: the same source image with vs without the trigger), AUC", "",
          "Ours = isolation forest on 1+2-qubit X/Y/Z shadow features, trusted set of all classes. Realness = the odd-Y "
          "test, no trusted set. C0 (class mismatch only) for comparison. The isolation-forest 'exact' column is not "
          "an upper bound (see controls_summary.md), so finite budgets are shown.", "",
          "| Trigger | F\\* | seeds | ours 1,024 | ours 4,096 | realness 1,024 | realness 4,096 | realness TPR at α=0.05, 4,096 |",
          "|---|---|---|---|---|---|---|---|"]
    c0, fneg, fsrc = {}, set(), {}
    for k in order:
        S = {s: r for s, r in runs[k].items() if r["ctl"] is not None}
        if not S:
            continue
        g = lambda det, b, p=P2: [r["ctl"]["results"][b][det][p]["AUC"] for r in S.values()]
        tpr = [r["rn"]["results"]["4096"]["TPR_trig"][0] for r in S.values() if r["rn"]]
        for sd, r in S.items():
            c0.setdefault(sd, set()).add(round(r["ctl"]["results"]["4096"][OURS]["C0 label flip only"]["AUC"], 6))
            if r["rn"]:
                fneg.add(round(r["rn"]["results"]["4096"]["FPR_neg"][0], 6))
                fsrc.setdefault(sd, set()).add(round(r["rn"]["results"]["4096"]["FPR_src"][0], 6))
        L.append(f"| {k[0]} | {k[1] if k[1] != 'none' else 'no limit'} | {','.join(map(str, sorted(S)))} | {ci(g(OURS, '1024'))} | "
                 f"{ci(g(OURS, '4096'))} | {ci(g(REAL, '1024'))} | {ci(g(REAL, '4096'))} | {ci(tpr)} |")
    one = lambda d: all(len(v) == 1 for v in d.values())
    L += ["", "These do not involve the trigger, so they are the same in every row (checked: "
          f"{'one value per seed' if one(c0) and one(fsrc) and len(fneg) == 1 else 'NOT constant, inspect'}):",
          f"- C0 (class mismatch only), ours at 4,096 copies: {ci([min(v) for v in c0.values()])} over seeds {','.join(map(str, sorted(c0)))}.",
          f"- Realness false-positive rate at α=0.05, 4,096 copies: clean negatives {', '.join(f'{x:.3f}' for x in sorted(fneg))} "
          "(one fixed draw of states and shadows, shared by all seeds, so not a 5-seed estimate); untriggered source images "
          f"{ci([min(v) for v in fsrc.values()])}."]
    L += ["", "## 3. Copies needed for trigger-only detection (P2 AUC ≥ 0.95), per seed", "",
          "Smallest budget in {16, 64, 256, 1,024, 4,096} at which P2 AUC ≥ 0.95 (the pre-registered E1 level); '>4096' if none. "
          "Helstrom m\\* (from results.json, mean over seeds) = ln(0.19)/ln(F_median): the copies at which the optimal "
          "measurement for two KNOWN pure states with per-copy fidelity F reaches 5% error at equal priors, "
          "P_err = ½(1 − √(1 − F^m)) (Helstrom 1976). No detector can do better on that pair, so m\\* is a floor; it is an "
          "error rate, not an AUC, and is shown for scale only.", "",
          "| Trigger | F\\* | Helstrom m\\* | ours, per seed | realness, per seed |", "|---|---|---|---|---|"]
    for k in order:
        S = {s: r for s, r in runs[k].items() if r["ctl"] is not None}
        if not S:
            continue
        def first(r, det):
            for b in ("16", "64", "256", "1024", "4096"):
                if r["ctl"]["results"][b][det][P2]["AUC"] >= 0.95:
                    return b
            return ">4096"
        hm = [r["res"]["attack"].get("helstrom_copies_at_median_fidelity") for r in S.values()]
        mstar = f"{np.mean(hm):.1f}" if all(h is not None for h in hm) else "–"
        L.append(f"| {k[0]} | {k[1] if k[1] != 'none' else 'no limit'} | {mstar} | "
                 f"{' / '.join(first(S[s], OURS) for s in sorted(S))} | {' / '.join(first(S[s], REAL) for s in sorted(S))} |")
    # ---------------------------------------------------------------- 2b. every detector on P2 (A16)
    def auc_of(r, budget, name, prot=P2):
        if not r["bl"]:
            return None
        v = r["bl"]["results"].get(budget, {}).get(name, {}).get(prot)
        if v is None:
            return None
        return v["AUC"][0] if isinstance(v["AUC"], list) else v["AUC"]

    if any(r["bl"] for k in order for r in runs[k].values()):
        L += ["", "## 2b. Every detector on the trigger-only protocol (P2), AUC at 4,096 copies (A16)", "",
              "QAE++ fidelity: S copies per input (full score: 2S). 'trusted' = fitted on the same all-class trusted set "
              "as ours; 'as designed' = fitted on the clean training set (optimistic for QAE++). Readout + IF and "
              "QSentry-ICA read the model's output; QSentry is scored on pools at the run's poisoning prevalence.", "",
              "| Trigger | F\\* | seeds | ours | realness | QAE++ fidelity, trusted (1,024 / 4,096) | QAE++ fidelity, as designed | "
              "QAE++ full, trusted | Readout + IF | QSentry-ICA |", "|---|---|---|---|---|---|---|---|---|---|"]
        for k in order:
            S = {s: r for s, r in runs[k].items() if r["ctl"] is not None and r["bl"]}
            if not S:
                continue
            g = lambda det, b: [r["ctl"]["results"][b][det][P2]["AUC"] for r in S.values()]  # noqa: E731
            h = lambda name, b="4096": [auc_of(r, b, name) for r in S.values()]  # noqa: E731
            L.append(f"| {k[0]} | {k[1] if k[1] != 'none' else 'no limit'} | {','.join(map(str, sorted(S)))} | "
                     f"{ci(g(OURS, '4096'))} | {ci(g(REAL, '4096'))} | {ci(h(QAE_T, '1024'))} / {ci(h(QAE_T))} | "
                     f"{ci(h(QAE_D))} | {ci(h('QAE++ full score [trusted set]'))} | {ci(h(RIF))} | {ci(h(QS))} |")

    # ---------------------------------------------------------------- 3b. per-input Helstrom floor (A18)
    if any(r["hel"] for k in order for r in runs[k].values()):
        L += ["", "## 3b. Helstrom floor per input on the P2 pairs (A18)", "",
              "m\\*_i = ln(0.19)/ln F_i for each pair (5% error for a measurement that knows both states). Mean over "
              "seeds of each run's median and 5-95% range; last column: smallest power-of-two budget at which the "
              "Helstrom error averaged over the pairs is <= 5%.", "",
              "| Trigger | F\\* | seeds | pair fidelity, median | m\\* median | m\\* 5% | m\\* 95% | mean error <= 5% from |",
              "|---|---|---|---|---|---|---|---|"]
        for k in order:
            S = {s: r["hel"]["P2"] for s, r in runs[k].items() if r["hel"]}
            if not S:
                continue
            q = lambda key, qq: [v[key][qq] for v in S.values()]  # noqa: E731
            firsts = [v["smallest_budget_mean_error_le_0.05"] for v in S.values()]
            L.append(f"| {k[0]} | {k[1] if k[1] != 'none' else 'no limit'} | {','.join(map(str, sorted(S)))} | "
                     f"{ci(q('fidelity_quantiles', '0.5'))} | {ci(q('m_star_quantiles', '0.5'))} | "
                     f"{ci(q('m_star_quantiles', '0.05'))} | {ci(q('m_star_quantiles', '0.95'))} | "
                     f"{' / '.join(str(f) for f in firsts)} |")

    # ---------------------------------------------------------------- 4. dose-response (model level)
    if any(r["dr"] for k in order for r in runs[k].values()):
        L += ["", "## 4. Model-level baseline: dose-response Monte Carlo test (Zhang et al. 2026)", "",
              "Is the backdoored model flagged (Detected), and are clean models passed? Paper settings (M = 30, "
              "N = 1,000, S = 1,024 shots, tau = 0.10, alpha = 0.05, tau_cold = -0.05); reference = independent clean "
              "model 1; clean controls = independent clean models 2 and 3, tested with the same trigger. pi = share of "
              "the suspect pool that carries the trigger (pi = 1 is the paper's main setting).", "",
              "| Trigger | F\\* | seeds | victims detected (pi = 1) | target found | gap\\* of victims | clean controls passed | "
              "victims detected at pi = 0.1 / 0.3 / 0.5 | controls flagged at pi = 0 |", "|---|---|---|---|---|---|---|---|---|"]
        for k in order:
            S = {s: r["dr"] for s, r in runs[k].items() if r["dr"]}
            if not S:
                continue
            vic = [v["main_pi1"]["victim"] for v in S.values()]
            ctl = [c for v in S.values() for n, c in v["main_pi1"].items() if n != "victim"]
            rate = lambda pi: np.mean([np.mean([x["detected"] for x in v["pi_sweep"]["victim"][pi]]) for v in S.values()])  # noqa: E731
            c0 = np.mean([np.mean([x["detected"] for x in rows["0.0"]]) for v in S.values()
                          for n, rows in v["pi_sweep"].items() if n != "victim"])
            L.append(f"| {k[0]} | {k[1] if k[1] != 'none' else 'no limit'} | {','.join(map(str, sorted(S)))} | "
                     f"{sum(x['detected'] for x in vic)}/{len(vic)} | {sum(x.get('target_localised', False) for x in vic)}/{len(vic)} | "
                     f"{ci([x['gap'] for x in vic])} | {sum(not x['detected'] for x in ctl)}/{len(ctl)} | "
                     f"{rate('0.1'):.2f} / {rate('0.3'):.2f} / {rate('0.5'):.2f} | {c0:.2f} |")
    print("\n".join(L))


if __name__ == "__main__":
    main()
