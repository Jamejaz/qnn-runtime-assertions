"""Draw the data figures of the article and of Online Resource 1 from result files.

Article: fig2_attack_validity.pdf, fig3_effectiveness.pdf, fig4_copy_cost.pdf, fig5_readout.pdf (Figure 1 is a TikZ diagram).
Online Resource 1: figS2_monitoring.pdf, figS3_noise.pdf, figS4_all_tests.pdf (Figure S1 is a TikZ diagram).
No number is computed here that is not already in a result file: the script averages per-seed values and reads
summary tables. Ising values use the 489 held-out pairs of definite parity (experiments.article_inputs).

Inputs (paths relative to RESULTS and RUNS, set by the environment variables QSB_RESULTS and QSB_RUNS):
  RESULTS/draft60/heldout_p2_long.csv            per run, test and budget: AUC on the held-out pairs
  RESULTS/draft60/property_checks_long.csv       the same for the parity and blank-pixel checks
  RESULTS/draft60/ising_subspace_runs.csv        the same for the mirror and learned-support checks (Ising)
  RESULTS/draft60/property_checks_summary.json   per setting: copies to AUC 0.95, readout error
  RESULTS/draft60/journal3_numbers.json          copies needed, reference points per setting
  RESULTS/round2/finite_shot.json                ASR and clean accuracy with exact and sampled readout
  RESULTS/revision/fig_dose_response_data.csv    flag rates of the dose-response test
  RUNS/noise_realness.md, RUNS/noise_readout.md  realness and sign tests under noise and readout error

Usage: python make_figures.py [output_folder]
"""
import json
import os
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.transforms  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402
from scipy import optimize, stats  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent      # release root
RESULTS = Path(os.environ.get("QSB_RESULTS", ROOT / "results" / "aggregate"))
RUNS = Path(os.environ.get("QSB_RUNS", ROOT / "results" / "runs"))

MN = "MNIST | QNN1-10 | 10% dirty-label | "
IS = "Ising | QNN2-10 | 10% dirty-label | "
TRIG_MN = ["published", "full F*=0.5", "full F*=0.75", "full F*=0.9", "full F*=0.99",
           "real F*=0.5", "real F*=0.75", "real F*=0.9", "real F*=0.99"]
TRIG_IS = ["published", "full F*=0.5", "full F*=0.75", "full F*=0.9", "full F*=0.99", "full F*=0.999",
           "real F*=0.5", "real F*=0.75", "real F*=0.9", "real F*=0.99", "real F*=0.999"]
MAIN = [MN + t for t in TRIG_MN] + [IS + t for t in TRIG_IS]
BUDGETS = [16, 64, 256, 1024, 4096]

# one colour per test, used in every figure (Okabe-Ito based)
TESTS = [("subspace", "Parity / blank pixels", "#000000", "*", "-"),
         ("mirror", "Mirror", "#56B4E9", "<", "-"),
         ("support", "Learned support", "#E69F00", "h", "-"),
         ("realness", "Realness", "#D55E00", "s", "-"),
         ("sign", "Sign, shadows", "#CC79A7", "v", "-"),
         ("signx", "Sign, $X$ basis", "#7B2D5E", "P", "-"),
         ("ours", "Shadow + IF", "#0072B2", "o", "-"),
         ("QAE++ fid. (trusted)", "QAE++ fid.", "#009E73", "^", "-"),
         ("QAE++ full (trusted)", "QAE++ full ($2m$)", "#009E73", "^", "--"),
         ("readout+IF", "Readout + IF", "#6B6B6B", "D", "-")]
TCOL = {t[0]: t[2] for t in TESTS}
# one colour per trigger family, used in Figs. 4, 6 and 7
TRIG_COL = {"published": "#000000", "complex": "#E69F00", "real": "#3A8FC7"}
DATA_MK = {"MNIST": "o", "Ising": "s"}
GREY = "#6B6B6B"
SMALL, PAD, WIDTH = 8.2, 0.01, 372 / 72.27        # small lettering (pt), padding and text width (in)


def style():
    """9 pt labels, 8.2 pt legends, ticks and notes, at the text width of the article (372 pt = 5.147 in)."""
    plt.rcParams.update({"font.family": ["sans-serif"], "font.size": 9.0, "axes.labelsize": 9.0, "axes.titlesize": 9.0,
                         "legend.fontsize": SMALL, "xtick.labelsize": SMALL, "ytick.labelsize": SMALL,
                         "axes.linewidth": 0.6, "patch.linewidth": 0.6, "xtick.major.size": 3.0, "ytick.major.size": 3.0,
                         "xtick.major.width": 0.6, "ytick.major.width": 0.6, "axes.spines.top": False,
                         "axes.spines.right": False, "legend.frameon": False, "axes.titlelocation": "left",
                         "savefig.dpi": 400, "savefig.bbox": "tight", "savefig.pad_inches": PAD, "pdf.fonttype": 42,
                         "ps.fonttype": 42})


