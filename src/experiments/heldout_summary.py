"""Held-out P2 against the reported P2, and the decision rule of the approved revision plan.

Decision rule (fixed before the held-out results were seen): for each main setting and per-input detector, the
held-out value becomes the reported one if (a) its mean P2 AUC lies outside the original 95% t-interval over seeds
at any budget, or (b) it changes the copies-needed verdict (median over seeds of the first budget with AUC >= 0.95,
not reached = >4096; QAE++ full counted at 2m). Otherwise the original values stay and the held-out values are a
supplementary check. Original values are read exactly as Table 4 and Fig. 3 read them (journal_draft3.py).

Reads runs/final_tables, RUN/rq2/{review_extras,global_x,heldout}.json. Writes into --out:
  heldout_summary.md, heldout_summary.json, heldout_p2_long.csv
    python -m experiments.heldout_summary --out ../results/qip_journal/revision
"""
from __future__ import annotations

import argparse
import glob
import json
import os

import numpy as np
import pandas as pd
from scipy import stats

from experiments import final_report as fr
from experiments.journal_draft3 import DT, load_gx
from experiments.review_report import MAIN_PREFIX, load_rx
from experiments.p2_reported import is_main_run, result_file

BUDGETS = [16, 64, 256, 1024, 4096]
NAMES = {"ours": "Shadow + IF", "realness": "Realness", "sign": "Sign (shadows)", "signx": "Sign (X basis)",
         "QAE++ fid. (trusted)": "QAE++ fid.", "QAE++ full (trusted)": "QAE++ full", "readout+IF": "Readout + IF"}
TRUSTED = ["ours", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]


def ci(v):
    v = np.asarray(v, float)
    h = stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else np.nan
    return float(v.mean()), float(h)


def copies_needed(per_seed: dict, factor: int = 1) -> float:
    """per_seed: {seed: {budget: auc}} -> median over seeds of the first budget reaching 0.95 (inf if none)."""
    firsts = []
    for s, a in per_seed.items():
        f = next((b for b in BUDGETS if a.get(b, 0) >= 0.95), np.inf)
        firsts.append(f * factor)
    return float(np.median(firsts))


def original_long(tables: str, runs_dir: str) -> pd.DataFrame:
    R, D, C, Rn, Dz = fr.load(tables)
    X = load_rx(runs_dir, R)
    GX = load_gx(runs_dir, R)
    P2 = C[C.protocol.eq("P2") & C.budget.isin(fr.BUDGETS)].copy()
    P2["b"] = P2.budget.astype(int)
    rows = []
    for _, r in P2[P2.det.isin(DT)].iterrows():
        rows.append({"run": r.run, "setting": r.setting, "seed": r.seed, "det": r.det, "budget": r.b, "auc": r.AUC})
    for _, r in X[X.kind == "sign"].iterrows():
        rows.append({"run": r.run, "setting": r.setting, "seed": r.seed, "det": "sign", "budget": int(r.budget), "auc": r.P2})
    for _, r in GX.iterrows():
        rows.append({"run": r.run, "setting": r.setting, "seed": r.seed, "det": "signx", "budget": int(r.budget), "auc": r.P2})
    O = pd.DataFrame(rows)
    main = [s for s in O.setting.unique() if (s.startswith(MAIN_PREFIX) and s.count("|") == 3) or s.startswith("Ising")]
    return O[O.setting.isin(main)], R


