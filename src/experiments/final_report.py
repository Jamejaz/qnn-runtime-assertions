"""Final reports from the tidy tables of experiments.final_tables.

    python -m experiments.final_report --tables <final_tables folder> --out <folder>

Writes
  summary_seeds.md            RQ3 on MNIST and Ising: Step 0, trigger-only detection (P2) for every detector,
                              copies to AUC 0.95 against the per-input Helstrom floor, the training-pool and
                              class-mismatch controls, the realness test's error rates
  dose_response_summary.md    the model-level dose-response test: victims, clean controls, contamination sweep
  generality_summary.md       circuits, readout, poisoning rate, loss ablations (A4), all qubit pairs (A5),
                              clean-label (A11), QSentry convergence (A19)
  p2_auc_by_setting.csv       the P2 table behind the reports (mean, 95% t-interval, n)
Every value is a mean over the 5 training seeds with a 95% t-interval unless a column says otherwise.
"""
import argparse
import json
import math
import os

import numpy as np
import pandas as pd
from scipy import stats

NAMES = {"ours (XYZ 1+2-qubit)": "ours", "1-qubit only": "ours 1-qubit", "Z only": "ours Z only",
         "realness test (odd-Y, no trusted set)": "realness",
         "QAE++ full score [trusted set]": "QAE++ full (trusted)", "QAE++ fidelity only [trusted set]": "QAE++ fid. (trusted)",
         "QAE++ full score [as designed: clean training set]": "QAE++ full (clean train)",
         "QAE++ fidelity only [as designed: clean training set]": "QAE++ fid. (clean train)",
         "Readout + IF (output, clean reference)": "readout+IF", "QSentry-ICA (best d,K)": "QSentry-ICA",
         "QSentry-PCA (best d,K)": "QSentry-PCA", "Spectral signature": "spectral"}
INPUT = ["ours", "ours 1-qubit", "ours Z only", "realness", "QAE++ fid. (trusted)", "QAE++ full (trusted)"]
OUTPUT = ["readout+IF"]
POOL = ["QSentry-ICA", "QSentry-PCA", "spectral"]
BUDGETS = ["16", "64", "256", "1024", "4096"]


def ci(v, d=3):
    v = np.asarray(pd.to_numeric(pd.Series(v), errors="coerce").dropna(), float)
    if len(v) == 0:
        return "–"
    if len(v) == 1:
        return f"{v[0]:.{d}f}"
    h = stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / math.sqrt(len(v))
    return f"{v.mean():.{d}f} ± {h:.{d}f}"


def md(df, index=True):
    df = df.reset_index() if index else df
    cols = [str(c) for c in df.columns]
    rows = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    cell = lambda x: "" if (isinstance(x, float) and np.isnan(x)) else str(x).replace(" | ", " · ")
    rows += ["| " + " | ".join(cell(x) for x in r) + " |" for r in df.values]
    return "\n".join(rows)


def order_settings(ss):
    def key(s):
        p = [x.strip() for x in s.split("|")]
        trig = p[-1]
        f = float(trig.split("=")[1]) if "=" in trig else 0.0
        return (p[0] != "MNIST", " | ".join(p[1:-1]), trig != "published", trig.split()[0], f)
    return sorted(ss, key=key)


def load(tables):
    R = pd.read_csv(os.path.join(tables, "runs.csv"))
    D = pd.read_csv(os.path.join(tables, "detectors.csv"), low_memory=False)
    for c in ("AUC", "TPR", "F1"):
        D[c] = pd.to_numeric(D[c], errors="coerce")
    D = D.merge(R[["run", "setting", "seed"]], on="run")
    C = D[D.source.isin(["controls", "baselines"])].copy()
    C["det"] = C.detector.map(NAMES)
    A = D[D.source.eq("allpairs")].copy()
    A["det"] = A.detector.map(NAMES) + " [28 pairs]"
    Rn = pd.read_csv(os.path.join(tables, "realness.csv")).merge(R[["run", "setting"]], on="run")
    Dz = pd.read_csv(os.path.join(tables, "dose.csv"), low_memory=False).merge(R[["run", "setting"]], on="run")
    return R, D, pd.concat([C, A]), Rn, Dz


def first_budget(sub):
    s = sub.set_index("budget").AUC
    for b in BUDGETS:
        if b in s.index and s[b] >= 0.95:
            return int(b)
    return np.nan