def trig_label(t):
    if t == "published":
        return "published"
    fam, f = t.split(" F*=")
    return f"{'complex' if fam == 'full' else 'real'} {f}"


def family(t):
    return "published" if t == "published" else ("complex" if t.startswith("full") else "real")


def letter(ax, s, dx=-0.02, dy=1.02):
    ax.text(dx, dy, s, transform=ax.transAxes, fontweight="bold", fontsize=9, ha="right", va="bottom")


def load():
    D = RESULTS / "draft60"
    long = pd.read_csv(D / "heldout_p2_long.csv")
    j3 = json.loads((D / "journal3_numbers.json").read_text())
    fs = json.loads((RESULTS / "round2" / "finite_shot.json").read_text())
    dose = pd.read_csv(RESULTS / "revision" / "fig_dose_response_data.csv")
    sub = pd.read_csv(D / "property_checks_long.csv")
    sub = sub.assign(det="subspace", auc=sub.AUC)[["run", "setting", "seed", "det", "budget", "auc"]]
    isr = pd.read_csv(D / "ising_subspace_runs.csv")
    isr = isr[(isr.population == "dp") & isr.check.isin(["mirror", "support"])]
    extra = pd.concat([isr.assign(det=isr.check, budget=b, auc=isr[f"AUC_{b}"])[["run", "setting", "seed", "det", "budget", "auc"]]
                       for b in BUDGETS])
    long = pd.concat([long, sub, extra], ignore_index=True)
    psum = json.loads((D / "property_checks_summary.json").read_text())["settings"]
    return long, j3, fs, dose, psum, pd.read_csv(D / "ising_subspace_runs.csv")


# ---------------------------------------------------------------- Fig. 2: attack validity
def fig_validity(j3, fs):
    M = j3["M1_heldout"]["settings"]
    rows = []
    for run, r in fs.items():
        name = run.split("/")[-1]
        data = "Ising" if name.startswith("tim_") else "MNIST"
        m = re.search(r"_(full|real)_F([0-9.]+)$", name)
        t = "published" if m is None else f"{m.group(1)} F*={m.group(2)}"
        st = (IS if data == "Ising" else MN) + t
        for sh in ("exact", "4096"):
            v = r["shots"][sh]
            rows.append(dict(data=data, trig=t, fam=family(t), F=M[st]["fid_mean"], shots=sh,
                             ASR=v["ASR"], dCA=v["dCA"], valid=bool(v["step0_valid"])))
    d = pd.DataFrame(rows)
    u = lambda F: -np.log10(1 - np.asarray(F, dtype=float))
    FT = [0.1, 0.75, 0.9, 0.99, 0.999]
    fig, axs = plt.subplots(2, 2, figsize=(WIDTH, 3.25), sharex=True)
    for i, data in enumerate(("MNIST", "Ising")):
        for j, (col, thr, lab) in enumerate((("ASR", 0.90, "Attack success rate"), ("dCA", 0.05, "Clean-accuracy drop"))):
            ax = axs[j, i]
            ax.axhline(thr, color=GREY, lw=0.7, ls=":")
            for fam in ("published", "complex", "real"):
                for sh, filled, ls in (("exact", True, "-"), ("4096", False, "--")):
                    g = d[(d.data == data) & (d.fam == fam) & (d.shots == sh)]
                    if g.empty:
                        continue
                    agg = g.groupby("F")[col].mean().sort_index()
                    c = TRIG_COL[fam]
                    dx = {"exact": -0.025, "4096": 0.025}[sh]
                    ax.scatter(u(g.F) + dx + np.random.default_rng(0).uniform(-0.012, 0.012, len(g)), g[col], s=5,
                               color=c, alpha=0.35, lw=0, zorder=2)
                    ax.plot(u(agg.index) + dx, agg.values, ls=ls, lw=1.0, color=c, marker=DATA_MK[data], ms=4,
                            mfc=c if filled else "white", mec=c, zorder=3)
            if col == "ASR":
                ax.set_ylim(min(0.55, d[col].min() - 0.03), 1.03)
            else:
                ax.set_ylim(min(-0.015, d[col].min() - 0.01), max(0.12, d[col].max() + 0.01))
            if i == 0:
                ax.set_ylabel(lab)
            ax.set_xticks(u(FT)); ax.set_xticklabels([str(f) for f in FT])
            ax.set_xlim(-0.05, 3.2)
            ax.margins(y=0.04)
            if j == 0:
                ax.set_title(data, x=0.0)
            if j == 1:
                ax.set_xlabel("Mean trigger fidelity")
    # finite-shot validity counts at 4,096 shots for the Ising settings at 0.99 and 0.999 (both trigger families)
    for F_, ytxt in ((0.99, 0.093), (0.999, 0.093)):
        g = d[(d.data == "Ising") & (d.shots == "4096") & (d.trig.str.endswith(f"F*={F_}"))]
        axs[1, 1].text(u(F_), ytxt, f"{int(g.valid.sum())}/{len(g)}\nvalid", fontsize=SMALL, ha="center", va="bottom")
    g = d[(d.data == "MNIST") & (d.shots == "exact") & (d.trig.str.endswith("F*=0.99"))]
    axs[0, 0].text(u(0.99) + 0.15, 0.70, f"{int(g.valid.sum())}/{len(g)} valid\n(exact)", fontsize=SMALL, ha="left", va="center")
    hs = [Line2D([], [], color=TRIG_COL[f], lw=1.0, marker="o", ms=4) for f in ("published", "complex", "real")]
    hs += [Line2D([], [], color=GREY, lw=1.0, ls="-", marker="o", ms=4),
           Line2D([], [], color=GREY, lw=1.0, ls="--", marker="o", ms=4, mfc="white")]
    fig.legend(hs, ["published trigger", "complex trigger", "real trigger", "exact readout", "4,096-shot readout"],
               loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.09), handlelength=1.8, columnspacing=1.0)
    fig.subplots_adjust(hspace=0.18, wspace=0.18)
    letter(axs[0, 0], "a"); letter(axs[0, 1], "b"); letter(axs[1, 0], "c"); letter(axs[1, 1], "d")
    return fig, d


