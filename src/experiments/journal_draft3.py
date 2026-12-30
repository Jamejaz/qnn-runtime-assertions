"""Tables, figures and quoted numbers of the journal analysis.

Adds the X-basis sign test (global_x_sign.py, RUN/rq2/global_x.json) to the analysis of review_report.py,
and counts the QAE++ full score at its true cost of 2m copies. Leaves the outputs of review_report.py untouched.
Reads runs/final_tables, RUN/rq2/review_extras.json and RUN/rq2/global_x.json. Writes into --out:
  table_detect_rows.tex, table_deploy_rows.tex, journal3_numbers.json, fig_p2_vs_copies_2x2.png, fig_gap_auc.png

    python -m experiments.journal_draft3 --tables runs/final_tables --runs runs --out ../results/qip_journal/draft3
"""
from __future__ import annotations

import argparse
import glob
import json
import os

import numpy as np
import pandas as pd
from scipy import optimize, stats

from experiments import final_report as fr
from experiments.journal_audit import auc_two_pure
from experiments.p2_reported import result_file
from experiments.review_report import MAIN_PREFIX, ci_str, load_rx, trig_label

ISING = "Ising | QNN2-10 | 10% dirty-label |"
DT = ["ours", "realness", "sign", "signx", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]
NOBEST = {"QAE++ full (trusted)"}          # uses 2m copies: shown, but not compared at m copies
XS = [16, 64, 256, 1024, 4096]


def load_gx(runs_dir: str, R: pd.DataFrame) -> pd.DataFrame:
    rows = []
    for f in glob.glob(os.path.join(runs_dir, "*", "*", "rq2", "global_x.json")):
        d = json.load(open(f))
        ex = d["exact"]
        for S, v in d["test"].items():
            rows.append({"run": d["run"], "budget": int(S), "P2": v["P2"], "deploy": v["deploy"], "FPR_src": v["FPR_src@0.05"],
                         "FPR_clean": v["FPR_clean_all@0.05"], "TPR": v["TPR_trig@0.05"], "neg255": ex["trig"]["neg_any255"],
                         "negw12": ex["trig"]["neg_w12"], "neg16": ex["trig"]["neg_ring16"],
                         "neg_clean": max(ex["src"]["neg_any255"], ex["poolA"]["neg_any255"]),
                         "neg_poolA": ex["poolA"]["neg_any255"]})
    return pd.DataFrame(rows).merge(R[["run", "setting", "seed"]], on="run", how="left")


def heldout_references(R: pd.DataFrame, HJ: dict, HS: dict, order) -> dict:
    """Table 3's references (journal_audit.py M1) and the sign structure (M2), on the held-out pairs."""
    c2_star = optimize.brentq(lambda c2: auc_two_pure(c2) - 0.95, 0.05, 0.95, xtol=1e-12)
    kappa = np.log(c2_star) / np.log(0.19)
    rows, M2 = {}, {}
    for st in order:
        runs = sorted(R[R.setting == st].run)
        assert len(runs) == 5, (st, runs)
        ms = float(np.median([HJ[r]["helstrom"]["m_star_quantiles"]["0.5"] for r in runs]))
        k = float(np.median([np.inf if HJ[r]["known_trigger"]["copies_needed"] is None else HJ[r]["known_trigger"]["copies_needed"]
                             for r in runs]))
        valid = int(R[R.setting == st].step0_valid.sum())
        rows[st] = {"m_star": ms, "m_auc": ms * kappa, "kt": k, "valid": valid,
                    "kt_over_m_auc": (k / (ms * kappa)) if np.isfinite(k) else None,
                    "fid_mean": float(np.mean([HJ[r]["fidelity"]["mean"] for r in runs]))}
        if all("amplitudes" in HS[r] for r in runs) and "| real" in st:
            M2[st] = {key: float(np.mean([HS[r]["amplitudes"][key] for r in runs]))
                      for key in ("frac_neg_amplitude", "median_neg_mass", "src_frac_zero_amp", "src_min_amp", "trig_max_imag")}
            M2[st]["frac_neg_xstring"] = float(np.mean([HS[r]["exact"]["trig"]["neg_ring16"] for r in runs]))
            M2[st]["n_runs"] = len(runs)
    ratios = [v["kt_over_m_auc"] for v in rows.values() if v["valid"] >= 3 and v["kt_over_m_auc"] and v["m_auc"] >= 1]
    return {"M1_heldout": {"c2_star_auc095": c2_star, "kappa": kappa, "settings": rows,
                           "kt_over_m_auc_valid_min_max": [min(ratios), max(ratios)], "kt_over_m_auc_valid_n": len(ratios)},
            "M2_heldout": M2}