def heldout_long(R: pd.DataFrame, runs_dir: str):
    rows, extra = [], []
    for f in sorted(glob.glob(os.path.join(runs_dir, "*", "*", "rq2", "heldout.json"))):
        d = json.load(open(result_file(os.path.dirname(os.path.dirname(f)), "heldout")))
        run = d["run"]
        if not (R.run == run).any():                 # the attackers of m1_yz and informed_attackers: own summary
            continue
        meta = R[R.run == run].iloc[0]
        for m, dets in d["P2"].items():
            for det, v in dets.items():
                rows.append({"run": run, "setting": meta.setting, "seed": meta.seed, "det": det, "budget": int(m), "auc": v["AUC"],
                             "TPR_cal": v.get("TPR_cal"), "FPR_cal_src": v.get("FPR_cal_src")})
        e = {"run": run, "setting": meta.setting, "seed": meta.seed, "fid_mean": d["fidelity"]["mean"],
             "ASR_trig": d["victim"]["ASR_trig"], "target_rate_src": d["victim"]["target_rate_src"],
             "kt_copies": d["known_trigger"]["copies_needed"], "kt_auc_inf": d["known_trigger"]["AUC_exact_q"],
             "m_auc_median": None}
        for m, pt in d["pvalue_tests"].items():
            for name, v in pt.items():
                if name.startswith("union"):
                    e[f"{name}_FPR_src@{m}"], e[f"{name}_TPR@{m}"] = v["FPR_src"], v["TPR_trig"]
                else:
                    e[f"{name}_FPR_src@{m}"], e[f"{name}_TPR@{m}"] = v["FPR_src@0.05"], v["TPR_trig@0.05"]
        extra.append(e)
    return pd.DataFrame(rows), pd.DataFrame(extra)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", default="runs/final_tables")
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", default="../results/qip_journal/revision")
    a = ap.parse_args(argv)
    O, R = original_long(a.tables, a.runs)
    H, E = heldout_long(R, a.runs)
    H.to_csv(os.path.join(a.out, "heldout_p2_long.csv"), index=False)
    done = sorted(r for r in H.run.unique() if is_main_run(os.path.join(r, "rq2", "")))     # generality runs: separate
    order = fr.order_settings(sorted(O.setting.unique()))
    res, lines = {}, []
    complete = []
    for st in order:
        Hs, Os = H[H.setting == st], O[O.setting == st]
        n_h = Hs.seed.nunique()
        if n_h == 0:
            continue
        complete.append(n_h == 5)
        for det in DT:
            o, h = Os[Os.det == det], Hs[Hs.det == det]
            fac = 2 if det == "QAE++ full (trusted)" else 1
            flags_a, cells = [], {}
            for b in BUDGETS:
                om, oh = ci(o[o.budget == b].auc)
                hm = float(h[h.budget == b].auc.mean())
                out = bool(abs(hm - om) > (oh if np.isfinite(oh) else 0) + 1e-12)
                cells[b] = {"orig_mean": om, "orig_half": oh, "held_mean": hm, "outside": out}
                if out:
                    flags_a.append(b)
            cn_o = copies_needed({s: dict(zip(g.budget, g.auc)) for s, g in o.groupby("seed")}, fac)
            cn_h = copies_needed({s: dict(zip(g.budget, g.auc)) for s, g in h.groupby("seed")}, fac)
            flag_b = cn_o != cn_h
            res.setdefault(st, {})[det] = {"budgets": cells, "outside_at": flags_a, "copies_orig": cn_o, "copies_held": cn_h,
                                           "verdict_change": flag_b, "switch": bool(flags_a or flag_b), "n_seeds_held": int(n_h)}
    json.dump({"runs_done": len(done), "settings": res}, open(os.path.join(a.out, "heldout_summary.json"), "w"), indent=1,
              default=float)

    fmt_c = lambda c: ">4096" if not np.isfinite(c) else f"{c:g}"
    L = ["# Held-out P2 against the reported P2", "",
         f"Runs with held-out results: {len(done)} of 100. Rule (fixed in the approved plan before any held-out result): "
         "the held-out value is reported if its mean AUC lies outside the original 95% seed interval at any budget, or "
         "if the copies-needed verdict changes; otherwise the original stays.", "",
         "## P2 AUC at 4,096 copies: original mean ± 95% half-width → held-out mean (copies needed: original → held-out)", "",
         "| Setting | " + " | ".join(NAMES[d] for d in DT) + " |", "|---" * (len(DT) + 1) + "|"]
    for st, dets in res.items():
        row = [st.replace("10% dirty-label | ", "")]
        for det in DT:
            v = dets[det]
            c = v["budgets"][4096]
            mark = " **⚑**" if v["switch"] else ""
            row.append(f"{c['orig_mean']:.3f}±{c['orig_half']:.3f} → {c['held_mean']:.3f} "
                       f"({fmt_c(v['copies_orig'])}→{fmt_c(v['copies_held'])}){mark}")
        L.append("| " + " | ".join(row) + " |")
    sw = [(st, det, v["outside_at"], v["verdict_change"]) for st, d in res.items() for det, v in d.items() if v["switch"]]
    L += ["", f"⚑ = the rule switches this cell to the held-out value ({len(sw)} cells):", ""]
    L += [f"- {st} · {NAMES[det]}: outside the interval at {o or 'no budget'}; copies verdict changed: {vc}" for st, det, o, vc in sw]
    # pair fidelity, victim behaviour and the p-value tests on held-out sources
    if len(E):
        g = E.groupby("setting", sort=False)
        L += ["", "## Held-out pairs: fidelity, victim, known-trigger reference", "",
              "| Setting | mean F | ASR on triggered | target rate on sources | KT copies (median) | KT AUC limit |", "|---|---|---|---|---|---|"]
        for st in res:
            e = E[E.setting == st]
            L.append(f"| {st.replace('10% dirty-label | ', '')} | {e.fid_mean.mean():.4f} | {e.ASR_trig.mean():.3f} | "
                     f"{e.target_rate_src.mean():.3f} | {np.median([c if c else np.inf for c in e.kt_copies]):g} | {e.kt_auc_inf.mean():.3f} |")
        L += ["", "## p-value tests on held-out clean sources: false-positive rate at 0.05 (maximum over runs)", "",
              "| Budget | Realness | Sign (shadows) | Sign (X basis) | Union, each at 0.05 | Union, each at 0.05/3 |", "|---|---|---|---|---|---|"]
        for m in BUDGETS:
            L.append(f"| {m} | {E[f'realness_FPR_src@{m}'].max():.3f} | {E[f'sign_FPR_src@{m}'].max():.3f} | "
                     f"{E[f'signx_FPR_src@{m}'].max():.3f} | {E[f'union_each_0.05_FPR_src@{m}'].max():.3f} | "
                     f"{E[f'union_each_0.05/3_FPR_src@{m}'].max():.3f} |")
        L += ["", "## Trusted-set detectors at 4,096 copies: threshold calibrated on poolA[300:400] (mean over seeds)", "",
              "| Setting | " + " | ".join(f"{NAMES[d]} TPR / FPR" for d in TRUSTED) + " |", "|---" * (len(TRUSTED) + 1) + "|"]
        for st in res:
            h4 = H[(H.setting == st) & (H.budget == 4096)]
            L.append("| " + st.replace("10% dirty-label | ", "") + " | " + " | ".join(
                f"{h4[h4.det == d].TPR_cal.mean():.3f} / {h4[h4.det == d].FPR_cal_src.mean():.3f}" for d in TRUSTED) + " |")
    open(os.path.join(a.out, "heldout_summary.md"), "w").write("\n".join(L) + "\n")
    print(f"{len(done)} runs, {len(res)} settings with results, {sum(complete)} complete; {len(sw)} cells switch")


if __name__ == "__main__":
    main()