# ---------------------------------------------------------------- Fig. S4: every test by name
def fig_detection(long, j3):
    L = long[long.setting.isin(MAIN)]
    cb = j3["copies_best"]
    piv = L[L.budget == 4096].groupby(["setting", "det"]).auc.mean().unstack()
    dets = [t[0] for t in TESTS]
    rows = MAIN[:len(TRIG_MN)] + [None] + MAIN[len(TRIG_MN):]          # one empty row between the two data sets
    H = np.array([[np.nan] * len(dets) if st is None else piv.loc[st, dets].values for st in rows], float)
    fig = plt.figure(figsize=(WIDTH, 6.5))
    gs = fig.add_gridspec(2, 4, height_ratios=[4.3, 1.45], hspace=0.30, wspace=0.16)
    ax = fig.add_subplot(gs[0, :])
    cmap = plt.get_cmap("cividis").copy()
    cmap.set_bad("white")
    norm = matplotlib.colors.Normalize(0.5, 1.0)
    ax.imshow(np.ma.masked_invalid(np.clip(H, 0.5, 1.0)), cmap=cmap, norm=norm, aspect="auto")
    for r in range(H.shape[0]):
        for c in range(H.shape[1]):
            v = H[r, c]
            if not np.isfinite(v):
                if rows[r] is not None:                                # the two checks that exist on Ising only
                    ax.text(c, r, "\u2013", ha="center", va="center", fontsize=SMALL, color=GREY)
                continue
            rgb = cmap(norm(min(max(v, 0.5), 1.0)))[:3]
            lum = 0.2126 * rgb[0] + 0.7152 * rgb[1] + 0.0722 * rgb[2]
            ax.text(c, r, f"{v:.2f}" if v >= 0.9995 else f"{v:.3f}".lstrip("0"), ha="center", va="center_baseline", fontsize=SMALL,
                    color="black" if lum > 0.45 else "white", fontweight="bold" if v >= 0.95 else "normal")
            if v >= 0.95:
                ax.add_patch(Rectangle((c - 0.45, r - 0.45), 0.90, 0.9, fill=False, ec="black", lw=0.9))
    labels = []
    for st in rows:
        labels.append("" if st is None else trig_label(st.split(" | ")[-1]) + ("$^{\\ddagger}$" if cb[st]["valid"] == 0 else ""))
    ax.set_yticks(range(len(rows))); ax.set_yticklabels(labels)
    for k, st in enumerate(rows):
        if st is not None and cb[st]["valid"] == 0:
            ax.get_yticklabels()[k].set_color("#6B6B6B")
    heads = ["Par./\nblank", "Mirror", "Learn.\nsupp.", "Real-\nness", "Sign\nshad.", "Sign\n$X$", "Shad.\n+ IF", "QAE\nfid.",
             "QAE\nfull", "Read.\n+ IF"]
    ax.set_xticks(range(len(dets))); ax.set_xticklabels(heads)
    ax.xaxis.tick_top(); ax.tick_params(axis="both", length=0, pad=2)
    for sp in ax.spines.values():
        sp.set_visible(False)
    for x in (2.5, 5.5):
        ax.axvline(x, color="white", lw=2.4, zorder=0.5)                 # above the cells, below the frames
    trx = matplotlib.transforms.offset_copy(ax.get_xaxis_transform(), fig=fig, y=27, units="points")
    for lo, hi, name in ((0, 2, "subspace checks"), (3, 5, "realness, sign"), (6, 9, "learned detectors")):
        ax.plot([lo - 0.4, hi + 0.4], [1, 1], transform=trx, color="black", lw=0.8, clip_on=False)
        ax.annotate(name, xy=((lo + hi) / 2, 1), xycoords=trx, xytext=(0, 2.5), textcoords="offset points", ha="center",
                    va="bottom", fontsize=9)
    lo_is = len(TRIG_MN) + 1
    for name, lo, hi in (("MNIST", 0, len(TRIG_MN) - 1), ("Ising", lo_is, len(rows) - 1)):
        ax.annotate(name, xy=(0, (lo + hi) / 2), xycoords=("axes fraction", "data"), xytext=(-78, 0),
                    textcoords="offset points", rotation=90, ha="center", va="center", fontsize=9)
        tr = matplotlib.transforms.offset_copy(ax.get_yaxis_transform(), fig=fig, x=-70 / 72, y=0, units="inches")
        ax.plot([0, 0], [lo - 0.4, hi + 0.4], transform=tr, color="black", lw=0.8, clip_on=False)
    ax.text(-0.02, 1.075, "a", transform=ax.transAxes, fontweight="bold", fontsize=9, ha="right", va="bottom")
    PANELS = [(MN + "full F*=0.9", "b", "MNIST complex 0.9"), (MN + "real F*=0.9", "c", "MNIST real 0.9"),
              (IS + "real F*=0.99", "d", "Ising real 0.99"), (IS + "real F*=0.999", "e", "Ising real 0.999")]
    first = None
    for k, (st, let, title) in enumerate(PANELS):
        r = rows.index(st)
        ax.text(len(dets) - 0.42, r, let, fontsize=SMALL, fontweight="bold", ha="left", va="center", clip_on=False)
        a = fig.add_subplot(gs[1, k], sharey=first)
        first = first or a
        for det, lab, col, mk, ls in TESTS:
            g = L[(L.setting == st) & (L.det == det)].groupby("budget").auc
            if len(g) == 0:
                continue
            m, n, sd = g.mean().reindex(BUDGETS), g.count().reindex(BUDGETS), g.std(ddof=1).reindex(BUDGETS)
            h = stats.t.ppf(0.975, n - 1) * sd / np.sqrt(n)
            xs = np.array(BUDGETS) * (2 if "full" in det else 1)
            top = det in ("subspace", "mirror", "support")
            a.fill_between(xs, np.clip(m - h, 0, 1), np.clip(m + h, 0, 1), color=col, alpha=0.10, lw=0)
            a.plot(xs, m, color=col, marker=mk, ms=4.6 if det == "subspace" else 3.4, lw=1.3 if top else 1.0,
                   ls=ls, mfc="white" if "full" in det else col, label=lab, zorder=4 if top else 2)
        a.axhline(0.95, color="black", lw=0.6, ls=":")
        a.axhline(0.5, color=GREY, lw=0.6, ls=(0, (1, 2)))
        a.set_xscale("log", base=2)
        a.set_xticks([16, 256, 4096]); a.set_xticklabels(["16", "256", "4k"])
        a.minorticks_off()
        a.set_xlim(11, 11000); a.set_ylim(0.05, 1.04)
        a.set_yticks([0.5, 0.75, 1.0])
        if k:
            plt.setp(a.get_yticklabels(), visible=False)
        else:
            a.set_ylabel("AUC")
        a.set_title(title.replace(" ", "\n", 1), x=0.0, pad=4, fontsize=SMALL)
        a.text(-0.06, 1.12, let, transform=a.transAxes, fontweight="bold", fontsize=9, ha="right", va="bottom")
    fig.supxlabel("Copies per input", y=0.045, fontsize=9)
    hs = [Line2D([], [], color=c, marker=mk, ms=4.6 if d_ == "subspace" else 3.4, lw=1.3 if d_ in ("subspace", "mirror", "support") else 1.0,
                 ls=ls, mfc="white" if "full" in d_ else c) for d_, _, c, mk, ls in TESTS]
    hs += [Line2D([], [], color="black", lw=0.6, ls=":"), Line2D([], [], color=GREY, lw=0.6, ls=(0, (1, 2)))]
    fig.legend(hs, [t[1] for t in TESTS] + ["AUC 0.95", "chance"], loc="upper center", ncol=4,
               bbox_to_anchor=(0.47, 0.03), handlelength=1.5, handletextpad=0.5, columnspacing=0.8)
    return fig, piv