def copies_table(C, R, settings, dets):
    P2 = C[C.protocol.eq("P2") & C.budget.isin(BUDGETS) & C.setting.isin(settings) & C.det.isin(dets)]
    x = P2.groupby(["setting", "det", "seed"]).apply(first_budget, include_groups=False).rename("m").reset_index()

    def summ(m):
        r = m.dropna()
        return ">4096 (0/5)" if len(r) == 0 else f"{int(np.median(r))} ({len(r)}/{len(m)})"
    T = x.groupby(["setting", "det"]).m.apply(summ).unstack().reindex(index=settings, columns=dets)
    H = R.groupby("setting").agg(b=("helstrom_budget_mean_error_le_0.05", "median"), m=("helstrom_m_star_median", "median"))
    T.insert(0, "Helstrom floor: budget (median m*)", [f"{int(H.loc[s, 'b'])} ({H.loc[s, 'm']:.1f})" for s in settings])
    return T


def step0_table(R, settings):
    g = R[R.setting.isin(settings)].groupby("setting")
    T = pd.DataFrame({"seeds": g.size(), "fidelity (mean)": g.trigger_fidelity_mean.apply(ci), "ASR": g.victim_ASR.apply(ci),
                      "CA drop": g.CA_drop.apply(ci), "Step 0 valid": g.step0_valid.apply(lambda s: f"{int(s.sum())}/{len(s)}"),
                      "own clean model fooled": g.clean_model_fooling_rate.apply(ci),
                      "3 independent clean models fooled": g.independent_fooled_mean.apply(ci),
                      "Helstrom m* (median per input)": g.helstrom_m_star_median.apply(lambda v: ci(v, 1))})
    return T.reindex(settings)


def auc_table(C, settings, dets, budget, protocol="P2"):
    t = C[C.protocol.eq(protocol) & C.budget.eq(budget) & C.setting.isin(settings) & C.det.isin(dets)]
    return t.groupby(["setting", "det"]).AUC.apply(ci).unstack().reindex(index=settings, columns=dets)


def summary_seeds(R, D, C, Rn, out):
    S = order_settings([s for s in R.setting.unique() if (" QNN1-10 | 10% dirty-label | " in s and "loss" not in s)
                        or s.startswith("Ising")])
    L = ["# RQ3 on MNIST and Ising: stealth vs attack success vs detection, every detector",
         "",
         "Generated by `src/experiments/final_report.py` from `final_tables/*.csv` (built by `final_tables.py` from every "
         "run folder's JSON files). 5 training seeds per row; mean ± 95% t-interval unless stated. MNIST = digits 0–3, "
         "amplitude-encoded on 8 qubits, QNN1-10. Ising = transverse-field Ising ground states, 8 qubits, QNN2-10, class 0 "
         "= paramagnetic phase. 'published' = the unconstrained QS-UAP trigger; full = Rot+CZ generator; real = RY+CZ "
         "generator (states stay real, built against the realness test).",
         "",
         "## 1. Attack (pre-registered Step 0: ASR ≥ 0.90 and clean-accuracy drop ≤ 0.05)",
         "",
         "F* bounds the mean fidelity from below; on Ising at F* = 0.5 and 0.75 the trained triggers overshoot it, so the "
         "measured fidelity is the one to read. The Helstrom m* is the per-input number of copies an optimal detector that "
         "knows both states needs for 5% error (median over inputs).",
         "", md(step0_table(R, S)), ""]
    dets = INPUT + OUTPUT
    for b in ("1024", "4096"):
        L += [f"## {'2' if b == '1024' else '3'}. Detecting the trigger itself (P2), AUC at {int(b):,} copies per input", "",
              "P2 = the same source state with vs without the trigger. Input-level detectors (ours, ablations, realness, "
              "QAE++) and the readout + isolation forest use a trusted set of all classes. The pool-level baselines "
              "(QSentry, spectral signature) are not in this table: under P2 their pool holds no clean target-class "
              "inputs, so a working backdoor separates it by predicted class alone (on Ising, with one non-target class, "
              "trivially); they are reported in their own setting, the training pool (section 5).", "",
              md(auc_table(C, S, dets, b)), ""]
    L += ["## 4. Copies needed for P2 AUC ≥ 0.95, against the per-input Helstrom floor", "",
          "Per run, the smallest of 16 / 64 / 256 / 1,024 / 4,096 copies at which P2 AUC ≥ 0.95; cell = median over the "
          "seeds that reach it (seeds reaching / 5). Floor = the smallest budget at which the per-input Helstrom error, "
          "averaged over inputs, is ≤ 0.05 (median over seeds), with the median per-input m*. The floor assumes the "
          "detector knows both states; ours knows neither, so the gap measures the price of not knowing the clean state.",
          "", md(copies_table(C, R, S, dets)), ""]
    pool = C[C.det.isin(POOL + ["ours", "QAE++ fid. (trusted)", "readout+IF"]) & C.budget.eq("4096") & C.setting.isin(S)]
    t = pool.groupby(["setting", "det", "protocol"]).AUC.mean().unstack(["det", "protocol"])
    keep = [(d, p) for d in ["ours", "QAE++ fid. (trusted)", "readout+IF", "QSentry-ICA", "QSentry-PCA", "spectral"] for p in ("P1", "C0")]
    t = t.reindex(index=S)[[k for k in keep if k in t.columns]].round(3)
    t.columns = [f"{d} {p}" for d, p in t.columns]
    L += ["## 5. Training pool (P1) and the class-mismatch control (C0), AUC at 4,096 copies (mean over seeds)", "",
          "P1 = clean target-labelled samples vs poisoned samples (the training-set inspection that QSentry and spectral "
          "signature are designed for). C0 = the same negatives vs the poisoned samples' source states without the "
          "trigger: class mismatch only. Where C0 is close to P1, P1 measures class mismatch, not the trigger. On Ising "
          "C0 is 0.99–1.00 for every input-level detector, so the pre-registered F* = 0.999 rule (which reads the "
          "training-pool AUC of ours within 1,024 copies) fired on all 10 F* = 0.99 runs because of the phase "
          "difference; P2 at F* = 0.99 is 0.56–0.57 at 1,024 copies. The F* = 0.999 runs are reported as stress data.",
          "", md(t), ""]
    rr = Rn[Rn.setting.isin(S) & Rn.budget.eq(4096)]
    rt = rr.groupby(["setting", "alpha"])[["FPR_neg", "FPR_src", "TPR_trig"]].mean().unstack("alpha")
    rt = rt[[(m, a) for a in (0.05, 0.01) for m in ("FPR_neg", "FPR_src", "TPR_trig")]].reindex(S).round(3)
    rt.columns = [f"{m} α={a:g}" for m, a in rt.columns]
    L += ["## 6. Realness test as a decision rule (per-input p-values, no trusted set), 4,096 copies", "",
          "FPR on clean negatives and on the untriggered source states; TPR on triggered states (mean over seeds). "
          "FPR_neg is one fixed draw shared by all runs of a dataset; FPR_src varies with the run.", "", md(rt), ""]
    open(os.path.join(out, "summary_seeds.md"), "w").write("\n".join(L))
    p2 = C[C.protocol.eq("P2") & C.setting.isin(S)].groupby(["setting", "det", "budget"]).AUC.agg(["mean", "std", "count"])
    p2.reset_index().to_csv(os.path.join(out, "p2_auc_by_setting.csv"), index=False)
    return S