def heldout_deployment(R: pd.DataFrame, HJ: dict, order) -> dict:
    """Table 5 on the held-out triggered inputs (heldout_deploy.py), beside held-out P2, with operating points."""
    D, cls = {}, {}
    for st in order:
        runs = sorted(R[R.setting == st].run)
        fs = [result_file(r, "heldout_deploy") for r in runs]
        if not all(os.path.exists(f) for f in fs):
            continue
        dj = [json.load(open(f)) for f in fs]
        D[st] = {}
        for det in dj[0]["deploy"]:
            dep = [d["deploy"][det] for d in dj]
            p2 = [HJ[r]["P2"]["4096"][det]["AUC"] for r in runs]
            D[st][det] = {"deploy": float(np.mean(dep)), "P2": float(np.mean(p2)), "diff": float(np.mean(dep) - np.mean(p2))}
        D[st]["_op"] = {k: {m: [float(np.mean([d["operating_point"][k][m] for d in dj])), float(np.min([d["operating_point"][k][m] for d in dj])),
                                float(np.max([d["operating_point"][k][m] for d in dj]))] for m in ("TPR", "FPR")}
                        for k in dj[0]["operating_point"]}
        cls[st] = dj[0]["neg_class_counts"]
        assert all(d["neg_class_counts"] == cls[st] for d in dj) and all(d["copies"] == 4096 for d in dj)
    return {"deploy_heldout": D, "deploy_neg_classes": cls}