# ---------------------------------------------------------------- Fig. 3: detection against the fidelity bound
BASE = ["ours", "realness", "sign", "signx", "QAE++ fid. (trusted)", "readout+IF"]     # the six baselines at an equal budget
BLACK, ORANGE, BLUE = "#000000", "#D55E00", "#0072B2"
LAB = ["none", "0.5", "0.75", "0.9", "0.99", "0.999"]

def cells(data, fam):
    F = ["0.5", "0.75", "0.9", "0.99"] + (["0.999"] if data == "Ising" else [])
    pre = MN if data == "MNIST" else IS
    out = [(LAB.index(f), pre + f"{fam} F*={f}") for f in F]
    return ([(0, pre + "published")] if fam == "full" else []) + out

def fig_effect(long, j3):
    piv = long[long.budget == 4096].groupby(["setting", "det"]).auc.mean().unstack()
    fig, axs = plt.subplots(2, 2, figsize=(WIDTH, 3.7), sharex=True, sharey=True)
    fig.subplots_adjust(hspace=0.42, wspace=0.10)
    for i, data in enumerate(("MNIST", "Ising")):
        for k, fam in enumerate(("full", "real")):
            ax = axs[i, k]; C = cells(data, fam); x = [c[0] for c in C]
            for b in BASE:
                ax.plot(x, [piv.loc[s, b] for _, s in C], color="#B9B9B9", lw=0.9, marker="o", ms=2.2, zorder=1)
            ax.plot(x, [piv.loc[s, BASE].max() for _, s in C], color=ORANGE, lw=1.6, marker="s", ms=4.2, zorder=3)
            ax.plot(x, [piv.loc[s, "subspace"] for _, s in C], color=BLACK, lw=1.6, marker="o", ms=4.2, zorder=4)
            for xx, s in C:
                if j3["copies_best"][s]["valid"] < 3:
                    ax.axvspan(xx - 0.4, xx + 0.4, color="#EFEFEF", lw=0, zorder=0)
                    ax.text(xx, 0.80, "backdoor\nnot valid", ha="center", va="center", fontsize=SMALL, color="#4D4D4D", linespacing=0.95)
            ax.axhline(0.95, color=BLACK, lw=0.6, ls=":", zorder=1)
            ax.axhline(0.5, color=GREY, lw=0.6, ls=(0, (1, 2)), zorder=1)
            ax.set_title(f"{data}, {'complex' if fam == 'full' else 'real'} trigger", fontsize=9, pad=5)
            letter(ax, "abcd"[2 * i + k], dx=-0.03, dy=1.03)
            ax.set_xticks(range(6)); ax.set_xticklabels(LAB); ax.set_xlim(-0.45, 5.45); ax.set_ylim(0.4, 1.04)
            ax.set_yticks([0.5, 0.75, 0.95])
    fig.text(0.5, 0.005, "Lower bound on mean fidelity (inputs become more similar to the right)", ha="center", va="top", fontsize=9)
    fig.text(0.055, 0.5, "Mean AUC, 4,096 copies", rotation=90, ha="right", va="center", fontsize=9)
    fig.legend([Line2D([], [], color=BLACK, marker="o", ms=4.2, lw=1.6), Line2D([], [], color=ORANGE, marker="s", ms=4.2, lw=1.6),
                Line2D([], [], color="#B9B9B9", marker="o", ms=2.2, lw=0.9)],
               ["assertion (blank pixels or parity)", "best baseline", "each baseline"], loc="lower center", bbox_to_anchor=(0.5, 0.95), ncol=3,
               fontsize=SMALL, handlelength=1.8, columnspacing=1.2)
    return fig