def dose_summary(R, Dz, out):
    Dz = Dz.copy()
    Dz["victim"] = Dz.model.eq("victim")
    S = order_settings(R.setting.unique())
    main = Dz[Dz.rep.eq("main")]
    rows = []
    for s in S:
        v, c = main[main.setting.eq(s) & main.victim], main[main.setting.eq(s) & ~main.victim]
        sw = Dz[~Dz.rep.eq("main") & Dz.setting.eq(s)]
        row = {"setting": s, "victim flagged (π = 1)": f"{int(v.detected.sum())}/{len(v)}",
               "target class found": f"{int(v.target_localised.fillna(False).astype(bool).sum())}/{len(v)}",
               "clean models flagged (π = 1)": f"{int(c.detected.sum())}/{len(c)}"}
        for pi, g in sw[sw.victim].groupby("pi"):
            row[f"victim π={pi:g}"] = f"{g.detected.mean():.1f}"
        row["clean models flagged, sweep"] = f"{sw[~sw.victim].detected.mean():.2f}"
        rows.append(row)
    T = pd.DataFrame(rows)
    allc = main[~main.victim]
    L = ["# Dose-response test (Zhang et al. 2026, Algorithm 1): model-level baseline on every run", "",
         "Generated by `src/experiments/final_report.py`. Settings: M = 30, N = 1,000, ρ = 0, 0.2, …, 1, S = 1,024 shots, "
         "τ = 0.10, α = 0.05, τ_cold = −0.05, sign test + Holm. One query = argmax of the classical head on S-shot readout "
         "estimates. Reference = independent clean model 1; clean controls = independent clean models 2 and 3 (the same "
         "three per data set and circuit), tested with the run's trigger. Main test: suspect pool fully triggered "
         "(π = 1). Sweep: contamination π of the suspect pool, 2 repetitions per π and seed, so each sweep cell is a rate "
         "over 10 tests.", "",
         f"Across all settings the clean control models were flagged in {int(allc.detected.sum())}/{len(allc)} main tests. "
         "False alarms follow transfer: where the trigger alone fools clean models (published and low-F* triggers, and "
         "Ising up to F* = 0.9), the clean controls are flagged as often as the victims; at MNIST F* ≥ 0.9 none are. The "
         "test needs a clean reference model and a suspect pool in which a fifth or more of the inputs are triggered, and "
         "it flags a model, not inputs.", "", md(T, index=False), ""]
    open(os.path.join(out, "dose_response_summary.md"), "w").write("\n".join(L))


