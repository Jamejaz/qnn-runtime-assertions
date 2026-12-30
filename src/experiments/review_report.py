"""Tables, figures and quoted numbers of the first analysis (training pairs).

Reads runs/final_tables (the 165 LUMI runs) and every RUN/rq2/review_extras.json (sign test, known-trigger
reference, deployment AUC; see review_extras.py). Writes, into --out:
  table_attack_rows.tex, table_detect_rows.tex   LaTeX rows of Tables II and III
  fig_p2_vs_copies.png, fig_gap.png               Figs. 2 and 3
  review_numbers.json                             every number the paper quotes from these analyses
  review_extras_all.csv                           the per-run results of review_extras.py in one table

    python -m experiments.review_report --tables runs/final_tables --runs runs --out paper
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os

import numpy as np
import pandas as pd
from scipy import stats

from experiments import final_report as fr

MAIN_PREFIX = "MNIST | QNN1-10 | 10% dirty-label |"


def ci_str(v, d=3, dh=2):
    v = np.asarray(pd.to_numeric(pd.Series(v), errors="coerce").dropna(), float)
    h = stats.t.ppf(0.975, len(v) - 1) * v.std(ddof=1) / math.sqrt(len(v)) if len(v) > 1 else float("nan")
    return v.mean(), f"{v.mean():.{d}f}$\\pm${h:.{dh}f}"


def load_rx(runs_dir: str, R: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for f in glob.glob(os.path.join(runs_dir, "*", "*", "rq2", "review_extras.json")):
        d = json.load(open(f))
        base = {"run": d["run"]}
        for S, v in d["sign_test"].items():
            rows.append({**base, "kind": "sign", "budget": int(S), "P2": v["P2"]["AUC"], "deploy": v["deploy"]["AUC"],
                         "FPR_src": v["FPR_src@0.05"], "FPR_clean": v["FPR_clean_all@0.05"], "TPR": v["TPR_trig@0.05"]})
        kt = d["known_trigger"]
        rows.append({**base, "kind": "kt", "copies": kt["copies_needed"], "D1": kt["D1_eval"], "AUC_inf": kt["AUC_exact_q"],
                     **{f"kt{m}": a for m, a in kt["AUC"].items()}})
        se = d["sign_exact"]
        rows.append({**base, "kind": "exact", "neg_trig": se["trig"]["frac_min_negative"], "neg_src": se["src"]["frac_min_negative"],
                     "neg_clean": se["poolA"]["frac_min_negative"]})
        for S, v in d["deploy"].items():
            for meth, m in v.items():
                rows.append({**base, "kind": "deploy", "budget": int(S), "det": meth, "AUC": m["AUC"]})
    X = pd.DataFrame(rows)
    return X.merge(R[["run", "setting", "seed"]], on="run", how="left")


def trig_label(st):
    trig = st.split("|")[-1].strip()
    return "published" if trig == "published" else trig.replace("full", "complex").replace("F*=", "")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", default="runs/final_tables")
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", default="paper")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    R, D, C, Rn, Dz = fr.load(a.tables)
    MAIN = [s for s in R.setting.unique() if (s.startswith(MAIN_PREFIX) and s.count("|") == 3) or s.startswith("Ising")]
    order = fr.order_settings(MAIN)
    X = load_rx(a.runs, R)
    X.to_csv(os.path.join(a.out, "review_extras_all.csv"), index=False)
    P2 = C[C.protocol.eq("P2") & C.budget.isin(fr.BUDGETS)].copy()
    P2["b"] = P2.budget.astype(int)
    P1 = C[C.protocol.eq("P1")].copy()
    num = {"n_runs_review": int(X.run.nunique())}

    # ---------- per-setting attack summary
    A = {}
    for st in order:
        r = R[R.setting == st]
        A[st] = {"F": r.trigger_fidelity_mean.mean(), "ASR": r.victim_ASR.mean(), "dCA": r.CA_drop.mean(),
                 "dCA_max": r.CA_drop.max(), "valid": int(r.step0_valid.sum()), "transfer": r.independent_fooled_mean.mean(),
                 "mstar": r.helstrom_m_star_median.median(), "hb": r.loc[:, "helstrom_budget_mean_error_le_0.05"].median()}
    num["dCA_max_mean"] = max(v["dCA"] for v in A.values())
    num["dCA_max_run"] = max(v["dCA_max"] for v in A.values())

    # ---------- known-trigger copies (median over seeds; not reached = inf)
    kt = X[X.kind == "kt"].copy()
    kt["c"] = kt.copies.astype(float).fillna(np.inf)
    ktm = kt.groupby("setting").c.median()

    def kt_cell(st):
        m = ktm.get(st, np.nan)
        return "$>$4k" if not np.isfinite(m) else (f"{m / 1024:.0f}k" if m >= 1024 else f"{m:.0f}")

    rows, prev = [], None
    for st in order:
        v, data = A[st], st.split("|")[0].strip()
        dcell = ""
        if data != prev:
            n = sum(1 for s in order if s.startswith(data))
            dcell = f"\\multirow{{{n}}}{{*}}{{{data}}}"
            if prev is not None:
                rows.append("\\midrule")
            prev = data
        ms = v["mstar"]
        ms_s = f"{ms:.1f}" if ms < 10 else f"{ms:,.0f}"
        dca = 0.0 if abs(v["dCA"]) < 5e-4 else v["dCA"]
        rows.append(f"{dcell} & {trig_label(st)} & {v['F']:.3f} & {v['ASR']:.3f} & {dca:.3f} & {v['valid']}/5 & "
                    f"{v['transfer']:.3f} & {ms_s} & {kt_cell(st)} \\\\")
    open(os.path.join(a.out, "table_attack_rows.tex"), "w").write("\n".join(rows) + "\n")

    # ---------- detection table (P2 AUC at 4,096 copies, spectral under P1)
    DT = ["ours", "realness", "sign", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]

    def p2_vals(st, d, S=4096):
        if d == "sign":
            return X[(X.kind == "sign") & (X.setting == st) & (X.budget == S)].P2
        return P2[(P2.setting == st) & (P2.det == d) & (P2.b == S)].AUC

    rows, prev, best = [], None, {}
    for st in order:
        data = st.split("|")[0].strip()
        cells, means = [], []
        for d in DT:
            m, s_ = ci_str(p2_vals(st, d))
            cells.append(s_)
            means.append(round(m, 3))
        top = max(means)
        best[st] = {"auc": top, "det": [DT[i] for i, mm in enumerate(means) if mm == top]}
        cells = [f"\\textbf{{{c}}}" if means[i] == top else c for i, c in enumerate(cells)]
        _, sps = ci_str(P1[(P1.det == "spectral") & (P1.setting == st) & (P1.budget.astype(str) == "4096")].AUC)
        dcell = ""
        if data != prev:
            n = sum(1 for s in order if s.startswith(data))
            dcell = f"\\multirow{{{n}}}{{*}}{{{data}}}"
            if prev is not None:
                rows.append("\\midrule")
            prev = data
        rows.append(f"{dcell} & {trig_label(st)} & " + " & ".join(cells) + f" & {sps} \\\\")
    open(os.path.join(a.out, "table_detect_rows.tex"), "w").write("\n".join(rows) + "\n")

    # ---------- copies needed: best blind per-input method vs known-trigger defender
    METH = fr.INPUT + fr.OUTPUT
    q = P2[P2.setting.isin(MAIN) & P2.det.isin(METH)]
    x = q.groupby(["setting", "det", "seed"]).apply(fr.first_budget, include_groups=False).rename("m").reset_index()
    sg = X[X.kind == "sign"]
    sgb = sg[sg.P2 >= 0.95].groupby(["setting", "seed"]).budget.min().rename("m").reset_index()
    sga = sg[["setting", "seed"]].drop_duplicates().merge(sgb, how="left", on=["setting", "seed"])
    sga["det"] = "sign"
    x = pd.concat([x, sga[["setting", "det", "seed", "m"]]])
    x["m"] = x.m.astype(float).fillna(np.inf)
    med = x.groupby(["setting", "det"]).m.median().unstack()
    G = pd.DataFrame({st: {"F": A[st]["F"], "valid": A[st]["valid"], "hb": A[st]["hb"], "best": med.loc[st].min(),
                           "kt": ktm.get(st, np.nan)} for st in order}).T
    valid = G[G.valid >= 3]
    reached = valid[np.isfinite(valid.best.astype(float))]
    num["blind_over_kt_min"] = float((reached.best / reached.kt).min())
    num["blind_over_kt_max"] = float((reached.best / reached.kt).max())
    num["blind_min"] = float(reached.best.min())
    num["blind_max"] = float(reached.best.max())
    num["not_reached_valid"] = [st for st in valid.index if not np.isfinite(float(valid.loc[st, "best"]))]
    num["kt_over_hb_valid"] = sorted({float(v) for v in (valid.kt / valid.hb)})
    num["kt"] = {st: (float(v) if np.isfinite(v) else None) for st, v in ktm.items()}
    num["best_p2_4096"] = best
    num["kt_auc_inf"] = X[X.kind == "kt"].groupby("setting").AUC_inf.mean().to_dict()
    num["D1"] = X[X.kind == "kt"].groupby("setting").D1.mean().to_dict()

    # ---------- sign test numbers
    sgf = X[X.kind == "sign"]
    num["sign_FPR_src_max"] = float(sgf.FPR_src.max())
    num["sign_FPR_clean_max"] = float(sgf.FPR_clean.max())
    s4 = sgf[sgf.budget == 4096]
    num["sign_P2_4096"] = s4.groupby("setting").P2.mean().to_dict()
    num["sign_TPR_4096"] = s4.groupby("setting").TPR.mean().to_dict()
    ex = X[X.kind == "exact"]
    num["neg_trig"] = ex.groupby("setting").neg_trig.mean().to_dict()
    num["neg_clean_max"] = float(max(ex.neg_src.max(), ex.neg_clean.max()))

    # ---------- deployment vs P2 at 4,096 copies
    dp = X[(X.kind == "deploy") & (X.budget == 4096)].groupby(["setting", "det"]).AUC.mean().unstack()
    pmap = {"Shadow + IF": "ours", "Realness test": "realness", "QAE++ fidelity [trusted]": "QAE++ fid. (trusted)",
            "QAE++ full score [trusted]": "QAE++ full (trusted)", "Readout + IF": "readout+IF", "Sign test": "sign"}
    diffs = {}
    for meth, d in pmap.items():
        if meth not in dp:
            continue
        for st in dp.index:
            if pd.notna(dp.loc[st, meth]):
                p = p2_vals(st, d).mean()
                diffs[(meth, st)] = float(dp.loc[st, meth] - p)
    num["deploy_settings"] = sorted({st for _, st in diffs}, key=order.index)
    num["deploy_settings_full"] = sorted({st for (m, st) in diffs if m == "Shadow + IF"}, key=order.index)
    num["deploy_settings_qae"] = sorted({st for (m, st) in diffs if m == "QAE++ fidelity [trusted]"}, key=order.index)
    num["deploy_settings_sign"] = sorted({st for (m, st) in diffs if m == "Sign test"}, key=order.index)
    num["deploy_maxabs_except_sign"] = max(abs(v) for (m, _), v in diffs.items() if m != "Sign test")
    num["deploy_sign_ising"] = [min(v for (m, st), v in diffs.items() if m == "Sign test" and st.startswith("Ising")),
                                max(v for (m, st), v in diffs.items() if m == "Sign test" and st.startswith("Ising"))]
    num["deploy_sign_mnist_maxabs"] = max(abs(v) for (m, st), v in diffs.items() if m == "Sign test" and st.startswith("MNIST"))
    num["spectral_P1"] = P1[(P1.det == "spectral") & P1.setting.isin(MAIN) & (P1.budget.astype(str) == "4096")].groupby("setting").AUC.mean().to_dict()
    num["spectral_C0"] = C[C.protocol.eq("C0") & C.setting.isin(MAIN) & (C.budget.astype(str) == "4096") & (C.det == "spectral")].groupby("setting").AUC.mean().to_dict()
    json.dump(num, open(os.path.join(a.out, "review_numbers.json"), "w"), indent=1, default=float)

    make_figures(a.out, P2, X, R, G, order)
    print("wrote tables, figures and review_numbers.json to", a.out)


def make_figures(out, P2, X, R, G, order):
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "legend.fontsize": 7,
                         "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
                         "savefig.dpi": 400, "savefig.bbox": "tight", "legend.frameon": False})
    xs = [16, 64, 256, 1024, 4096]
    H = R.groupby("setting")["helstrom_budget_mean_error_le_0.05"].median()
    DETS = [("ours", "Shadow + IF", "#0072B2", "o"), ("realness", "Realness test", "#D55E00", "s"),
            ("sign", "Sign test", "#CC79A7", "v"), ("QAE++ fid. (trusted)", "QAE++ (fidelity)", "#009E73", "^"),
            ("readout+IF", "Readout + IF", "#7F7F7F", "D")]
    PANELS = [(f"{MAIN_PREFIX} published", "MNIST, published"), (f"{MAIN_PREFIX} full F*=0.9", "MNIST, complex, F*=0.9"),
              (f"{MAIN_PREFIX} real F*=0.9", "MNIST, real, F*=0.9"), ("Ising | QNN2-10 | 10% dirty-label | real F*=0.9", "Ising, real, F*=0.9")]

    def series(st, det):
        g = (X[(X.kind == "sign") & (X.setting == st)].groupby("budget").P2 if det == "sign"
             else P2[(P2.setting == st) & (P2.det == det)].groupby("b").AUC)
        m, n, sd = g.mean().reindex(xs), g.count().reindex(xs), g.std(ddof=1).reindex(xs)
        return m, stats.t.ppf(0.975, n - 1) * sd / np.sqrt(n)

    fig, axs = plt.subplots(1, 4, figsize=(7.16, 2.1), sharey=True)
    for k, (ax, (st, title)) in enumerate(zip(axs, PANELS)):
        for det, lab, col, mk in DETS:
            m, h = series(st, det)
            ax.fill_between(xs, np.clip(m - h, 0, 1), np.clip(m + h, 0, 1), color=col, alpha=0.13, lw=0)
            ax.plot(xs, m, color=col, marker=mk, ms=3.5, lw=1.2, label=lab)
        ax.set_xscale("log", base=2)
        ax.set_xticks(xs)
        ax.set_xticklabels(["16", "64", "256", "1k", "4k"])
        ax.minorticks_off()
        ax.axhline(0.95, color="#6B6B6B", lw=0.6, ls=":")
        if H[st] >= 16:
            ax.axvline(H[st], color="black", lw=0.8, ls="--")
        ax.set_title(title, fontsize=7, loc="left", x=0.08)
        ax.set_xlim(12, 5400)
        ax.text(-0.04, 1.03, "abcd"[k], transform=ax.transAxes, fontweight="bold", fontsize=9, ha="right", va="bottom")
    axs[0].set_ylim(0.2, 1.03)
    axs[0].set_ylabel("P2 AUC (trigger only)")
    fig.supxlabel("Copies per input", fontsize=8, y=0.02)
    h_, l_ = axs[0].get_legend_handles_labels()
    h_ += [Line2D([], [], color="black", lw=0.8, ls="--"), Line2D([], [], color="#6B6B6B", lw=0.6, ls=":")]
    l_ += ["Helstrom limit", "AUC 0.95"]
    fig.legend(h_, l_, loc="upper center", ncol=7, bbox_to_anchor=(0.5, 1.09), fontsize=7, handlelength=1.5, columnspacing=0.8)
    fig.subplots_adjust(wspace=0.06, bottom=0.2)
    fig.savefig(os.path.join(out, "fig_p2_vs_copies.png"))
    plt.close(fig)

    # Journal version (QIP, single column 31 pc = 5.16 in): the same panels and series, 2 x 2.
    fig, axs = plt.subplots(2, 2, figsize=(5.16, 4.3), sharey=True, sharex=True)
    for k, (ax, (st, title)) in enumerate(zip(axs.ravel(), PANELS)):
        for det, lab, col, mk in DETS:
            m, h = series(st, det)
            ax.fill_between(xs, np.clip(m - h, 0, 1), np.clip(m + h, 0, 1), color=col, alpha=0.13, lw=0)
            ax.plot(xs, m, color=col, marker=mk, ms=3.5, lw=1.2, label=lab)
        ax.set_xscale("log", base=2)
        ax.set_xticks(xs)
        ax.set_xticklabels(["16", "64", "256", "1k", "4k"])
        ax.minorticks_off()
        ax.axhline(0.95, color="#6B6B6B", lw=0.6, ls=":")
        ax.set_title(title, fontsize=8, loc="left", x=0.06)
        ax.set_xlim(12, 5400)
        ax.text(-0.03, 1.02, "abcd"[k], transform=ax.transAxes, fontweight="bold", fontsize=9, ha="right", va="bottom")
    axs[0, 0].set_ylim(0.2, 1.03)
    for ax in axs[:, 0]:
        ax.set_ylabel("P2 AUC (trigger only)")
    for ax in axs[1, :]:
        ax.set_xlabel("Copies per input")
    h_, l_ = axs[0, 0].get_legend_handles_labels()
    h_ += [Line2D([], [], color="#6B6B6B", lw=0.6, ls=":")]
    l_ += ["AUC 0.95"]
    fig.legend(h_, l_, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.06), fontsize=7, handlelength=1.5, columnspacing=1.0)
    fig.subplots_adjust(wspace=0.08, hspace=0.28)
    fig.savefig(os.path.join(out, "fig_p2_vs_copies_2x2.png"))
    plt.close(fig)

    u = lambda F: -np.log10(1 - np.asarray(F))
    NR = 16384
    Fs = np.linspace(0.08, 0.9993, 600)
    STY = {("MNIST", "complex"): ("o", "#000000", True, -0.12), ("MNIST", "real"): ("o", "#000000", False, -0.04),
           ("Ising", "complex"): ("s", "#7B3294", True, 0.04), ("Ising", "real"): ("s", "#7B3294", False, 0.12)}
    fig, ax = plt.subplots(figsize=(3.5, 2.7))
    ax.plot(u(Fs), np.log(0.19) / np.log(Fs), color="#6B6B6B", lw=1.2, zorder=1)
    ax.text(1.22, 1300, "Helstrom limit\n(both states known)", fontsize=7, color="#6B6B6B", ha="left", va="center")
    ax.axhspan(6000, 30000, color="#EDEDED", lw=0, zorder=0)
    ax.axhline(4096, color="#6B6B6B", lw=0.6, ls=":", zorder=1)
    seen = set()
    for st in order:
        r = G.loc[st]
        data = st.split("|")[0].strip()
        trig = "real" if "| real" in st else "complex"
        mk, col, filled, dx = STY[(data, trig)]
        c = col if r.valid >= 3 else "#B0B0B0"
        lab = f"{data}, {trig} trigger" if ((data, trig) not in seen and r.valid >= 3) else None
        if lab:
            seen.add((data, trig))
        yb = r.best if np.isfinite(float(r.best)) else NR
        ax.scatter(u(r.F) + dx, yb, marker=mk, s=18, facecolors=c if filled else "white", edgecolors=c, linewidths=1.0, zorder=3, label=lab)
        yk = r.kt if np.isfinite(float(r.kt)) else NR
        ax.scatter(u(r.F) + dx, yk, marker="x", s=16, color=c, linewidths=1.0, zorder=3)
    ax.scatter([], [], marker="x", s=16, color="#444444", linewidths=1.0, label="known-trigger defender")
    ax.set_yscale("log", base=2)
    ax.set_yticks([1, 4, 16, 64, 256, 1024, 4096, NR])
    ax.set_yticklabels(["1", "4", "16", "64", "256", "1k", "4k", "not\nreached"])
    ax.minorticks_off()
    FT = [0.1, 0.5, 0.75, 0.9, 0.99, 0.999]
    ax.set_xticks(u(FT))
    ax.set_xticklabels([str(f) for f in FT])
    ax.set_xlim(-0.15, 3.25)
    ax.set_ylim(0.5, 30000)
    ax.set_xlabel("Trigger fidelity (mean over inputs)")
    ax.set_ylabel("Copies for AUC 0.95")
    ax.legend(loc="lower right", fontsize=7, handletextpad=0.3, borderaxespad=0.2, labelspacing=0.3)
    fig.savefig(os.path.join(out, "fig_gap.png"))
    plt.close(fig)

    # Journal version: same points; the curve is the two-state optimum at the same criterion as the points
    # (AUC 0.95): the optimal pure-state ROC reaches AUC 0.95 at overlap F^m = C2_STAR.
    from experiments.journal_audit import auc_two_pure
    from scipy import optimize as _opt
    C2_STAR = _opt.brentq(lambda c2: auc_two_pure(c2) - 0.95, 0.05, 0.95, xtol=1e-12)
    fig, ax = plt.subplots(figsize=(3.5, 2.7))
    ax.plot(u(Fs), np.log(C2_STAR) / np.log(Fs), color="#6B6B6B", lw=1.2, zorder=1)
    ax.text(1.18, 560, "two-state optimum\n(both states known)", fontsize=7, color="#6B6B6B", ha="left", va="center")
    ax.axhspan(6000, 30000, color="#EDEDED", lw=0, zorder=0)
    ax.axhline(4096, color="#6B6B6B", lw=0.6, ls=":", zorder=1)
    seen = set()
    for st in order:
        r = G.loc[st]
        data = st.split("|")[0].strip()
        trig = "real" if "| real" in st else "complex"
        mk, col, filled, dx = STY[(data, trig)]
        c = col if r.valid >= 3 else "#B0B0B0"
        lab = f"{data}, {trig} trigger" if ((data, trig) not in seen and r.valid >= 3) else None
        if lab:
            seen.add((data, trig))
        yb = r.best if np.isfinite(float(r.best)) else NR
        ax.scatter(u(r.F) + dx, yb, marker=mk, s=18, facecolors=c if filled else "white", edgecolors=c, linewidths=1.0, zorder=3, label=lab)
        yk = r.kt if np.isfinite(float(r.kt)) else NR
        ax.scatter(u(r.F) + dx, yk, marker="x", s=16, color=c, linewidths=1.0, zorder=3)
    ax.scatter([], [], marker="x", s=16, color="#444444", linewidths=1.0, label="known-trigger reference")
    ax.set_yscale("log", base=2)
    ax.set_yticks([1, 4, 16, 64, 256, 1024, 4096, NR])
    ax.set_yticklabels(["1", "4", "16", "64", "256", "1k", "4k", "not\nreached"])
    ax.minorticks_off()
    ax.set_xticks(u(FT))
    ax.set_xticklabels([str(f) for f in FT])
    ax.set_xlim(-0.15, 3.25)
    ax.set_ylim(0.25, 30000)
    ax.set_xlabel("Trigger fidelity (mean over inputs)")
    ax.set_ylabel("Copies for AUC 0.95")
    ax.legend(loc="lower right", fontsize=7, handletextpad=0.3, borderaxespad=0.2, labelspacing=0.3)
    fig.savefig(os.path.join(out, "fig_gap_auc.png"))
    plt.close(fig)


if __name__ == "__main__":
    main()