# ---------------------------------------------------------------- Fig. 4: copies needed
def fig_cost(j3, psum):
    cb, M = j3["copies_best"], j3["M1_heldout"]["settings"]
    NR = 16384
    fig, axs = plt.subplots(1, 2, figsize=(WIDTH, 2.75), sharey=True)
    fig.subplots_adjust(wspace=0.08)
    ser = [("best", ORANGE, "s", lambda s: cb[s]["best"]), ("assert", BLACK, "o", lambda s: psum[s]["copies_pow2_median"]),
           ("kt", BLUE, "^", lambda s: cb[s]["kt"])]
    for ax, data in zip(axs, ("MNIST", "Ising")):
        ax.axhspan(7000, 40000, color="#EFEFEF", lw=0, zorder=0)
        ref = {}
        for fam, off, fill in (("full", -0.13, True), ("real", 0.13, False)):
            C = [(x, s) for x, s in cells(data, fam) if cb[s]["valid"] >= 3]
            for x, s in C: ref.setdefault(x, []).append(M[s]["m_auc"])
            for name, col, mk, get in ser:
                y = [NR if get(s) is None else get(s) for _, s in C]
                ax.plot([x + off for x, _ in C], y, ls="", marker=mk, ms=4.6, color=col, mfc=col if fill else "white", mew=1.0, zorder=4 if name == "assert" else 3)
        for x, v in ref.items():
            ax.plot([x - 0.3, x + 0.3], [np.mean(v)] * 2, color="#7A7A7A", lw=1.8, solid_capstyle="butt", zorder=2)
        ax.set_yscale("log", base=2); ax.minorticks_off()
        ax.set_yticks([1, 4, 16, 64, 256, 1024, 4096, NR]); ax.set_yticklabels(["1", "4", "16", "64", "256", "1,024", "4,096", "not\nreached"])
        n = 4 if data == "MNIST" else 6
        ax.set_xticks(range(n)); ax.set_xticklabels(LAB[:n]); ax.set_xlim(-0.5, n - 0.5); ax.set_ylim(0.2, 40000)
        ax.set_title(data, fontsize=9, pad=5); letter(ax, "a" if data == "MNIST" else "b", dx=-0.03, dy=1.02)
    axs[0].set_ylabel("Copies needed for AUC 0.95", labelpad=9)
    fig.text(0.5, -0.03, "Lower bound on mean fidelity", ha="center", va="top", fontsize=9)
    hs = [Line2D([], [], ls="", marker="s", ms=4.6, color=ORANGE), Line2D([], [], ls="", marker="o", ms=4.6, color=BLACK),
          Line2D([], [], ls="", marker="^", ms=4.6, color=BLUE), Line2D([], [], color="#7A7A7A", lw=1.8),
          Line2D([], [], ls="", marker="o", ms=4.6, color=GREY), Line2D([], [], ls="", marker="o", ms=4.6, color=GREY, mfc="white")]
    fig.legend(hs, ["best baseline", "assertion", "tester who knows the trigger", "tester who knows both states", "complex trigger", "real trigger"],
               loc="lower center", bbox_to_anchor=(0.5, 0.97), ncol=3, fontsize=SMALL, handletextpad=0.4, columnspacing=1.2, labelspacing=0.3)
    return fig