def generality_summary(R, D, C, out):
    G = [s for s in order_settings(R.setting.unique()) if s.startswith("MNIST") and not (
        " QNN1-10 | 10% dirty-label | " in s and "loss" not in s and "published" not in s and "F*=0.9" not in s)]
    dets = ["ours", "realness", "QAE++ fid. (trusted)", "readout+IF"]
    L = ["# Generality: circuits, readout, poisoning rate, attack losses (A4), qubit pairs (A5), clean-label (A11), "
         "QSentry convergence (A19)", "",
         "Generated by `src/experiments/final_report.py`. MNIST, 5 seeds per row, mean ± 95% t-interval. The QNN1-10, "
         "10% dirty-label rows are the main runs, repeated here for comparison.", "",
         "## 1. Attack (Step 0)", "", md(step0_table(R, G)), ""]
    for b in ("256", "4096"):
        L += [f"## {'2' if b == '256' else '3'}. Trigger-only detection (P2), AUC at {int(b):,} copies", "",
              md(auc_table(C, G, dets, b)), ""]
    q = D[D.source.eq("rq1") & D.detector.eq("QSentry-ICA (best d,K)") & D.setting.isin(G)]
    t = q.groupby(["setting", "budget"]).F1.apply(ci).unstack().reindex(index=G, columns=["128", "1024", "8192", "None"])
    t.columns = ["F1 at 128 shots", "1,024", "8,192", "exact readout"]
    L += ["## 4. RQ1: QSentry-ICA (oracle-tuned d, K) on the training pool, F1", "",
          "QSentry's own setting: the training samples labelled as the target class. Its paper's mean F1 is 0.758 at 1% "
          "and 0.932 at 10% poisoning (QSentry Table I).", "", md(t), ""]
    a = C[C.protocol.eq("P2") & C.det.isin(["ours", "ours [28 pairs]", "realness", "realness [28 pairs]"]) &
          C.budget.isin(["1024", "4096"]) & C.run.isin(D[D.source.eq("allpairs")].run.unique())]
    S5 = order_settings(a.setting.unique())
    t = a.groupby(["setting", "det", "budget"]).AUC.apply(ci).unstack(["det", "budget"]).reindex(S5)
    t = t[[(d, b) for d in ["ours", "ours [28 pairs]", "realness", "realness [28 pairs]"] for b in ("1024", "4096")]]
    t.columns = [f"{d} {b}" for d, b in t.columns]
    L += ["## 5. A5: ring neighbours (8 pairs) vs all 28 qubit pairs, P2 AUC (the 45 re-scored MNIST runs)", "",
          md(t), ""]
    conv = os.path.join(os.path.dirname(os.path.abspath(out)), "_a19.json")
    L += ["## 6. A19: QSentry-ICA with max_iter 1,000 vs 10,000 (seed 0, training pool)", ""]
    if os.path.isfile(conv):
        j = json.load(open(conv))["results"]
        rows = [{"shots": k, "F1 (1,000)": f"{v['1000']['F1']:.3f}", "F1 (10,000)": f"{v['10000']['F1']:.3f}",
                 "unconverged fits (1,000 / 10,000)": f"{v['1000']['not_converged_fits']} / {v['10000']['not_converged_fits']} of {v['1000']['fits']}"}
                for k, v in j.items()]
        L += [md(pd.DataFrame(rows), index=False), ""]
    open(os.path.join(out, "generality_summary.md"), "w").write("\n".join(L))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--a19", default=None, help="rq2/qsentry_convergence.json of the A19 run")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    if a.a19:
        import shutil
        shutil.copy(a.a19, os.path.join(os.path.dirname(os.path.abspath(a.out)), "_a19.json"))
    R, D, C, Rn, Dz = load(a.tables)
    summary_seeds(R, D, C, Rn, a.out)
    dose_summary(R, Dz, a.out)
    generality_summary(R, D, C, a.out)
    print("wrote", sorted(os.listdir(a.out)))


if __name__ == "__main__":
    main()