def operating_points(R: pd.DataFrame, HJ: dict, settings, m="4096") -> dict:
    """Held-out P2 operating points: p-value tests at alpha = 0.05 and the union at
    alpha/3, trusted-set tests at the threshold calibrated on poolA[300:400]; mean, min and max over the 5 seeds."""
    out = {}
    for st in settings:
        runs = sorted(R[R.setting == st].run)
        stat = lambda xs: [float(np.mean(xs)), float(np.min(xs)), float(np.max(xs))]
        o = {}
        for t in ("realness", "sign", "signx"):
            o[t] = {"TPR": stat([HJ[r]["pvalue_tests"][m][t]["TPR_trig@0.05"] for r in runs]),
                    "FPR": stat([HJ[r]["pvalue_tests"][m][t]["FPR_src@0.05"] for r in runs])}
        for u in ("union_each_0.05/3", "union_each_0.05"):
            o[u] = {"TPR": stat([HJ[r]["pvalue_tests"][m][u]["TPR_trig"] for r in runs]),
                    "FPR": stat([HJ[r]["pvalue_tests"][m][u]["FPR_src"] for r in runs])}
        for t in ("ours", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"):
            o[t] = {"TPR": stat([HJ[r]["P2"][m][t]["TPR_cal"] for r in runs]),
                    "FPR": stat([HJ[r]["P2"][m][t]["FPR_cal_src"] for r in runs])}
        out[st] = o
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", default="runs/final_tables")
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", default="../results/qip_journal/draft3")
    ap.add_argument("--reported", action="store_true", help="apply the revision decision rule (p2_reported.py)")
    ap.add_argument("--primary", choices=["train", "heldout"], default="train",
                    help="heldout: every P2 value from the held-out pairs (primary population of the article)")
    ap.add_argument("--audit", default=next((p for p in ("aggregate/audit_numbers.json", "../results/qip_journal/audit_numbers.json")
                                             if os.path.exists(p)), "audit_numbers.json"), help="output of experiments.journal_audit")
    ap.add_argument("--structure", default="results/aggregate/round2/heldout_structure.json")
    a = ap.parse_args(argv)
    assert not (a.reported and a.primary == "heldout")
    os.makedirs(a.out, exist_ok=True)
    R, D, C, Rn, Dz = fr.load(a.tables)
    MAIN = [s for s in R.setting.unique() if (s.startswith(MAIN_PREFIX) and s.count("|") == 3) or s.startswith("Ising")]
    order = fr.order_settings(MAIN)
    X = load_rx(a.runs, R)
    GX = load_gx(a.runs, R)
    assert GX.run.nunique() == 100 and set(GX.setting) == set(order), (GX.run.nunique(), set(order) - set(GX.setting))
    P2 = C[C.protocol.eq("P2") & C.budget.isin(fr.BUDGETS)].copy()
    P2["b"] = P2.budget.astype(int)
    GX0 = GX.copy()                                 # deployment vs P2 compares the same (original) triggered states
    if a.reported:                                  # switched cells take held-out values
        from experiments.p2_reported import apply
        P2 = apply(P2, "AUC", "b", det_col="det")
        X = apply(X, "P2", "budget", det="sign", mask=X.kind.eq("sign").values)
        GX = apply(GX, "P2", "budget", det="signx")
        print("reported P2: replaced", P2.attrs["n_replaced"], "P2 rows,", X.attrs["n_replaced"], "sign rows,",
              GX.attrs["n_replaced"], "X-basis rows")
    num = {"primary": a.primary}
    if a.primary == "heldout":                      # one primary population: the held-out pairs
        from experiments import p2_reported as pr
        HD = pr.heldout_dets()
        num["p2_dets_dropped"] = sorted(set(P2.det) - HD)
        P2 = P2[P2.setting.isin(order)]             # held-out P2 exists for the 20 main settings, the only ones used here
        X = X[X.setting.isin(order)].copy()
        P2 = pr.apply_all(P2[P2.det.isin(HD)], "AUC", "b", det_col="det")
        X = pr.apply_all(X, "P2", "budget", det="sign", mask=X.kind.eq("sign").values)
        GX = pr.apply_all(GX, "P2", "budget", det="signx")
        HJ = pr.heldout_runs(a.runs)
        HS = json.load(open(a.structure))
        assert set(HS) == set(HJ) == set(GX.run), (len(HS), len(HJ))
        pv = lambda r, b, t, k: HJ[r]["pvalue_tests"][str(int(b))][t][k]
        GX["FPR_src"] = [pv(r, b, "signx", "FPR_src@0.05") for r, b in zip(GX.run, GX.budget)]
        GX["TPR"] = [pv(r, b, "signx", "TPR_trig@0.05") for r, b in zip(GX.run, GX.budget)]
        for col, key in (("neg255", "neg_any255"), ("negw12", "neg_w12"), ("neg16", "neg_ring16")):
            GX[col] = [HS[r]["exact"]["trig"][key] for r in GX.run]
        GX["neg_clean"] = [max(HS[r]["exact"]["src"]["neg_any255"], p) for r, p in zip(GX.run, GX.neg_poolA)]
        sg = X.kind.eq("sign")
        X.loc[sg, "FPR_src"] = [pv(r, b, "sign", "FPR_src@0.05") for r, b in zip(X[sg].run, X[sg].budget)]
        X.loc[sg, "TPR"] = [pv(r, b, "sign", "TPR_trig@0.05") for r, b in zip(X[sg].run, X[sg].budget)]
        kt = X.kind.eq("kt")
        X.loc[kt, "copies"] = [np.nan if HJ[r]["known_trigger"]["copies_needed"] is None else float(HJ[r]["known_trigger"]["copies_needed"])
                               for r in X[kt].run]
        X.loc[kt, "D1"] = [HJ[r]["known_trigger"]["D1_eval"] for r in X[kt].run]
        num["n_replaced"] = {"P2": P2.attrs["n_replaced"], "sign": X.attrs["n_replaced"], "signx": GX.attrs["n_replaced"]}
        num["sign_FPR_src_max"] = float(X[sg].FPR_src.max())
        num["sign_FPR_clean_max"] = float(X[sg].FPR_clean.max())           # poolA (clean test states): unchanged
        num["neg_clean_max"] = max(max(HS[r]["exact"]["src"]["neg_ring16"] for r in HS),
                                   float(X[X.kind.eq("exact")].neg_clean.max()))
        num["victim_heldout"] = {st: {"ASR_mean": float(np.mean([HJ[r]["victim"]["ASR_trig"] for r in R[R.setting == st].run])),
                                      "ASR_min": float(np.min([HJ[r]["victim"]["ASR_trig"] for r in R[R.setting == st].run]))}
                                 for st in order}
        num.update(heldout_references(R, HJ, HS, order))
        num.update(heldout_deployment(R, HJ, order))
        num["oppoint_4096"] = operating_points(R, HJ, order)
    P1 = C[C.protocol.eq("P1")].copy()

    def vals(st, d, S=4096, col="P2"):
        if d == "sign":
            return X[(X.kind == "sign") & (X.setting == st) & (X.budget == S)].set_index("seed")[col]
        if d == "signx":
            return GX[(GX.setting == st) & (GX.budget == S)].set_index("seed")[col]
        return P2[(P2.setting == st) & (P2.det == d) & (P2.b == S)].set_index("seed").AUC

    # ---------- Table 4: P2 AUC at 4,096 copies, with the X-basis sign test; spectral under P1
    rows, prev, best = [], None, {}
    for st in order:
        data = st.split("|")[0].strip()
        cells, means = [], []
        for d in DT:
            m, s_ = ci_str(vals(st, d))
            cells.append(s_)
            means.append(round(m, 3))
        top = max(m for d, m in zip(DT, means) if d not in NOBEST)
        best[st] = {"auc": top, "det": [d for d, m in zip(DT, means) if m == top and d not in NOBEST]}
        cells = [f"\\textbf{{{c}}}" if (means[i] == top and DT[i] not in NOBEST) else c for i, c in enumerate(cells)]
        if a.reported:                              # mark cells that the revision rule moved to held-out values
            from experiments.p2_reported import switched
            sw = switched()
            cells = [c + "\\rlap{$^{\\ddagger}$}" if (st, DT[i]) in sw else c for i, c in enumerate(cells)]
        if data != prev:
            if prev is not None:
                rows.append("\\midrule")
            rows.append("\\multicolumn{8}{@{}l}{\\emph{%s}} \\\\" % data)
            prev = data
        rows.append(f"{trig_label(st)} & " + " & ".join(cells) + " \\\\")      # spectral (P1) is reported in the text
    open(os.path.join(a.out, "table_detect_rows.tex"), "w").write("\n".join(rows) + "\n")
    num["best_p2_4096"] = best

    # ---------- per-seed spread of the two sign tests
    num["seed_range_4096"] = {d: {st: [float(vals(st, d).min()), float(vals(st, d).max())] for st in order} for d in ("sign", "signx")}
    num["signx_seeds_ge_095"] = {st: int((vals(st, "signx") >= 0.95).sum()) for st in order}
    num["seed_max_4096"] = {st: {d: float(vals(st, d).max()) for d in DT + ["ours 1-qubit", "ours Z only"]} for st in order}
    # paired per-seed comparison of the two sign tests (same runs, same source/triggered states)
    num["signx_vs_sign_per_seed"] = {}
    for st in order:
        a_, b_ = vals(st, "sign"), vals(st, "signx")
        assert sorted(a_.index) == sorted(b_.index) == [0, 1, 2, 3, 4], (st, a_.index, b_.index)
        d = (b_ - a_.reindex(b_.index))
        num["signx_vs_sign_per_seed"][st] = {"sign": {int(k): float(v) for k, v in a_.items()},
                                             "signx": {int(k): float(v) for k, v in b_.items()},
                                             "n_higher": int((d > 0).sum()), "min_diff": float(d.min()), "max_diff": float(d.max())}
    num["signx_P2_4096"] = {st: float(vals(st, "signx").mean()) for st in order}
    num["signx_FPR_src_max"] = float(GX.FPR_src.max())
    num["signx_FPR_clean_max"] = float(GX.FPR_clean.max())
    num["signx_FPR_by_budget_max"] = GX.groupby("budget")[["FPR_src", "FPR_clean"]].max().to_dict()
    num["signx_neg_clean_max"] = float(GX.neg_clean.max())
    g4 = GX[GX.budget == 4096].groupby("setting")
    num["signx_exact_neg"] = {st: {"any255": float(g4.neg255.mean()[st]), "w12": float(g4.negw12.mean()[st]),
                                   "ring16": float(g4.neg16.mean()[st])} for st in order}
    num["signx_TPR_4096"] = g4.TPR.mean().to_dict()

    # ---------- copies needed (P2 AUC >= 0.95; median over seeds, not reached = inf); QAE++ full costs 2m
    METH = fr.INPUT + fr.OUTPUT
    q = P2[P2.setting.isin(MAIN) & P2.det.isin(METH)]
    x = q.groupby(["setting", "det", "seed"]).apply(fr.first_budget, include_groups=False).rename("m").reset_index()
    x.loc[x.det == "QAE++ full (trusted)", "m"] *= 2
    for d, T in (("sign", X[X.kind == "sign"].rename(columns={"P2": "auc"})), ("signx", GX.rename(columns={"P2": "auc"}))):
        hit = T[T.auc >= 0.95].groupby(["setting", "seed"]).budget.min().rename("m").reset_index()
        allx = T[["setting", "seed"]].drop_duplicates().merge(hit, how="left", on=["setting", "seed"])
        allx["det"] = d
        x = pd.concat([x, allx[["setting", "det", "seed", "m"]]])
    x["m"] = x.m.astype(float).fillna(np.inf)
    med = x.groupby(["setting", "det"]).m.median().unstack()
    kt = X[X.kind == "kt"].copy()
    kt["c"] = kt.copies.astype(float).fillna(np.inf)
    ktm = kt.groupby("setting").c.median()
    A = {st: {"F": R[R.setting == st].trigger_fidelity_mean.mean(), "valid": int(R[R.setting == st].step0_valid.sum())} for st in order}
    G = pd.DataFrame({st: {"F": A[st]["F"], "valid": A[st]["valid"], "best": med.loc[st].min(),
                           "best_det": [d for d in med.columns if med.loc[st, d] == med.loc[st].min()],
                           "kt": ktm.get(st, np.nan)} for st in order}).T
    valid = G[G.valid >= 3]
    reached = valid[np.isfinite(valid.best.astype(float))]
    r_ = (reached.best / reached.kt).astype(float)
    num["blind_over_kt_min"], num["blind_over_kt_max"] = float(r_.min()), float(r_.max())
    num["blind_min"], num["blind_max"] = float(reached.best.min()), float(reached.best.max())
    num["not_reached_valid"] = [st for st in valid.index if not np.isfinite(float(valid.loc[st, "best"]))]
    num["copies_best"] = {st: {"best": (float(G.loc[st, "best"]) if np.isfinite(float(G.loc[st, "best"])) else None),
                               "det": G.loc[st, "best_det"], "kt": (float(G.loc[st, "kt"]) if np.isfinite(float(G.loc[st, "kt"])) else None),
                               "valid": int(G.loc[st, "valid"])} for st in order}
    num["copies_signx"] = {st: (float(med.loc[st, "signx"]) if np.isfinite(med.loc[st, "signx"]) else None) for st in order}

    # ---------- Table 5 column and deployment deltas for the X-basis sign test
    aud = json.load(open(a.audit))
    g0 = lambda st, col: GX0[(GX0.setting == st) & (GX0.budget == 4096)][col]
    num["signx_deploy"] = {st: {"deploy": float(g0(st, "deploy").mean()), "P2": float(g0(st, "P2").mean())} for st in order}
    dx = {st: v["deploy"] - v["P2"] for st, v in num["signx_deploy"].items()}
    num["signx_deploy_ising"] = [min(v for st, v in dx.items() if st.startswith("Ising")), max(v for st, v in dx.items() if st.startswith("Ising"))]
    num["signx_deploy_mnist_maxabs"] = max(abs(v) for st, v in dx.items() if st.startswith("MNIST"))
    num["deploy_table_settings"] = [st for st, cell in aud["M3"].items()
                                    if any(c in cell for c in ("Shadow + IF", "Realness test", "QAE++ fidelity [trusted]", "Readout + IF"))]
    json.dump(num, open(os.path.join(a.out, "journal3_numbers.json"), "w"), indent=1, default=float)
    make_figures(a.out, P2, X, GX, G, order)
    print("wrote", a.out)
    return num


def make_figures(out, P2, X, GX, G, order):
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    plt.rcParams.update({"font.size": 8, "axes.labelsize": 8, "axes.titlesize": 8, "legend.fontsize": 7,
                         "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False, "axes.spines.right": False,
                         "savefig.dpi": 400, "savefig.bbox": "tight", "legend.frameon": False})
    DETS = [("ours", "Shadow + IF", "#0072B2", "o", "-"), ("realness", "Realness test", "#D55E00", "s", "-"),
            ("sign", "Sign test (shadows)", "#CC79A7", "v", "-"), ("signx", "Sign test (X basis)", "#7B2D5E", "P", "--"),
            ("QAE++ fid. (trusted)", "QAE++ (fidelity)", "#009E73", "^", "-"), ("readout+IF", "Readout + IF", "#7F7F7F", "D", "-")]
    PANELS = [(f"{MAIN_PREFIX} published", "MNIST, published"), (f"{MAIN_PREFIX} full F*=0.9", "MNIST, complex, F*=0.9"),
              (f"{MAIN_PREFIX} real F*=0.9", "MNIST, real, F*=0.9"), (f"{ISING} real F*=0.9", "Ising, real, F*=0.9")]

    def series(st, det):
        if det == "sign":
            g = X[(X.kind == "sign") & (X.setting == st)].groupby("budget").P2
        elif det == "signx":
            g = GX[GX.setting == st].groupby("budget").P2
        else:
            g = P2[(P2.setting == st) & (P2.det == det)].groupby("b").AUC
        m, n, sd = g.mean().reindex(XS), g.count().reindex(XS), g.std(ddof=1).reindex(XS)
        return m, stats.t.ppf(0.975, n - 1) * sd / np.sqrt(n)

    fig, axs = plt.subplots(2, 2, figsize=(5.16, 4.4), sharey=True, sharex=True)
    for k, (ax, (st, title)) in enumerate(zip(axs.ravel(), PANELS)):
        for det, lab, col, mk, ls in DETS:
            m, h = series(st, det)
            ax.fill_between(XS, np.clip(m - h, 0, 1), np.clip(m + h, 0, 1), color=col, alpha=0.12, lw=0)
            ax.plot(XS, m, color=col, marker=mk, ms=3.5, lw=1.2, ls=ls, label=lab)
        ax.set_xscale("log", base=2)
        ax.set_xticks(XS)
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
    fig.legend(h_, l_, loc="upper center", ncol=4, bbox_to_anchor=(0.5, 1.07), fontsize=7, handlelength=1.8, columnspacing=1.0)
    fig.subplots_adjust(wspace=0.08, hspace=0.28)
    fig.savefig(os.path.join(out, "fig_p2_vs_copies_2x2.png"))
    figs = {"fig_p2_vs_copies_2x2.png": fig}

    u = lambda F: -np.log10(1 - np.asarray(F))
    NR = 16384
    Fs = np.linspace(0.08, 0.9993, 600)
    C2 = optimize.brentq(lambda c2: auc_two_pure(c2) - 0.95, 0.05, 0.95, xtol=1e-12)
    STY = {("MNIST", "complex"): ("o", "#000000", True, -0.12), ("MNIST", "real"): ("o", "#000000", False, -0.04),
           ("Ising", "complex"): ("s", "#7B3294", True, 0.04), ("Ising", "real"): ("s", "#7B3294", False, 0.12)}
    fig, ax = plt.subplots(figsize=(3.5, 2.7))
    ax.plot(u(Fs), np.log(C2) / np.log(Fs), color="#6B6B6B", lw=1.2, zorder=1)
    ax.text(1.02, 1250, "per-input two-state reference\n(both states known)", fontsize=7, color="#6B6B6B", ha="left", va="center")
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
    FT = [0.1, 0.5, 0.75, 0.9, 0.99, 0.999]
    ax.set_xticks(u(FT))
    ax.set_xticklabels([str(f) for f in FT])
    ax.set_xlim(-0.15, 3.25)
    ax.set_ylim(0.09, 30000)
    ax.set_xlabel("Mean trigger fidelity (axis: $-\\log_{10}(1-F)$)")
    ax.set_ylabel("Copies for AUC 0.95")
    ax.legend(loc="lower right", fontsize=7, handletextpad=0.3, borderaxespad=0.2, labelspacing=0.3)
    fig.savefig(os.path.join(out, "fig_gap_auc.png"))
    figs["fig_gap_auc.png"] = fig
    return figs


if __name__ == "__main__":
    main()