# ---------------------------------------------------------------- Fig. S2: model-level monitoring
def fig_monitoring(dose):
    fig, axs = plt.subplots(1, 2, figsize=(WIDTH, 2.1), sharey=True)
    lab = {"published": "published", "full F*=0.9": "complex 0.9", "real F*=0.9": "real 0.9"}
    pis = sorted(dose.pi.unique())
    xpos = {p: k for k, p in enumerate(pis)}
    for ax, data in zip(axs, ("MNIST", "Ising")):
        for t in ("published", "full F*=0.9", "real F*=0.9"):
            c = TRIG_COL[family(t)]
            for kind, ls, filled in (("victim", "-", True), ("clean control", "--", False)):
                g = dose[(dose.data == data) & (dose.trigger == t) & (dose.kind == kind)].sort_values("pi")
                ax.plot([xpos[p] for p in g.pi], g.share_flagged, ls=ls, color=c, lw=1.0, marker="o", ms=3.5,
                        mfc=c if filled else "white", mec=c)
        ax.set_xticks(range(len(pis))); ax.set_xticklabels([f"{p:g}" for p in pis])
        ax.set_title(data, x=0.0)
        ax.set_ylim(-0.04, 1.04)
        ax.axvspan(-0.3, xpos[0.1] + 0.3, color="#F2F2F2", lw=0, zorder=0)
    axs[0].text(xpos[0.05], 0.55, "no victim\nflagged\n($\\pi\\leq0.1$)", fontsize=SMALL, ha="center", va="center", color="#4D4D4D")
    axs[0].set_ylabel("Share of tests\nflagging the model")
    letter(axs[0], "a", dx=-0.1); letter(axs[1], "b", dx=-0.04)
    hs = [Line2D([], [], color=TRIG_COL[family(t)], lw=1.0) for t in lab] + \
         [Line2D([], [], color=GREY, ls="-", marker="o", ms=3.5), Line2D([], [], color=GREY, ls="--", marker="o", ms=3.5, mfc="white")]
    fig.legend(hs, list(lab.values()) + ["victim model", "independent clean model"], loc="upper center", ncol=3,
               bbox_to_anchor=(0.5, 1.2), handlelength=1.8, columnspacing=1.0)
    fig.subplots_adjust(wspace=0.08)
    fig.supxlabel("Triggered share $\\pi$ of the suspect pool", y=-0.08, fontsize=9)
    return fig


# ---------------------------------------------------------------- Fig. S3: realness and sign tests under noise and readout error
def md_rows(text, header):
    sec = text.split(header, 1)[1].lstrip("\n")
    rows = []
    for l in sec.split("\n"):
        if l.startswith("|"):
            rows.append(l)
        elif rows:          # the first table under the header ends at its first non-table line
            break
    cells = [[c.strip() for c in r.strip("|").split("|")] for r in rows]
    return cells[0], [c for c in cells[2:]]


def interval(s):
    m = re.match(r"([0-9.]+) \[([0-9.]+), ([0-9.]+)\]", s)
    return float(m.group(1)), float(m.group(2)), float(m.group(3))


def fig_noise():
    nz = (RUNS / "noise_realness.md").read_text()
    hn, rn = md_rows(nz, "## 4096 copies")
    ro = (RUNS / "noise_readout.md").read_text()
    hr = [c.strip() for c in ro.split("\n")[4].strip("|").split("|")]
    rr = [[c.strip() for c in l.strip("|").split("|")] for l in ro.split("\n")[6:] if l.startswith("|")]
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.75), gridspec_kw={"wspace": 0.75})
    short = {"none": "none", "depolarizing": "depol.", "amplitude damping": "ampl. damp.", "dephasing": "dephas.",
             "readout flip": "readout flip", "coherent RZ (rad)": "coherent $R_Z$"}
    labs = [f"{short[r[0]]} {r[1]}" if r[0] != "none" else "none" for r in rn]
    y = np.arange(len(rn))[::-1]
    for k, (col, mk, name, off) in enumerate(((2, "o", "MNIST", -0.17), (3, "s", "Ising", 0.17))):
        v = np.array([interval(r[col]) for r in rn])
        a.errorbar(v[:, 0], y + off, xerr=[v[:, 0] - v[:, 1], v[:, 2] - v[:, 0]], fmt=mk, ms=3.5, color=TCOL["realness"],
                   mfc=TCOL["realness"] if k == 0 else "white", elinewidth=0.8, capsize=0, lw=0, label=f"realness, {name}")
    a.axvline(0.05, color="black", lw=0.6, ls=":")
    a.set_yticks(y); a.set_yticklabels(labs)
    a.set_xscale("log"); a.set_xlim(0.007, 1.0)
    a.set_xticks([0.01, 0.05, 0.5]); a.set_xticklabels(["0.01", "0.05", "0.5"])
    a.minorticks_off()
    a.set_xlabel("False-positive rate at $\\alpha=0.05$")
    # readout panel: three property tests, MNIST and Ising
    idx = {"Realness": (3, 4), "Sign (shadows)": (5, 6), "Sign ($X$ basis)": (7, 8)}
    tcol = {"Realness": TCOL["realness"], "Sign (shadows)": TCOL["sign"], "Sign ($X$ basis)": TCOL["signx"]}
    rl = [("none" if r[0] == "none" else f"{r[0][:4]}. {r[1]}/{r[2]}") for r in rr]
    yb = np.arange(len(rr))[::-1]
    offs = {"Realness": -0.27, "Sign (shadows)": 0.0, "Sign ($X$ basis)": 0.27}
    for name, (cm, ci) in idx.items():
        for k, (col, mk) in enumerate(((cm, "o"), (ci, "s"))):
            v = np.array([interval(r[col]) for r in rr])
            yy = yb + offs[name] + (k - 0.5) * 0.1
            b.errorbar(np.maximum(v[:, 0], 0.0015), yy, xerr=[np.maximum(v[:, 0], 0.0015) - np.maximum(v[:, 1], 0.0015),
                                                               v[:, 2] - np.maximum(v[:, 0], 0.0015)],
                       fmt=mk, ms=3.0, color=tcol[name], mfc=tcol[name] if k == 0 else "white", elinewidth=0.7, lw=0)
    b.axvline(0.05, color="black", lw=0.6, ls=":")
    b.set_yticks(yb); b.set_yticklabels(rl)
    b.set_xscale("log"); b.set_xlim(0.0012, 1.0)
    b.set_xticks([0.0015, 0.01, 0.05, 0.5]); b.set_xticklabels(["0", "0.01", "0.05", "0.5"])   # 0 drawn at a floor
    b.minorticks_off()
    b.set_xlabel("False-positive rate at $\\alpha=0.05$")
    hs = [Line2D([], [], color=tcol[n], ls="", marker="o", ms=3.5) for n in idx] + \
         [Line2D([], [], color=GREY, ls="", marker="o", ms=3.5), Line2D([], [], color=GREY, ls="", marker="s", ms=3.5, mfc="white")]
    fig.legend(hs, list(idx) + ["MNIST (filled)", "Ising (open)"], loc="upper center", ncol=3,
               bbox_to_anchor=(0.5, 1.13), handletextpad=0.2, columnspacing=1.0)
    a.text(-0.62, 1.02, "a", transform=a.transAxes, fontweight="bold", fontsize=9, ha="left", va="bottom")
    b.text(-0.62, 1.02, "b", transform=b.transAxes, fontweight="bold", fontsize=9, ha="left", va="bottom")
    a.set_title("Channel noise", x=0.0)
    b.set_title("Readout error $a/b$", x=0.0)
    return fig, rn, rr


# ---------------------------------------------------------------- Fig. 5: subspace checks under readout error
def fig_noise_effect(psum, isr):
    fig, (a, b) = plt.subplots(1, 2, figsize=(WIDTH, 2.55), gridspec_kw=dict(width_ratios=[1, 1.35]))
    fig.subplots_adjust(wspace=0.36)
    g = isr[(isr.population == "dp") & (isr.check == "parity")].groupby("setting").p_triggered.mean()
    e = np.linspace(0, 0.03, 200); q = (1 - (1 - 2 * e) ** 8) / 2
    odd = lambda p: q + p * (1 - 2 * q)                        # an odd copy stays odd unless the flips change the parity
    p9, p99 = g[IS + "real F*=0.9"], g[IS + "real F*=0.99"]
    a.plot(100 * e, 100 * odd(p9), color=ORANGE, lw=1.6, label="triggered, 0.9")
    a.plot(100 * e, 100 * odd(p99), color=ORANGE, lw=1.4, ls=(0, (4, 1.5)), label="triggered, 0.99")
    a.plot(100 * e, 100 * q, color=BLACK, lw=1.6, label="clean")
    a.legend(loc="upper left", bbox_to_anchor=(0.0, 1.04), handlelength=1.8, borderaxespad=0.1, labelspacing=0.2)
    a.set_xticks([0, 1, 2, 3]); a.set_xlim(0, 3.05); a.set_ylim(0, 38); a.set_yticks([0, 10, 20, 30])
    a.set_xlabel("Readout error per qubit (%)"); a.set_ylabel("Copies with an odd count (%)")
    letter(a, "a", dx=-0.12)
    es = [0.0, 0.005, 0.01, 0.03]; xs = np.arange(4)
    arch = lambda st: [psum[st]["AUC"]["4096"]["mean"]] + [psum[st]["readout_error"][f"symmetric a={x} b={x}"]["AUC_4096"] for x in es[1:]]
    iso = isr[(isr.population == "dp") & (isr.check == "mirror")]
    mir = lambda st: [iso[iso.setting == st].AUC_4096.mean()] + [iso[iso.setting == st][f"RO_{x}_AUC_4096"].mean() for x in es[1:]]
    out = {}
    for name, col, mk, ls, get, tm in (("blank pixels, 0.9", BLUE, "D", "-", arch, MN + "{} F*=0.9"), ("mirror, 0.99", "#8A5A83", "<", "-", mir, IS + "{} F*=0.99"),
                                       ("parity, 0.99", BLACK, "o", "-", arch, IS + "{} F*=0.99"), ("parity, 0.999", BLACK, "o", "--", arch, IS + "{} F*=0.999")):
        for fam, off in (("full", -0.05), ("real", 0.05)):
            v = get(tm.format(fam)); out[name, fam] = v
            b.plot(xs + off, v, color=col, marker=mk, ms=4, lw=1.1, ls=ls, mfc=col if fam == "full" else "white", zorder=3)
    for name, y, col in (("blank pixels, 0.9", 0.885, BLUE), ("mirror, 0.99", 0.80, "#8A5A83"), ("parity, 0.99", 0.735, BLACK), ("parity, 0.999", 0.527, BLACK)):
        b.text(3.18, y, name, fontsize=SMALL, color=col, va="center", ha="left")
    b.axhline(0.95, color=BLACK, lw=0.6, ls=":", xmax=0.66); b.axhline(0.5, color=GREY, lw=0.6, ls=(0, (1, 2)), xmax=0.66)
    b.set_xticks(xs); b.set_xticklabels(["0", "0.5", "1", "3"]); b.set_xlim(-0.2, 5.0); b.set_ylim(0.46, 1.03); b.set_yticks([0.5, 0.75, 0.95])
    b.spines["bottom"].set_bounds(-0.2, 3.2); b.set_xlabel("Readout error per qubit (%)"); b.xaxis.set_label_coords(0.33, -0.16)
    b.set_ylabel("Mean AUC, 4,096 copies"); letter(b, "b", dx=-0.09)
    b.legend([Line2D([], [], color=GREY, marker="o", ms=4, lw=0), Line2D([], [], color=GREY, marker="o", ms=4, lw=0, mfc="white")],
             ["complex trigger", "real trigger"], loc="lower left", bbox_to_anchor=(0.0, 0.98), ncol=2, handletextpad=0.1, columnspacing=0.8, borderaxespad=0.1)
    return fig, out


def fit(fig, target=WIDTH - 2 * PAD, tol=0.004):
    """Resize the figure so that its saved width (tight bounding box plus padding) equals the text width: the file is
    then included at its natural size and the lettering keeps its size."""
    for _ in range(14):
        fig.canvas.draw()
        bb = fig.get_tightbbox(fig.canvas.get_renderer())
        w, h = fig.get_size_inches()
        if abs(bb.width - target) < tol:
            break
        fig.set_size_inches(w - (bb.width - target), h)
    return fig


def build_all():
    long, j3, fs, dose, psum, isr = load()
    figs = {}
    figs["fig2_attack_validity.pdf"], d4 = fig_validity(j3, fs)
    figs["fig3_effectiveness.pdf"] = fig_effect(long, j3)
    figs["fig4_copy_cost.pdf"] = fig_cost(j3, psum)
    figs["fig5_readout.pdf"], ro = fig_noise_effect(psum, isr)
    figs["figS4_all_tests.pdf"], piv = fig_detection(long, j3)
    figs["figS2_monitoring.pdf"] = fig_monitoring(dose)
    figs["figS3_noise.pdf"] = fig_noise()[0]
    return figs, dict(attack=d4, detect4096=piv, readout=ro)


def main(out="."):
    style()
    figs, _ = build_all()
    Path(out).mkdir(parents=True, exist_ok=True)
    for name, f in figs.items():
        fit(f)
        f.savefig(Path(out) / name, metadata={"CreationDate": None})   # no timestamp: byte-reproducible PDFs
        plt.close(f)
        print("wrote", Path(out) / name)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
