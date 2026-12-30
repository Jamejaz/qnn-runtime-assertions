"""Compute every table row and reported value of the article and of Online Resource 1 from the archived result files.

Writes tables/values.txt (one entry per value or block of table rows), which tables/tables_to_csv.py turns into the CSV
tables. The assertions stop the script if a reported value no longer follows from the results. Ising results use the 489
held-out pairs whose clean source has definite parity (experiments.article_inputs); MNIST results use all 1,000 pairs.

Sources:
  final_tables/runs.csv, attack_details.json, finite_shot.json       attack validity (Table 3, Fig. 2, Table S3)
  draft60/                                                           experiments.article_inputs: held-out AUCs, copies,
                                                                     operating points, subspace checks, attackers
  RUN/rq2/heldout.json (MNIST), heldout_dp.json (Ising)              experiments.heldout_p2, experiments.ising_rescore
  RUN/rq2/heldout_deploy.json (MNIST), heldout_deploy_dp.json        experiments.heldout_deploy, experiments.ising_rescore
  revision/, draft33_orig/                                           training pairs and all 500 Ising pairs (Table S7)
  round2/, round3/, draft5/, draft51/, draft52/                      sensitivity runs, QAE++ latent size, parity
                                                                     populations, dose-response analyses
  noise_readout.json, noise_realness.md                              realness and sign tests under noise
"""
import glob as _glob
import json
import re
from pathlib import Path

import numpy as np
import pandas as _pd
from scipy import stats

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent                 # package root
RUNS = ROOT / "results" / "runs"
RES = ROOT / "results" / "aggregate"
D60 = RES / "draft60"             # experiments.article_inputs: Ising values on the 489 pairs of definite parity
J3 = D60
J3O = RES / "draft33_orig"         # journal_draft3.py (training pairs)
R2 = RES / "round2"

aud = json.loads((ROOT / "results" / "aggregate" / "audit_numbers.json").read_text())
j3 = json.loads((J3 / "journal3_numbers.json").read_text())
assert j3["primary"] == "heldout"
ro = json.loads((RUNS / "noise_readout.json").read_text())
adet = json.loads((RES / "revision" / "attack_details.json").read_text())
raud = json.loads((RES / "revision_audit.json").read_text())
hsum = json.loads((D60 / "heldout_summary.json").read_text())
hsum_all = json.loads((RES / "revision" / "heldout_summary.json").read_text())        # all 500 Ising pairs (Table S7)
assert hsum["runs_done"] == 100
hsum33 = json.loads((RES / "revision" / "heldout_summary_draft33.json").read_text())   # QAE++ k of RQ2 (same models
assert hsum33["runs_done"] == 100                                                     # as the training pairs)
R3 = RES / "round3"
QKR = json.loads((R3 / "qae_k_reselect.json").read_text())
QKE = json.loads((R3 / "qae_k_effect.json").read_text())
H = _pd.read_csv(D60 / "heldout_p2_long.csv")
FS = json.loads((R2 / "finite_shot.json").read_text())
QK = json.loads((R2 / "qae_k_overlap.json").read_text())
Rruns = _pd.read_csv(RUNS / "final_tables" / "runs.csv")
M1, M2 = aud["M1"], aud["M2"]                      # training pairs
M1h, M2h = j3["M1_heldout"], j3["M2_heldout"]      # held-out pairs (reported)
M, I = "MNIST | QNN1-10 | 10% dirty-label | ", "Ising | QNN2-10 | 10% dirty-label | "
ORDER = list(M1["settings"])
assert ORDER == list(M1h["settings"]) and len(ORDER) == 20
runs_of = lambda st: sorted(Rruns[Rruns.setting == st].run)
hl = {}
MAIN_RUN = re.compile(r"/(qnn1|tim_qnn2)_d10_p10_s\d(_(full|real)_F0\.\d+)?/rq2/")   # = p2_reported.is_main_run
for f in _glob.glob(str(RUNS / "*" / "*" / "rq2" / "heldout.json")):
    if MAIN_RUN.search(f):
        d = json.loads(Path(f.replace("heldout.json", "heldout_dp.json") if "/tim_" in f else f).read_text())
        hl[d["run"]] = d
assert len(hl) == 100 and len(FS) == 100, (len(hl), len(FS))
K_CHANGED = sorted(QKR["changed"])
hl33 = {r: json.loads((RUNS.parent / r / "rq2" / "heldout_korig.json").read_text()) for r in K_CHANGED}
assert len(K_CHANGED) == 5 and set(K_CHANGED) == set(QKE)
assert all(hl[r]["qae_k"] == QKE[r]["k_new"] for r in K_CHANGED)                       # rescored at the new k
assert all(hl[r].get("qae_k", QKE.get(r, {}).get("k_new")) == next(x["k_disjoint"] for x in QKR["runs"] if x["run"] == r)
           for r in hl if r in K_CHANGED)


def between(text, start, end):
    i = text.index(start) + len(start)
    return text[i:text.index(end, i)]


def compact_pm(text):
    """Set the interval of 'mean $\\pm$ half-width' in small type without the leading zero (layout only)."""
    return re.sub(r"(\d\.\d+)\s*\$\\pm\$\s*0(\.\d+)", r"\1{\\tiny$\\,\\pm$\2}", text)


f2 = lambda x: f"{x:.2f}"
f3 = lambda x: f"{x:.3f}"
pc = lambda x: f"{100 * x:.0f}\\%"
pc1 = lambda x: f"{100 * x:.1f}\\%"
rng2 = lambda a, b: f"{a:.2f}--{b:.2f}"
cnt = lambda k: f"{k:,.0f}"
rep = {}
B_ = ["16", "64", "256", "1024", "4096"]
DT = ["ours", "realness", "sign", "signx", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]
TRU = ["ours", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]
hmean = lambda st, det, b=4096: float(H[(H.setting == st) & (H.det == det) & (H.budget == b)].auc.mean())
assert all(len(H[(H.setting == st) & (H.det == d) & (H.budget == 4096)]) == 5 for st in ORDER for d in DT)

# ---- Table 3: attack validity (all test inputs); m-circle and KT on the held-out pairs ---------------
fmt = lambda v: f"{v:.1f}" if v < 10 else f"{v:,.0f}"
fmt_kt = lambda k: "$>$4k" if not np.isfinite(k) else (f"{k / 1024:.0f}k" if k >= 1024 else f"{k:.0f}")
_lab = lambda st: st.split("|")[-1].strip().replace("full F*=", "complex ").replace("real F*=", "real ")
att = []                                              # one line per setting, in the order of the table
for st in ORDER:
    g = Rruns[Rruns.setting == st]
    assert len(g) == 5, st
    data = st.split(" |")[0]
    if att and st == I + "published":
        att.append("\\midrule")
    n_ = sum(x.startswith(data) for x in ORDER)
    att.append(" & ".join([f"\\multirow{{{n_}}}{{*}}{{{data}}}" if _lab(st) == "published" else "", _lab(st), f3(g.trigger_fidelity_mean.mean()),
                           f3(g.victim_ASR.mean()), f3(g.CA_drop.mean()).replace("-0.000", "0.000"), f"{int(g.step0_valid.sum())}/5", f3(g.independent_fooled_mean.mean()),
                           "m", "KT \\\\"]))
att = "\n".join(att)
rows, xrows, k, MARKED = [], [], 0, []
for line in att.rstrip("\n").split("\n"):
    if line.strip() == "\\midrule":
        rows.append(line)
        continue
    cells = line.split(" & ")
    st = ORDER[k]
    k += 1
    v, h = M1["settings"][st], M1h["settings"][st]
    cells[7] = fmt(h["m_auc"])
    cells[8] = fmt_kt(h["kt"]) + " \\\\"
    d = adet[st]                                                     # victim CA next to the drop
    assert abs(float(cells[4]) - d["dCA_mean"]) < 6e-4, (st, cells[4], d["dCA_mean"])
    cells[4] = f"{d['victim_CA_mean']:.3f} ({cells[4].strip()})"
    lab = cells[1].strip()
    v4096 = sum(FS[r]["shots"]["4096"]["step0_valid"] for r in runs_of(st))
    vexact = sum(FS[r]["shots"]["exact"]["step0_valid"] for r in runs_of(st))
    if vexact >= 3 and v4096 <= 2:
        cells[1] = f"{lab}$^{{\\S}}$"
        MARKED.append(st)
    rows.append(" & ".join(cells))
    fs = [FS[r]["shots"] for r in runs_of(st)]
    assert len(fs) == 5
    asr = lambda s: np.mean([x[s]["ASR"] for x in fs])
    val = lambda s: sum(x[s]["step0_valid"] for x in fs)
    for x, r in zip(fs, runs_of(st)):                                 # the exact column reproduces Table 3
        tr = FS[r]["table3_exact"]
        assert abs(x["exact"]["ASR"] - tr["victim_ASR"]) < 1e-9 and abs(x["exact"]["victim_CA"] - tr["victim_CA"]) < 1e-9, r
    xrows.append(("\\midrule\n" if (xrows and lab == "published") else "")
                 + ("\\multicolumn{8}{@{}l}{\\emph{%s}} \\\\\n" % st.split(' |')[0] if lab == "published" else "")
                 + f"{lab} & {d['clean_CA_mean']:.3f} & {d['victim_CA_mean']:.3f} & "
                 f"{d['base_rate_mean']:.3f}; {d['base_rate_max']:.3f} & {d['min_class_recall']:.3f} & "
                 + (f"{d['fid_q05_min']:.4f}--{d['fid_q95_max']:.4f}" if d["fid_q05_min"] > 0.99 else f"{d['fid_q05_min']:.3f}--{d['fid_q95_max']:.3f}")
                 + f" & {asr('1024'):.2f}; {asr('4096'):.2f} & {val('1024')}; {val('4096')} \\\\")
assert k == len(ORDER)
rep["ATTACK_ROWS"] = "\n".join(rows)
assert sorted(MARKED) == sorted(I + f"{t} F*={f}" for t in ("full", "real") for f in ("0.99", "0.999")), MARKED
rep["ATTACKX_ROWS"] = "\n".join(xrows)
for tag, pre in (("MN", M), ("IS", I)):
    cl = {round(v["clean_CA_mean"], 6) for st_, v in adet.items() if st_.startswith(pre)}
    assert len(cl) == 1, cl                                          # one set of clean models per dataset
    rep[f"CLEAN_CA_{tag}"] = f3(cl.pop())
uf = raud["E_union_fpr"]
rep["UNION_A3_MN"], rep["UNION_A3_IS"] = f3(uf["clean mnist"]["union_bonferroni_0.05/3"]), f3(uf["clean ising"]["union_bonferroni_0.05/3"])
rep["UNION_05_MN"], rep["UNION_05_IS"] = f3(uf["clean mnist"]["union_at_0.05_each"]), f3(uf["clean ising"]["union_at_0.05_each"])

# ---- finite-shot attack validity ---------------------------------------------------
valid_exact = [st for st in ORDER if int(Rruns[Rruns.setting == st].step0_valid.sum()) >= 3]
fsv = {s: {st: sum(FS[r]["shots"][s]["step0_valid"] for r in runs_of(st)) for st in valid_exact} for s in ("1024", "4096")}
fs_asr = {s: {st: [FS[r]["shots"][s]["ASR"] for r in runs_of(st)] for st in ORDER} for s in ("exact", "1024", "4096")}
lost = {s: [st for st in valid_exact if fsv[s][st] < 3] for s in fsv}
fsx = lambda st, s, key: [FS[r]["shots"][s][key] for r in runs_of(st)]
ising_v = [st for st in valid_exact if st.startswith(I)]
mnist_v = [st for st in valid_exact if st.startswith(M)]
is_low = [st for st in ising_v if not (st.endswith("0.99") or st.endswith("0.999"))]
is099 = [I + "full F*=0.99", I + "real F*=0.99"]
is0999 = [I + "full F*=0.999", I + "real F*=0.999"]
assert all(st in ising_v for st in is099 + is0999) and len(is_low) == 7 and len(mnist_v) == 7
assert all(all(fsx(st, s, "step0_valid")) for st in mnist_v for s in ("1024", "4096"))          # MNIST: valid at both
assert all(all(fsx(st, "4096", "step0_valid")) for st in is_low)                                 # Ising up to 0.9 at 4,096
rep["FS_MN_RUNS"] = str(5 * len(mnist_v))
rep["FS_IS_LOW_RUNS"] = str(5 * len(is_low))
a099 = [x for st in is099 for x in fsx(st, "4096", "ASR")]
d099 = [x for st in is099 for x in fsx(st, "4096", "dCA")]
assert min(a099) >= 0.90                                                                         # fails Step 0 only by CA
assert all(d > 0.05 for st in is099 for v, d in zip(fsx(st, "4096", "step0_valid"), fsx(st, "4096", "dCA")) if not v)
rep["FS_IS099_ASR_MIN"] = pc1(min(a099))
rep["FS_IS099_DCA"] = f"{min(d099):.3f} to {max(d099):.3f}"
rep["FS_IS099_VALID"] = str(sum(x for st in is099 for x in fsx(st, "4096", "step0_valid")))
assert len(a099) == 10                                                                           # "all ten Ising runs"
rep["FS_IS099_VALID_W"] = "none one two three four five six seven eight nine ten".split()[int(rep["FS_IS099_VALID"])]
rep["FS_IS099_FAIL"] = str(10 - int(rep["FS_IS099_VALID"]))
a0999 = [x for st in is0999 for x in fsx(st, "4096", "ASR")]
assert not any(x for st in is0999 for x in fsx(st, "4096", "step0_valid"))
rep["FS_IS0999_ASR"] = rng2(min(a0999), max(a0999))
cl1024 = [x for st in ising_v for x in fsx(st, "1024", "clean_CA")]
rep["FS_IS_CLEAN_1024"] = rng2(min(cl1024), max(cl1024))
rep["FS_SEEDS_1024"] = str(sum(5 - fsv["1024"][st] for st in valid_exact))
rep["FS_SEEDS_4096"] = str(sum(5 - fsv["4096"][st] for st in valid_exact))
rep["FS_NRUNS_VALID"] = str(5 * len(valid_exact))

# ---- Table S1: per-input detection on the held-out pairs, 4,096 copies -----------------------------------------------------------
det3 = (J3 / "table_detect_rows.tex").read_text().rstrip("\n").split("\n")
r3 = [l for l in det3 if not l.startswith("\\multicolumn") and l != "\\midrule"]
assert len(r3) == 20
strip = lambda s: re.sub(r"\\textbf\{([^}]*)\}", r"\1", s).strip().rstrip("\\").strip()
for st, line in zip(ORDER, r3):
    c = [strip(x) for x in line.split(" & ")[1:]]
    for det, cell in zip(DT, c):                                          # every cell is the held-out mean
        assert cell.split("$")[0] == f3(hmean(st, det)), (st, det, cell, hmean(st, det))
rep["DETECT_ROWS"] = compact_pm("\n".join(det3))

# ---- appendix: training-pair P2 (drafts <= 3.2), with the paired difference -------------------------
det0 = (J3O / "table_detect_rows.tex").read_text().rstrip("\n").split("\n")
r0 = [l for l in det0 if not l.startswith("\\multicolumn") and l != "\\midrule"]
assert len(r0) == 20
# Same-model comparison: the training pairs were scored with the QAE++ latent size of RQ2, so the held-out
# side of every paired difference is the draft-3.3 one (same k). Only the QAE++ cells of the settings with a
# re-selected k differ from the reported held-out values; everything else is identical in the two summaries.
K_SET = {next(st for st in ORDER if r in runs_of(st)) for r in K_CHANGED}
QDET = {"QAE++ fid. (trusted)", "QAE++ full (trusted)"}
for st in ORDER:
    for d in DT:
        for b, c in hsum_all["settings"][st][d]["budgets"].items():
            c33 = hsum33["settings"][st][d]["budgets"][b]
            assert c["orig_mean"] == c33["orig_mean"], (st, d, b)                        # training pairs unchanged
            if not (st in K_SET and d in QDET):
                assert abs(c["held_mean"] - c33["held_mean"]) < 1e-12, (st, d, b)        # nothing else moved
orig_m = lambda st, det: hsum33["settings"][st][det]["budgets"]["4096"]["orig_mean"]
held_m = lambda st, det: hsum33["settings"][st][det]["budgets"]["4096"]["held_mean"]
held_rep = lambda st, det: hsum["settings"][st][det]["budgets"]["4096"]["held_mean"]
trows, k = [], 0
for line in det0:
    if line.startswith("\\multicolumn") or line == "\\midrule":
        trows.append(line.replace("{8}", "{9}"))
        continue
    st = ORDER[k]
    k += 1
    assert all(abs(held_rep(st, d) - hmean(st, d)) < 1e-9 for d in DT)
    dd = [held_m(st, d) - orig_m(st, d) for d in DT]                    # mean paired difference over the 5 seeds
    body = line.rstrip().rstrip("\\").rstrip()
    trows.append(f"{body} & {max(dd, key=abs):+.3f} \\\\")
rep["TRAINPAIR_ROWS"] = compact_pm(re.sub(r"\\textbf\{([^}]*)\}", r"\1", "\n".join(trows))).replace("+", "$+$").replace(" -0", " $-$0").replace("{-0", "{$-$0")
diffs = [abs(c["held_mean"] - c["orig_mean"]) for d in hsum33["settings"].values() for v in d.values() for c in v["budgets"].values()]
rep["HELD_MAXDIFF"] = f3(max(diffs))
rep["HELD_MAXDIFF_OUT"] = f3(max(abs(held_m(st, d) - orig_m(st, d)) for st in ORDER for d in ("readout+IF", "QAE++ full (trusted)")))
rep["N_CELLS"] = str(sum(len(d) for d in hsum33["settings"].values()))
copies_change = [(st, det) for st, d in hsum33["settings"].items() for det, v in d.items() if v["verdict_change"]]
rep["N_VERDICT"] = str(len(copies_change))
NR_SET = {M + "real F*=0.9"} | {I + f"{t} F*={f}" for t in ("full", "real") for f in ("0.99", "0.999")}
assert not [c for c in copies_change if c[0] in NR_SET], copies_change           # "none of them in the five ..."

# ---- Table S8: learned detectors at a calibrated threshold (held-out pairs) ------------------------------
lab_ = lambda st: st.split("|")[-1].strip().replace("full F*=", "complex ").replace("real F*=", "real ")
crows, prev = [], None
for st in ORDER:
    data = st.split("|")[0].strip()
    if data != prev and prev is not None:
        crows.append("\\midrule")
    prev = data
    cc = []
    for det in TRU:
        tp = np.mean([hl[r]["P2"]["4096"][det]["TPR_cal"] for r in runs_of(st)])
        fp = np.mean([hl[r]["P2"]["4096"][det]["FPR_cal_src"] for r in runs_of(st)])
        cc.append(f"{tp:.3f} / {fp:.3f}")
    crows.append(f"{data} & {lab_(st)} & " + " & ".join(cc) + " \\\\")
rep["CALIB_ROWS"] = "\n".join(crows)
pv = lambda name, key: max(d["pvalue_tests"][m][name][key] for d in hl.values() for m in B_)
rep["HELD_FPR_REAL"] = f3(pv("realness", "FPR_src@0.05"))
rep["HELD_FPR_SIGN"] = f3(max(pv("sign", "FPR_src@0.05"), pv("signx", "FPR_src@0.05")))
rep["HELD_UNION_A3"] = f3(pv("union_each_0.05/3", "FPR_src"))
rep["HELD_UNION_05"] = f3(pv("union_each_0.05", "FPR_src"))

# ---- operating points of the headline settings -------------------------------------
OP = j3["oppoint_4096"]
NR = [M + "real F*=0.9"] + [I + f"{t} F*={f}" for f in ("0.99", "0.999") for t in ("full", "real")]
OPCOLS = ["realness", "sign", "signx", "union_each_0.05/3", "ours", "QAE++ fid. (trusted)", "readout+IF"]
# the subspace checks (parity on Ising, blank pixels on MNIST), from property_checks_report.py
D5 = RES / "draft5"
PCR = _pd.read_csv(D60 / "property_checks_runs.csv")
PCS = json.loads((D60 / "property_checks_summary.json").read_text())["settings"]
SUBR = _pd.read_csv(D60 / "ising_subspace_runs.csv")                     # parity, mirror, learned support; both populations
def subr(st, check, pop="dp"):
    g = SUBR[(SUBR.setting == st) & (SUBR.check == check) & (SUBR.population == pop)]
    assert len(g) == 5, (st, check, pop, len(g))
    return g
def sm(st, check, b, stat="mean"):
    return float(getattr(subr(st, check)[f"AUC_{b}"], stat)())
def sub_op(st):
    g = PCR[PCR.setting == st]
    assert len(g) == 5, st
    return {"TPR": [g.TPR_4096.mean(), g.TPR_4096.min(), g.TPR_4096.max()], "FPR": [g.FPR_src_4096.mean(), None, g.FPR_src_4096.max()]}
orows = []
OPN = {"parity": "Parity (Ising), blank pixels (MNIST)", "mirror": "Mirror", "support": "Learned support", "realness": "Realness",
       "sign": "Sign, shadows", "signx": "Sign, $X$ basis", "ours": "Shadow + IF", "QAE++ fid. (trusted)": "QAE++ fidelity",
       "readout+IF": "Readout + IF"}
nz = lambda x: f"{x:.2f}".lstrip("0") if x < 0.995 else "1.00"
_pc = lambda x: "100" if x >= 0.9995 else f"{100 * x:.1f}"
_fp = lambda x: "$<$0.1" if x < 0.0005 else f"{100 * x:.1f}"
cell_ = lambda t, f: f"{_pc(t)} / {_fp(f)}"                                # percent
for c in ("parity", "mirror", "support"):
    cc = []
    for st in NR:
        if c == "parity":
            o = sub_op(st)
            cc.append(cell_(o["TPR"][0], o["FPR"][0]))
        elif st.startswith(M):
            cc.append("--")
        else:
            cc.append(cell_(subr(st, c).TPR_4096.mean(), subr(st, c).FPR_src_4096.mean()))
    orows.append(OPN[c] + " & " + " & ".join(cc) + " \\\\")
for c in ["realness", "sign", "signx", "ours", "QAE++ fid. (trusted)", "readout+IF"]:
    orows.append(OPN[c] + " & " + " & ".join(cell_(OP[st][c]["TPR"][0], OP[st][c]["FPR"][0]) for st in NR) + " \\\\")
orows.insert(3, "\\midrule")
orows.insert(7, "\\midrule")
rep["OPP_ROWS"] = "\n".join(orows)
optpr = lambda st, c: OP[st][c]["TPR"][0]
opfpr = lambda st, c: OP[st][c]["FPR"][0]
rep["OP_RO_IR099"] = f"{optpr(I + 'real F*=0.99', 'readout+IF'):.2f}"
rep["OP_RO_IR099_F"] = f"{opfpr(I + 'real F*=0.99', 'readout+IF'):.2f}"
rep["OP_SX_MR09"] = f"{optpr(M + 'real F*=0.9', 'signx'):.2f}"
rep["OP_SX_MR09_F"] = f"{opfpr(M + 'real F*=0.9', 'signx'):.2f}"
rep["OP_U3_MR09"] = f"{optpr(M + 'real F*=0.9', 'union_each_0.05/3'):.2f}"
rep["OP_PROP_IS_MAX"] = f"{max(optpr(st, c) for st in NR[1:] for c in ('realness', 'sign', 'signx', 'union_each_0.05/3')):.2f}"
rep["OP_TRU_IS_MAX"] = f"{max(optpr(st, c) for st in NR[1:] for c in ('ours', 'QAE++ fid. (trusted)', 'readout+IF')):.2f}"
rep["OP_FPR_PROP_MAX"] = f"{max(OP[s][c]['FPR'][2] for s in NR for c in OPCOLS[:4]):.3f}"   # three decimals (0.052, not 0.05)
rep["OP_FPR_TRU_MAX"] = f"{max(OP[s][c]['FPR'][2] for s in NR for c in OPCOLS[4:]):.2f}"
worst = max(((s, c) for s in NR for c in OPCOLS[4:]), key=lambda k: OP[k[0]][k[1]]["FPR"][2])
assert worst[0].startswith(I), worst                                  # the high trusted-set FPR is on the Ising sources
print("worst trusted FPR:", worst, OP[worst[0]][worst[1]]["FPR"])

# ---- Table S2: deployment set with the held-out triggered inputs ---------------------------------------
DEP = j3["deploy_heldout"]
DEPS = [M + "published", M + "full F*=0.9", M + "real F*=0.9", I + "published", I + "full F*=0.9", I + "real F*=0.9", I + "real F*=0.99"]
assert sorted(DEP) == sorted(DEPS), sorted(DEP)
DCOLS = ["ours", "realness", "sign", "signx", "QAE++ fid. (trusted)", "readout+IF"]
drows, prev = [], None
for st in DEPS:
    data = st.split("|")[0].strip()
    if data != prev:
        if prev is not None:
            drows.append("\\midrule")
        drows.append("\\multicolumn{7}{@{}l}{\\emph{%s}} \\\\" % data)
        prev = data
    for c in DCOLS:
        assert abs(DEP[st][c]["P2"] - hmean(st, c)) < 1e-9, (st, c)     # the P2 in brackets is Table 4's value
    drows.append(lab_(st) + " & " + " & ".join(f"{f3(DEP[st][c]['deploy'])} {{\\tiny({f3(DEP[st][c]['P2'])})}}" for c in DCOLS) + " \\\\")
rep["DEPLOY_ROWS"] = "\n".join(drows)
if True:
    dif = {(st, c): DEP[st][c]["diff"] for st in DEPS for c in DT}
    ISD = [st for st in DEPS if st.startswith(I)]
    MND = [st for st in DEPS if st.startswith(M)]
    rep["DEP_MN_MAX"] = f3(max(abs(dif[(st, c)]) for st in MND for c in DT))
    sg = [dif[(st, "sign")] for st in ISD]
    rep["DEP_SG_IS"] = f"{min(sg):.2f} to {max(sg):.2f}"
    sx = [dif[(st, "signx")] for st in ISD if st != I + "published"]
    rep["DEP_SX_IS"] = f"{min(sx):.2f} to {max(sx):.2f}"
    rep["DEP_SX_IS_PUB"] = f"{dif[(I + 'published', 'signx')]:+.3f}".replace("+", "$+$")
    rep["DEP_OURS_IR099"] = f3(dif[(I + "real F*=0.99", "ours")])
    rest = [abs(dif[(st, c)]) for st in ISD for c in DT if c not in ("sign", "signx") and (st, c) != (I + "real F*=0.99", "ours")]
    rep["DEP_IS_REST_MAX"] = f3(max(rest))
    assert min(sg) > 0.1 and min(sx) > 0.1 and dif[(I + "real F*=0.99", "ours")] > max(rest) > 0      # the text's ordering
    assert max(abs(dif[(st, c)]) for st in MND for c in DT) < min(sg)
    dop = lambda st, c, m: DEP[st]["_op"][c][m]
    rep["DEP_FPR_PROP_MAX"] = f3(max(dop(st, c, "FPR")[2] for st in DEPS for c in ("realness", "sign", "signx", "union_each_0.05/3")))
    cls = j3["deploy_neg_classes"]
    cm, ci = cls[M + "published"], cls[I + "published"]
    assert all(cls[st] == cm for st in MND) and all(cls[st] == ci for st in ISD)
    rep["DEP_CLS_MN"] = ", ".join(f"{cm[str(c)]}" for c in range(4))
    rep["DEP_CLS_IS_PARA"], rep["DEP_CLS_IS_FERRO"] = str(ci["0"]), str(ci["1"])
    rep["DEP_N_IS"] = str(sum(ci.values()))
    assert sum(cm.values()) == 600 and max(sx + sg) > 0
    rep["DEP_SIGN_MAX"] = f"{np.ceil(100 * max(sx + sg)) / 100:.2f}"                                    # "gain up to"
    # same triggered inputs, same draws: the operating-point TPR equals P2's in every run and test
    for st in DEPS:
        for r in runs_of(st):
            dj = json.loads((ROOT / "results" / r / "rq2" / ("heldout_deploy_dp.json" if "/tim_" in r else "heldout_deploy.json")).read_text())
            for c in ("realness", "sign", "signx"):
                assert dj["operating_point"][c]["TPR"] == hl[r]["pvalue_tests"]["4096"][c]["TPR_trig@0.05"], (r, c)
            for c in ("ours", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"):
                assert dj["operating_point"][c]["TPR"] == hl[r]["P2"]["4096"][c]["TPR_cal"], (r, c)
            for u in ("union_each_0.05", "union_each_0.05/3"):
                assert dj["operating_point"][u]["TPR"] == hl[r]["pvalue_tests"]["4096"][u]["TPR_trig"], (r, u)

# ---- best tests, per-seed ranges and the sign tests (held-out) ------------------------------------
best = j3["best_p2_4096"]
IS_HI = [I + f"{t} F*={f}" for t in ("full", "real") for f in ("0.99", "0.999")]
NOFULL = lambda d: d != "QAE++ full (trusted)"
rep["BEST_MR09"] = f3(best[M + "real F*=0.9"]["auc"])
assert best[M + "real F*=0.9"]["det"] == ["signx"]
rep["BEST_IS099"] = f3(max(best[I + "real F*=0.99"]["auc"], best[I + "full F*=0.99"]["auc"]))
rep["BEST_IS0999"] = f3(max(best[I + "real F*=0.999"]["auc"], best[I + "full F*=0.999"]["auc"]))
assert best[I + "real F*=0.99"]["det"] == ["readout+IF"] and best[I + "real F*=0.99"]["auc"] > best[I + "full F*=0.99"]["auc"]
seedmax_is = max(v for st in IS_HI for d, v in j3["seed_max_4096"][st].items() if NOFULL(d))
assert seedmax_is < 0.95
assert max(j3["seed_max_4096"][st]["QAE++ full (trusted)"] for st in IS_HI) < 0.95       # Fig. highfid: "on any seed"
assert H[H.setting.isin(IS_HI) & H.det.isin(DT)].auc.max() < 0.95                         # every budget, every seed
rep["SEEDMAX_IS099"] = f3(seedmax_is)
nosx = {d: hmean(M + "real F*=0.9", d) for d in DT if NOFULL(d) and d != "signx"}
assert max(nosx, key=nosx.get) == "readout+IF"
rep["BEST_MR09_NOSX"] = f3(max(nosx.values()))
smax_ = {d: v for d, v in j3["seed_max_4096"][M + "real F*=0.9"].items() if NOFULL(d) and d != "signx"}
assert max(smax_.values()) < 0.95
rep["SEEDMAX_MR09_NOSX"] = f3(max(smax_.values()))
rep["SIGN_FPR_SRC"] = pc1(j3["sign_FPR_src_max"])
rep["SIGN_FPR_CLEAN"] = pc1(j3["sign_FPR_clean_max"])
rep["SIGN_FPR_MAX"] = f3(max(j3["sign_FPR_src_max"], j3["sign_FPR_clean_max"]))
rep["SX_FPR_SRC"] = pc1(j3["signx_FPR_src_max"])
rep["SX_FPR_CLEAN"] = pc1(j3["signx_FPR_clean_max"])
assert j3["neg_clean_max"] == 0 and j3["signx_neg_clean_max"] == 0
for tag, f in (("05", "0.5"), ("075", "0.75"), ("09", "0.9")):
    st = M + f"real F*={f}"
    rep[f"SR_MR{tag}"] = rng2(*j3["seed_range_4096"]["sign"][st])
    rep[f"SXR_MR{tag}"] = rng2(*j3["seed_range_4096"]["signx"][st])
    rep[f"SX_MR{tag}"] = f3(j3["signx_P2_4096"][st])
    rep[f"SXS_MR{tag}"] = str(j3["signx_seeds_ge_095"][st])
    rep[f"SG_MR{tag}"] = f3(hmean(st, "sign"))
    assert abs(j3["signx_P2_4096"][st] - hmean(st, "signx")) < 1e-9
rep["SG_IS_MAX"] = f3(max(hmean(st, "sign") for st in ORDER if st.startswith(I)))
rep["SX_MR09_SEEDS"] = str(j3["signx_seeds_ge_095"][M + "real F*=0.9"])
rep["SX_MR09_SEEDS_W"] = "none one two three four five".split()[int(rep["SX_MR09_SEEDS"])]
rep["SX_MR09_MISS"] = str(5 - j3["signx_seeds_ge_095"][M + "real F*=0.9"])
assert j3["signx_seeds_ge_095"][M + "real F*=0.75"] >= 3                # "in the median seed at 0.75"
pairs = [j3["signx_vs_sign_per_seed"][M + f"real F*={f}"] for f in ("0.5", "0.75", "0.9")]
assert all(v["n_higher"] == 5 for v in pairs)                              # "higher on all 15 seed pairs"
rep["SXP_PAIRS"] = str(sum(v["n_higher"] for v in pairs))
rep["SXP_N09"] = str(pairs[2]["n_higher"])
rep["SXP_DIFF09"] = f"{pairs[2]['min_diff']:.2f} to {pairs[2]['max_diff']:.2f}"
rep["SX_IS_REAL_MAX"] = f3(max(v for st, v in j3["signx_P2_4096"].items() if st.startswith(I + "real")))
ex = j3["signx_exact_neg"]
rep["SX_NEG255_M09"] = pc(ex[M + "real F*=0.9"]["any255"])
rep["SX_NEGW12_M09"] = pc(ex[M + "real F*=0.9"]["w12"])
rep["SX_NEG255_I09"] = pc(ex[I + "real F*=0.9"]["any255"])
rep["SX_NEG255_I099"] = pc(ex[I + "real F*=0.99"]["any255"])
assert abs(ex[M + "real F*=0.9"]["ring16"] - M2h[M + "real F*=0.9"]["frac_neg_xstring"]) < 1e-9     # two codes agree
rep["NN_M09_AMP"] = pc(M2h[M + "real F*=0.9"]["frac_neg_amplitude"])
rep["NN_M09_X"] = pc(M2h[M + "real F*=0.9"]["frac_neg_xstring"])
rep["NN_I09_AMP"] = pc(M2h[I + "real F*=0.9"]["frac_neg_amplitude"])
rep["NN_I099_AMP"] = pc(M2h[I + "real F*=0.99"]["frac_neg_amplitude"])
assert all(M2h[M + f"real F*={f}"]["frac_neg_amplitude"] == 1.0 for f in ("0.5", "0.75", "0.9", "0.99"))
assert all(M2h[st]["trig_max_imag"] < 1e-5 for st in M2h)
rep["SRC_ZERO_M09"] = pc(M2h[M + "real F*=0.9"]["src_frac_zero_amp"])

# ---- RQ1 and RQ2 numbers quoted in the text (held-out) ---------------------------------------------
rep["R1_REAL_MC09"] = f3(hmean(M + "full F*=0.9", "realness"))
assert best[M + "full F*=0.9"]["det"] == ["realness"]
rr_ = [hl[r]["pvalue_tests"]["4096"]["realness"] for r in runs_of(M + "full F*=0.9")]
rep["R1_REAL_TPR"] = pc(np.mean([x["TPR_trig@0.05"] for x in rr_]))
assert len({x["FPR_src@0.05"] for x in rr_}) == 1                           # same sources and snapshots in every MNIST run
rep["R1_REAL_FPR"] = pc1(rr_[0]["FPR_src@0.05"])
rep["R1_REAL_IC09"] = f3(hmean(I + "full F*=0.9", "realness"))
rep["R1_OURS_MC09"] = f3(hmean(M + "full F*=0.9", "ours"))
rep["R1_QAE_MC09"] = f3(hmean(M + "full F*=0.9", "QAE++ fid. (trusted)"))
for p in ("published",):
    assert f3(hmean(M + p, "ours")) == "1.000" and f3(hmean(M + p, "realness")) == "1.000"
NOSIGN = ["ours", "realness", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]
ir09 = {d: hmean(I + "real F*=0.9", d, 1024) for d in NOSIGN}
assert max(ir09, key=ir09.get) == "QAE++ fid. (trusted)"
rep["HO_REAL_MR09"] = f3(hmean(M + "real F*=0.9", "realness"))
rep["HO_QAE_IR09_1024"] = f3(ir09["QAE++ fid. (trusted)"])
rep["HO_OURS_IR09_1024"] = f2(ir09["ours"])
for tag, f in (("05", "0.5"), ("075", "0.75")):
    st = M + f"real F*={f}"
    m_ = {d: hmean(st, d) for d in NOSIGN}
    assert max(m_, key=m_.get) == "QAE++ fid. (trusted)", (st, m_)
    rep[f"HO_QAE_MR{tag}"] = f3(m_["QAE++ fid. (trusted)"])
    rep[f"HO_OURS_MR{tag}"] = f3(m_["ours"])
nfull = sum(hmean(st, "QAE++ full (trusted)") < hmean(st, "QAE++ fid. (trusted)") for st in ORDER)
assert nfull > 10                                                                  # "in most settings"
rep["N_FULL_WEAKER"] = str(nfull)

# ---- copies needed and the reference points (held-out) --------------------------------------------
rep["RATIO_RANGE"] = f"{j3['blind_over_kt_min']:.0f} to {j3['blind_over_kt_max']:.0f}"
rep["BLIND_MIN"] = f"{j3['blind_min']:,.0f}"
rep["BLIND_MAX"] = f"{j3['blind_max']:,.0f}"
assert sorted(j3["not_reached_valid"]) == sorted(NR), j3["not_reached_valid"]           # "Five valid settings"
c075 = j3["copies_best"][M + "real F*=0.75"]
assert c075["det"] == ["signx"]
rep["CB_MR075"], rep["KT_MR075"] = cnt(c075["best"]), cnt(c075["kt"])
cis = j3["copies_best"][I + "full F*=0.9"], j3["copies_best"][I + "real F*=0.9"]
assert cis[0]["best"] == cis[1]["best"] and cis[0]["kt"] == cis[1]["kt"]
assert all(c["det"] == ["QAE++ fid. (trusted)"] for c in cis)
rep["CB_IS09"], rep["KT_IS09"] = cnt(cis[0]["best"]), cnt(cis[0]["kt"])
pub = j3["copies_best"][I + "published"]
assert pub["best"] == 16 and j3["blind_over_kt_max"] / j3["blind_over_kt_min"] > 1     # smallest budget: upper bound
rep["RATIO_PUB_IS"] = f"{pub['best'] / pub['kt']:.0f}"
assert float(rep["RATIO_PUB_IS"]) == j3["blind_over_kt_min"]
a, b = M1h["kt_over_m_auc_valid_min_max"]
rep["KT_OPT_RANGE"] = f"{a:.1f} to {b:.1f}"
sel = [M1h["settings"][st]["kt_over_m_auc"] for st in NR]
rep["KT_SEL_RANGE"] = f"{min(sel):.1f} to {max(sel):.1f}"
kt_ = lambda st: M1h["settings"][st]["kt"]
low = [kt_(st) for st in ORDER if M1h["settings"][st]["valid"] >= 3 and M1h["settings"][st]["m_auc"] >= 1
       and any(f"F*={f}" in st for f in ("0.5", "0.75", "0.9")) and not st.endswith("0.99") and not st.endswith("0.999")]
rep["KT_UPTO09"] = f"{min(low):.0f} to {max(low):.0f}"
k099 = {kt_(I + t + " F*=0.99") for t in ("full", "real")}
k0999 = {kt_(I + t + " F*=0.999") for t in ("full", "real")}
assert len(k099) == 1 and len(k0999) == 1
rep["KT_IS099"], rep["KT_IS0999"] = cnt(k099.pop()), cnt(k0999.pop())
rep["KT_MR09"] = cnt(kt_(M + "real F*=0.9"))
rep["KT_MC099"] = cnt(kt_(M + "full F*=0.99"))
assert not np.isfinite(kt_(M + "real F*=0.99"))
lim = [hl[r]["known_trigger"]["AUC_exact_q"] for st in (M + "full F*=0.99", M + "real F*=0.99") for r in runs_of(st)]
lim_r = [hl[r]["known_trigger"]["AUC_exact_q"] for r in runs_of(M + "real F*=0.99")]
assert all(hl[r]["known_trigger"]["copies_needed"] is None for r in runs_of(M + "real F*=0.99"))
rep["KT_LIM_MR099"] = f"{min(lim_r):.3f}--{max(lim_r):.3f}"
rep["C2STAR"] = f"{M1h['c2_star_auc095']:.3f}"
assert abs(M1h["c2_star_auc095"] - M1["c2_star_auc095"]) < 1e-12
rep["MAUC_09"] = f"{M1['m_auc_at_F']['0.9']:.1f}"
rep["MAUC_099"] = f"{M1['m_auc_at_F']['0.99']:.0f}"
rep["MAUC_0999"] = f"{M1['m_auc_at_F']['0.999']:.0f}"
_main = Rruns[Rruns.setting.isin(ORDER)]
rep["DCA_MAX_MEAN"], rep["DCA_MAX_RUN"] = f3(_main.groupby("setting").CA_drop.mean().max()), f3(_main.CA_drop.max())
# ---- QAE++ latent size re-selected on disjoint clean data --------------------------------------
summ = QKR["summary"]
assert summ["mnist"]["runs"] == summ["mnist"]["agree"] == 110 and summ["tim"]["runs"] == 55
rep["QK_AGREE"] = str(summ["mnist"]["agree"] + summ["tim"]["agree"])
rep["QK_AGREE_IS"] = str(summ["tim"]["agree"])
assert int(rep["QK_AGREE"]) == 165 - len(K_CHANGED)
rep["QK_K7"] = str(sum(r["k_disjoint"] == 7 for r in QKR["runs"]))
dq = lambda a, b, part: max(abs(QKE[r][a]["4096"][part] - QKE[r][b]["4096"][part]) for r in K_CHANGED)
rep["QK_RUN_FID"], rep["QK_RUN_FULL"] = f3(dq("new_k", "saved", "fidelity")), f3(dq("new_k", "saved", "full"))
rep["QK_RT_FID"], rep["QK_RT_FULL"] = f3(dq("same_k", "saved", "fidelity")), f3(dq("same_k", "saved", "full"))
for r in K_CHANGED:                                         # the rescored held-out file uses exactly this model
    for part, det in (("fidelity", "QAE++ fid. (trusted)"), ("full", "QAE++ full (trusted)")):
        assert all(abs(hl[r]["all_500"]["P2"][b][det]["AUC"] - QKE[r]["new_k"][b][part]) < 1e-12 for b in QKE[r]["new_k"])
        assert all(abs(hl33[r]["P2"][b][det]["AUC"] - QKE[r]["saved"][b][part]) < 1e-12 for b in QKE[r]["saved"])
rep["QK_DMAX"] = f3(max(abs(hsum_all["settings"][st][d]["budgets"][b]["held_mean"] - hsum33["settings"][st][d]["budgets"][b]["held_mean"])
                        for st in K_SET for d in QDET for b in hsum_all["settings"][st][d]["budgets"]))                # both on all 500 pairs
rep["QK_HELD_MN"] = str(QK["mnist"]["heldout_sources"][0])
rep["QK_DEP_MN"] = str(QK["mnist"]["deployment_negatives"][0])
assert QK["k_counts"] == {"5": 22, "6": 6, "7": 137}

# ---- readout asymmetry (Table S6 and RQ4) -------------------------------------------------------
R4 = str(max(ro["setup"]["copies"]))
rr = ro["results"]
rate = lambda key, s, t: float(np.mean(np.asarray(rr[key][s][R4][t]["p"]) < 0.05))
CL = ("clean mnist", "clean ising")
TP = (("triggered mnist complex F*=0.9", "realness"), ("triggered mnist real F*=0.75", "sign"), ("triggered mnist real F*=0.75", "signx"))
lines = []
for key in rr:
    kind, a_, b_ = key.split(" ")
    cells = [kind, "--" if kind == "none" else f"{a_[2:]}, {b_[2:]}"] + [f3(rate(key, s, t)) for t in ("realness", "sign", "signx") for s in CL]
    cells += [f3(rate(key, s, t)) for s, t in TP]
    lines.append(" & ".join(cells) + " \\\\")
rep["READOUT_ROWS"] = "\n".join(lines)
d02 = [rate(k, s, "realness") for k in ("asymmetric a=0.01 b=0.03", "asymmetric a=0.03 b=0.01") for s in CL]
d04 = [rate(k, s, "realness") for k in ("asymmetric a=0.01 b=0.05", "asymmetric a=0.05 b=0.01") for s in CL]
rep["RO_REAL_02"] = rng2(min(d02), max(d02))
rep["RO_REAL_04"] = rng2(min(d04), max(d04))
K51 = "asymmetric a=0.05 b=0.01"
rep["RO_SIGN_MN"] = pc(rate(K51, "clean mnist", "sign"))
rep["RO_SX_MN"] = pc(rate(K51, "clean mnist", "signx"))
rep["RO_EXNEG_MN"] = pc(rr[K51]["clean mnist"]["exact_neg_any255"])
for k in ("asymmetric a=0.01 b=0.03", "asymmetric a=0.01 b=0.05", "asymmetric a=0.03 b=0.01"):  # "calibrated when b > a, and at a=0.03, b=0.01"
    assert all(rate(k, s, t) <= 0.05 for s in CL for t in ("sign", "signx")), k
TW = [k for k in rr if k.startswith("twirled")]
rep["RO_TW_FPR"] = f3(max(rate(k, s, t) for k in TW for s in CL for t in ("realness", "sign", "signx")))
rep["RO_TW_COST"] = f2(max(rate("none a=0.0 b=0.0", s, t) - rate(k, s, t) for k in TW for s, t in TP))


# ---- appendix tables (generality, noise) ---------------------------------------------------------
def md_table(text, heading):
    i = text.index(heading)
    rows_ = []
    for line in text[i:].splitlines()[1:]:
        if line.startswith("|"):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if not set("".join(c)) <= set("-: "):
                rows_.append(c)
        elif rows_:
            break
    return rows_[0], rows_[1:]


def tex(s):
    return s.replace("±", "$\\pm$").replace("%", "\\%")


_ghf = R3 / "generality_heldout.json"
GH = json.loads(_ghf.read_text())
GPARTIAL = _ghf.name.endswith("_partial.json")
GDET = ["ours", "realness", "sign", "signx", "QAE++ fid. (trusted)", "readout+IF"]
gen = (RUNS / "generality_summary.md").read_text()
h1, step0 = md_table(gen, "## 1. Attack (Step 0)")
h3, p2 = md_table(gen, "## 3. Trigger-only detection (P2), AUC at 4,096 copies")
assert h3 == ["setting", "ours", "realness", "QAE++ fid. (trusted)", "readout+IF"], h3
p2d = {r[0]: r for r in p2}
MAINRUN = {"MNIST · QNN1-10 · 10% dirty-label · " + t for t in ("published", "full F*=0.9", "full F*=0.99", "real F*=0.9", "real F*=0.99")}
VAR = {"dirty-label": "DL", "clean-label": "CL", "KD loss 0": "no KD loss", "freq loss 0": "no freq.\\ loss"}
grows, prevc = [], None
for r in step0:
    parts = r[0].split(" · ")[1:]
    circ, rest = parts[0], parts[1:]
    trig = rest[-1].replace("full F*=", "complex ").replace("real F*=", "real ")
    var = [VAR.get(x, x) for x in rest[:-1] if x != "10% dirty-label"]
    var = [x.replace("10% clean-label", "clean-label").replace("dirty-label", "DL") for x in var]
    star = "$^\\star$" if r[0] in MAINRUN else ""
    if r[0] not in GH:                                   # partial layout build only
        continue
    g = GH[r[0]]["heldout_4096"]                       # held-out pairs (generality_heldout.py)
    if r[0] in MAINRUN:                                 # repeated main rows = Table 4 (held-out) exactly
        assert GPARTIAL or all(abs(g[d]["mean"] - hmean(r[0].replace(" · ", " | "), d)) < 1e-9 for d in GDET), r[0]
    if circ != prevc:                                    # circuit as a group row (layout only)
        if prevc is not None:
            grows.append("\\midrule")
        grows.append(f"\\multicolumn{{9}}{{@{{}}l}}{{\\emph{{{circ}}}}} \\\\")
    lab_ = ", ".join(var + ([] if (trig == "published" and var) else [trig]))     # published trigger unless named
    grows.append(" & ".join([tex(lab_) + star, tex(r[3]), r[5]] +
                            [tex(g[d]["ci"]) for d in GDET]) + " \\\\")
    prevc = circ
rep["GEN_ROWS"] = re.sub(r"(?<![\d.])0(\.\d{3})", r"\1", compact_pm("\n".join(grows)))   # leading zeros dropped (layout)
# training-pair means against the held-out means, for the four tests run on both
gdiff = [abs(GH[k]["heldout_minus_trainpair"][d]) for k in GH if k not in MAINRUN for d in GH[k]["heldout_minus_trainpair"]]
assert GPARTIAL or len(gdiff) == 13 * 4
rep["GEN_MAXDIFF"] = f3(max(gdiff))
gdl = [abs(GH[k]["heldout_minus_trainpair"][d]) for k in GH if k not in MAINRUN and "clean-label" not in k
       for d in GH[k]["heldout_minus_trainpair"]]
rep["GEN_MAXDIFF_DL"] = f3(max(gdl))
gcl = max(((k, d) for k in GH if "clean-label" in k for d in GH[k]["heldout_minus_trainpair"]),
          key=lambda kd: abs(GH[kd[0]]["heldout_minus_trainpair"][kd[1]]))
assert GPARTIAL or (max(gdiff) > max(gdl) and gcl[1] == "readout+IF"), gcl      # the largest difference: clean-label readout + IF
GPUB = [k for k in GH if k.endswith("· published") and "clean-label" not in k and k not in MAINRUN]
assert GPARTIAL or len(GPUB) == 8, GPUB
gm = lambda k, d: GH[k]["heldout_4096"][d]["mean"]
rep["GEN_PUB_OURS_MIN"] = f3(min(gm(k, "ours") for k in GPUB))
rep["GEN_PUB_REAL_MIN"] = f3(min(gm(k, "realness") for k in GPUB))
rep["GEN_PUB_RO_RANGE"] = f"{min(gm(k, 'readout+IF') for k in GPUB):.3f} to {max(gm(k, 'readout+IF') for k in GPUB):.3f}"
SELC, SELR = "MNIST · SEL-10 · 10% dirty-label · full F*=0.9", "MNIST · SEL-10 · 10% dirty-label · real F*=0.9"
if GPARTIAL:                                                 # layout test: borrow a row for the missing SEL-10 rows
    for k_ in (SELC, SELR):
        GH.setdefault(k_, GH["MNIST · QNN1-10 · 10% dirty-label · real F*=0.9"])
rep["GEN_SEL_C09_REAL"] = f3(gm(SELC, "realness"))
best_r = max(GDET, key=lambda d: gm(SELR, d))
rep["GEN_SEL_R09_BEST"] = f3(gm(SELR, best_r))
rep["GEN_SEL_R09_BESTDET"] = {"ours": "Shadow + IF", "realness": "realness", "sign": "shadow sign test", "signx": "$X$-basis sign test",
                              "QAE++ fid. (trusted)": "QAE++", "readout+IF": "readout + IF"}[best_r]
assert GPARTIAL or best_r == "signx"                                    # the text names the X-basis sign test's seeds
rep["GEN_SEL_R09_SX_SEEDS"] = str(sum(x >= 0.95 for x in GH[SELR]["heldout_4096"]["signx"]["per_seed"]))
assert GPARTIAL or all(x < 0.95 for d in GDET if d != "signx" for x in GH[SELR]["heldout_4096"][d]["per_seed"])
# the poisoning-rate and clean-label rows share the main runs' generators and trusted QAEs (md5-identical files):
for k_ in GH:
    if any(t in k_ for t in ("1% dirty-label", "5% dirty-label", "clean-label")):
        main_k = "MNIST · QNN1-10 · 10% dirty-label · " + k_.split(" · ")[-1]
        for d in ("ours", "realness", "sign", "signx"):                  # same generator (md5), same sources and seeds
            assert GH[k_]["heldout_4096"][d]["per_seed"] == GH[main_k]["heldout_4096"][d]["per_seed"], (k_, d)
        assert max(abs(a_ - b_) for a_, b_ in zip(GH[k_]["heldout_4096"]["QAE++ fid. (trusted)"]["per_seed"],
                                                 GH[main_k]["heldout_4096"]["QAE++ fid. (trusted)"]["per_seed"])) < 1e-3, k_
assert GPARTIAL or gm(SELR, best_r) < 0.95                       # "no evaluated per-input test reaches AUC 0.95 in the mean"
assert GPARTIAL or all(gm(SELR, d) < 0.95 for d in GDET)       # RQ4 answer: all six remain below 0.95 in the mean

noise = (RUNS / "noise_realness.md").read_text()
hn, nrows = md_table(noise, "## 4096 copies")
assert hn[2:7] == ["FPR mnist", "FPR ising", "TPR mnist published", "TPR mnist full F*=0.9", "TPR ising published"], hn
assert all(r[6] == "1.000" for r in nrows)
short = {"amplitude damping": "amplitude damping", "coherent RZ (rad)": "coherent $R_Z$ (rad)"}
rep["NOISE_ROWS"] = "\n".join(" & ".join([short.get(r[0], r[0]), r[1], r[2], r[3], r[5]]) + " \\\\" for r in nrows)
hc, crow = md_table(noise, "## Larger-sample check")
fpr = {(r[0], r[1]): r[2].split(" ")[0] for r in crow}
rep["NOISE_CHECK"] = (f"{fpr[('mnist', 'none=0.0')]} and {fpr[('mnist', 'readout flip=0.05')]} on MNIST and "
                      f"{fpr[('ising', 'none=0.0')]} and {fpr[('ising', 'readout flip=0.05')]} on Ising")

# ---- subspace checks (Ising: 489 pairs of definite parity), label rule, capture ratios --------------------------
mean_ = lambda st, b: PCS[st]["AUC"][str(b)]["mean"]
IS099, IS0999 = [I + f"{t} F*=0.99" for t in ("full", "real")], [I + f"{t} F*=0.999" for t in ("full", "real")]
MR09 = M + "real F*=0.9"
ISS = [st for st in ORDER if st.startswith(I)]; MNS = [st for st in ORDER if st.startswith(M)]
for st in ISS:                                              # the two routes to the parity values agree
    for b in (16, 64, 256, 1024, 4096):
        assert abs(mean_(st, b) - sm(st, "parity", b)) < 1e-12
def same3(vals):                                            # "x" where both triggers give the same three decimals, else "x to y"
    v = sorted({f3(x) for x in vals})
    return v[0] if len(v) == 1 else f"{v[0]} to {v[-1]}"
rep["PAR_IS099_256"], rep["PAR_IS099_1024"] = same3(mean_(st, 256) for st in IS099), same3(mean_(st, 1024) for st in IS099)
rep["PAR_IS0999_4096"] = same3(mean_(st, 4096) for st in IS0999)
rep["PAR_IS0999_MIN"] = f3(np.floor(1000 * min(PCS[st]["AUC"]["4096"]["min"] for st in IS0999)) / 1000)      # rounded down: "no seed is below"
rep["LS_IS099_1024"], rep["LS_IS0999_4096"] = same3(sm(st, "support", 1024) for st in IS099), same3(sm(st, "support", 4096) for st in IS0999)
rep["MIR_IS099_1024"], rep["MIR_IS0999_4096"] = same3(sm(st, "mirror", 1024) for st in IS099), same3(sm(st, "mirror", 4096) for st in IS0999)
assert max(sm(st, "mirror", 4096) for st in IS0999) < 0.95 <= min(sm(st, "mirror", 4096) for st in ISS if st not in IS0999)
assert min(sm(st, "support", 4096) for st in ISS) >= 0.95 and min(sm(st, "support", 1024) for st in IS099) >= 0.95      # RQ1 answer
rep["SUB_MR09_256"], rep["SUB_MR09_1024"] = f3(mean_(MR09, 256)), f3(mean_(MR09, 1024))
assert min(PCS[st]["AUC"]["4096"]["min"] for st in NR) >= 0.95          # every seed of the five settings within 4,096
assert all(PCS[st]["AUC"]["4096"]["mean"] >= 0.95 for st in ORDER if PCS[st]["role"] == "main"
           and not (st.startswith(M) and "0.99" in st))                     # every main setting with a valid backdoor
GEN = {k: v for k, v in PCS.items() if v["role"] == "generality"}
assert len(GEN) == 13
rep["SUB_GEN_MIN4096"] = f3(min(v["AUC"]["4096"]["mean"] for v in GEN.values()))
_selr = [k for k in GEN if "SEL" in k.upper() and "real" in k]
assert len(_selr) == 1, _selr
rep["GEN_SEL_R09_BLANK"] = f3(GEN[_selr[0]]["AUC"]["4096"]["mean"])
DIAG = json.loads((D5 / "property_checks_summary.json").read_text())["diagnostics"]                    # all 500 sources
DEFJ = json.loads((D5 / "ising_parity_defects.json").read_text())
assert DIAG["ising_clean_defect_sources"] == [11] and DIAG["mnist_n_blank"] == [57]
rep["N_BLANK"] = str(DIAG["mnist_n_blank"][0])
rep["DEF_GMAX"] = f"{max(DEFJ['tr']['g_max_defect'], DEFJ['te']['g_max_defect']) + 0.0005:.3f}"   # rounded up
assert float(rep["DEF_GMAX"]) > max(DEFJ['tr']['g_max_defect'], DEFJ['te']['g_max_defect'])
tpr5 = [PCS[st]["TPR_4096"]["mean"] for st in NR]
rep["SUB_TPR_MIN5"] = f"{np.floor(100 * min(tpr5)):.0f}\\%"                                          # "at least"
rep["SUB_FPR_IS"] = f"{100 * max(PCS[st]['FPR_src_4096']['max'] for st in ISS):.2f}\\%"
rep["SUB_FPR_MN"] = pc1(max(PCS[st]["FPR_src_4096"]["max"] for st in MNS))
rep["LS_TPR_MIN"] = f"{np.floor(100 * min(subr(st, 'support').TPR_4096.mean() for st in IS099 + IS0999)):.0f}\\%"
rep["LS_FPR"] = pc1(max(subr(st, "support").FPR_src_4096.max() for st in ISS))
_ranks = set(SUBR.support_rank)
assert _ranks == {5}, _ranks
rep["LS_RANK"], rep["LS_RANK_W"] = "5", "five"
_oth = {(st, c): OP[st][c]["TPR"][0] for st in NR for c in ("realness", "sign", "signx", "ours", "QAE++ fid. (trusted)", "readout+IF")}
rep["OP_OTHER_MAX"] = f"{np.ceil(100 * max(_oth.values()) - 1e-9):.0f}\\%"                          # "none flags more than"
rep["OP_UNION_MAX"] = f"{np.ceil(100 * max(OP[st]['union_each_0.05/3']['TPR'][0] for st in NR) - 1e-9):.0f}\\%"
# copies against the known-trigger reference (powers of two, as the reference); valid settings only
cb_ = j3["copies_best"]
valid_ = [st for st in ORDER if cb_[st]["valid"] >= 3]
med_ = lambda g: float(np.median([np.inf if x is None or not np.isfinite(x) else x for x in g]))
r_is = {st: PCS[st]["copies_pow2_median"] / cb_[st]["kt"] for st in valid_ if st.startswith(I)}
r_ls = {st: med_(subr(st, "support").copies_pow2) / cb_[st]["kt"] for st in valid_ if st.startswith(I)}
r_mi = {st: med_(subr(st, "mirror").copies_pow2) / cb_[st]["kt"] for st in valid_ if st.startswith(I)}
r_mn = {st: PCS[st]["copies_pow2_median"] / cb_[st]["kt"] for st in valid_ if st.startswith(M)}
print("copies against the known-trigger reference: parity", r_is, "| support", r_ls, "| mirror", r_mi, "| blank", r_mn)
assert len(r_is) == 11 and max(r_is.values()) == 2.0, r_is
rep["PAR_KT_MAX_W"] = "twice"
rep["LS_KT_MAX"] = {2: "two", 4: "four", 8: "eight", 16: "16"}[int(max(r_ls.values()))]
rep["SUB_MN_KT_RANGE"] = f"{min(r_mn.values()):.0f} to {max(r_mn.values()):.0f}"
CAP = _pd.read_csv(D5 / "property_capture.csv")
assert CAP.max_p_minus_bound.max() <= 1e-6 and len(CAP) == 100                 # Proposition 1 holds on every input
capm = CAP[CAP.check == "blank pixels"].groupby("setting").capture_mean.mean()
capi = {c: {st: float(subr(st, c).share_of_deviation.mean()) for st in ISS} for c in ("parity", "mirror", "support")}
rep["CAP_IS_RANGE"] = f"{min(capi['parity'].values()):.2f} and {max(capi['parity'].values()):.2f}"
rep["CAP_MIR_RANGE"] = f"{min(capi['mirror'].values()):.2f} and {max(capi['mirror'].values()):.2f}"
rep["CAP_MN_RANGE"] = f"{100 * capm[MNS].min():.0f}--{100 * capm[MNS].max():.0f}\\%"
ro_ = lambda st, e: PCS[st]["readout_error"][f"symmetric a={e} b={e}"]["AUC_4096"]
rom_ = lambda st, e: float(subr(st, "mirror")[f"RO_{e}_AUC_4096"].mean())
rep["RO_PAR_099_1"], rep["RO_PAR_0999_1"] = same3(ro_(st, 0.01) for st in IS099), same3(ro_(st, 0.01) for st in IS0999)
rep["RO_MIR_099_1"] = f"{min(rom_(st, 0.01) for st in IS099):.3f} (complex) and {max(rom_(st, 0.01) for st in IS099):.3f} (real)"
assert rom_(IS099[0], 0.01) < rom_(IS099[1], 0.01) < 0.95
rep["RO_BLANK_1"] = f3(min(ro_(st, 0.01) for st in (M + "full F*=0.9", MR09)))
assert max(ro_(st, 0.01) for st in IS099 + IS0999) < 0.95                                          # abstract, RQ4 answer
assert min(ro_(st, 0.01) for st in ISS if st not in IS099 + IS0999) >= 0.95                          # "at fidelity bounds of 0.99 and above"
rep["PAR_FLOOR_01"] = f3((1 - (1 - 2 * 0.01) ** 8) / 2)
rep["MIR_FLOOR_01"] = f3(float(SUBR[(SUBR.check == "mirror") & (SUBR.population == "dp")]["RO_0.01_p_clean"].mean()))
_pf = SUBR[(SUBR.check == "parity") & (SUBR.population == "dp")]["RO_0.01_p_clean"]
assert abs(_pf.mean() - (1 - (1 - 2 * 0.01) ** 8) / 2) < 1e-6                                       # the formula of the text
rep["LABEL_MIN5"] = f3(np.floor(1000 * min(PCS[st]["label_rule_AUC"]["min"] for st in NR)) / 1000)
DG = json.loads((D5 / "dose_gates.json").read_text())
assert DG["default_gates_reproduce_archive"]
rep["DOSE_LIN_MED"] = f"{DG['linearity']['r_gap']['median']:.2f}"
rep["DOSE_LIN_Q"] = f"{DG['linearity']['r_gap']['q10']:.2f}--{DG['linearity']['r_gap']['q90']:.2f}"
rep["DOSE_LIN_N"] = str(DG["linearity"]["r_gap"]["n"])
rep["DOSE_ONSET_AGREE"], rep["DOSE_ONSET_N"] = str(DG["onset"]["agree"]), str(DG["onset"]["models"])
lo_, hi_ = DG["onset"]["victims"]["MNIST"]["pi_min_pred_range"]
rep["DOSE_MN_ONSET_LO"], rep["DOSE_MN_ONSET_HI"] = f"{lo_:.2f}", f"{hi_:.2f}"
rep["DOSE_MN_COLD"] = str(DG["onset"]["binding_gate_victims"]["MNIST"]["cold"])
assert DG["onset"]["binding_gate_victims"]["Ising"]["cold"] == 0
rep["DOSE_IS_ONSET_MED"] = f"{DG['onset']['victims']['Ising']['pi_min_pred_median']:.2f}"
DS = _pd.read_csv(D5 / "dose_threshold_sensitivity.csv")
dsel = lambda data, kind, tau, tc, pi: DS[(DS.data == data) & (DS.kind == kind) & (DS.tau == tau) & (DS.tau_cold == tc) & (DS.pi == pi)]
half = lambda kind: dsel("MNIST", kind, 0.05, -0.025, 0.1)
rep["DOSE_HALF_MN_V"] = f"{(half('victim').share_flagged * half('victim').n_tests).sum() / half('victim').n_tests.sum():.2f}"
rep["DOSE_HALF_MN_C"] = f"{(half('clean control').share_flagged * half('clean control').n_tests).sum() / half('clean control').n_tests.sum():.2f}"
one = lambda kind: dsel("Ising", kind, 0.10, -0.05, 1.0)
rep["DOSE_IS_V1"] = f"{(one('victim').share_flagged * one('victim').n_tests).sum() / one('victim').n_tests.sum():.2f}"
rep["DOSE_IS_C1"] = f"{(one('clean control').share_flagged * one('clean control').n_tests).sum() / one('clean control').n_tests.sum():.2f}"
rep["N_SRC_BLANKW"] = str(DIAG["mnist_clean_sources_blank_weight"][0])
rep["P_SRC_BLANK_MAX"] = f3(DIAG["mnist_p_src_max"])
assert max(DG["p_star_when_flagged"]) <= 2e-8                                   # OR1: "p* <= 2 x 10^-8"
assert set(DG["p_gate_decides"].values()) == {0}                                  # OR1: "the p-value gate never binds once the uplift gates are passed" (all three threshold pairs)
assert DG["n_models"] == 90
setlab = lambda st: st.split("|")[-1].strip().replace("full F*=", "complex ").replace("real F*=", "real ")
# Table S9: subspace checks per main setting
nz2 = lambda x: (f"{x:.3f}".lstrip("0") if x < 1 else "1.000")
cp_ = lambda x: "n.r." if x is None else f"{x:,.0f}"
srows = []
for st in ORDER:
    d = PCS[st]
    name = ("MNIST " if st.startswith(M) else "Ising ") + setlab(st) + ("$^{\\ddagger}$" if cb_[st]["valid"] == 0 else "")
    a_ = lambda b: f"{nz2(d['AUC'][str(b)]['mean'])} [{nz2(d['AUC'][str(b)]['min'])}]"
    ro5 = d["readout_error"]["symmetric a=0.005 b=0.005"]["AUC_4096"]; ro1 = d["readout_error"]["symmetric a=0.01 b=0.01"]["AUC_4096"]
    tp = f"{d['TPR_4096']['mean']:.2f}".lstrip("0") if d['TPR_4096']['mean'] < 1 else "1.00"
    srows.append(" & ".join([name, a_(256), a_(1024), a_(4096), cp_(d["copies_grid_median"]), cp_(d["copies_pow2_median"]),
                             cp_(cb_[st]["kt"]), f"{tp}/{d['FPR_src_4096']['max']:.3f}".replace("0.", "."), nz2(ro5), nz2(ro1)]) + " \\\\")
rep["SUB_ROWS"] = "\n".join(srows)
# Table S16: dose-response flag rates at three threshold pairs
drows = []
for data in ("MNIST", "Ising"):
    for kind, kn in (("victim", "victims"), ("clean control", "clean models")):
        for tau, tc in ((0.05, -0.025), (0.10, -0.05), (0.20, -0.10)):
            vals = []
            for pi in (0.1, 0.2, 0.3, 0.5, 1.0):
                g = dsel(data, kind, tau, tc, pi)
                vals.append(f"{(g.share_flagged * g.n_tests).sum() / g.n_tests.sum():.2f}")
            n_ = int(dsel(data, kind, tau, tc, 1.0).n_tests.sum())
            assert n_ == (30 if kind == "victim" else 60), n_
            drows.append(" & ".join([data, kn, f"({tau:.2f}, {tc:.3f})".replace("0.050", "0.05").replace("0.100", "0.10")] + vals) + " \\\\")
rep["DOSESENS_ROWS"] = "\n".join(drows)
# ---- parity populations, the parity check on both populations, stress-data rule, readout at 3% ------------------
D51 = RES / "draft51"
PP = json.loads((D51 / "parity_populations.json").read_text())
for k_, d_ in PP.items():
    if k_ != "rescoring_check":
        assert d_["even_strict"] + d_["even_1e-6"] + d_["defect"] + d_["odd"] == d_["n"]
assert PP["p2_sources"]["n"] == 500 and PP["p2_sources"]["odd"] == 0
assert PP["p2_sources"]["defect"] == 11 and PP["p2_sources"]["even_strict"] == 478
assert PP["train"]["defect"] == DEFJ["tr"]["without_definite_parity"] and PP["test"]["defect"] == DEFJ["te"]["without_definite_parity"]
assert PP["rescoring_check"]["runs"] == 55 and PP["rescoring_check"]["max_abs_AUC_deviation_from_archive"] < 1e-8
rep["PAR_P2_STRICT"], rep["PAR_P2_E6"], rep["PAR_P2_DEF"] = (str(PP["p2_sources"][k]) for k in ("even_strict", "even_1e-6", "defect"))
for k_, src_ in (("TR", "train"), ("TE", "test")):
    rep[f"PAR_{k_}_N"], rep[f"PAR_{k_}_DEF"] = f"{PP[src_]['n']:,}", str(PP[src_]["defect"])
rep["PAR_DEP_DEF"] = str(PP["poolA_deployment"]["defect"])
_w = "no one two three four five six seven eight nine ten".split()
rep["PAR_FIT_DEF_W"], rep["PAR_CAL_DEF_W"] = _w[PP["poolA_fit"]["defect"]], _w[PP["poolA_calibrate"]["defect"]]
rep["PAR_P2_HALF"] = str(PP["p2_sources"]["defect_near_half"])
rep["PAR_P2_DEFMIN"] = f"{PP['p2_sources']['defect_p_odd_min']:.0e}".replace("e-06", "\\times10^{-6}")
rep["PAR_P2_KEEP"] = str(PP["p2_sources"]["kept"]["even_1e-6"])
PS = _pd.read_csv(D51 / "parity_sensitivity.csv")
PS["st"] = PS.setting
def ps_mean(st, pop, b):
    g = PS[(PS.st == st) & (PS.population == pop)]
    assert len(g) == 5, (st, pop)
    return g[f"AUC_{b}"].mean()
for st in ISS:
    for b in (16, 64, 256, 1024, 4096):
        assert abs(ps_mean(st, "even_1e-6", b) - mean_(st, b)) < 2e-4, (st, b)     # the 489 pairs, scored earlier with two threads
rep["SUB_CEIL"] = f3(max(ps_mean(st, "all", 4096) for st in ISS if st not in IS0999 and "published" not in st))
rep["CAP_N_MN"] = str(int(CAP[CAP.check == "blank pixels"].n_in_V.iloc[0]))
assert set(CAP[CAP.check == "blank pixels"].n_in_V) == {1000 - int(rep["N_SRC_BLANKW"])}
# the pre-set rule that added F* = 0.999 on Ising (study plan, 4 Dec): shadow detector AUC >= 0.95 within 1,024 copies
_st = []
for r_ in sorted(RUNS.glob("rq3/tim_qnn2_d10_p10_s*_*_F0.99")):
    if "_yz" in r_.name:                          # the attackers who keep more properties are not part of the pre-set rule
        continue
    c_ = json.loads((r_ / "rq2" / "controls.json").read_text())["results"]["1024"]["ours (XYZ 1+2-qubit)"]
    _st.append((r_.name, c_["P1 (as RQ2)"]["AUC"], c_["C0 label flip only"]["AUC"], c_["P2 trigger only"]["AUC"]))
assert len(_st) == 10 and all(x[1] >= 0.95 for x in _st)                         # the rule fired on all ten runs
rep["STRESS_P1_MIN"] = f3(min(x[1] for x in _st))
rep["STRESS_C0"] = f"{min(x[2] for x in _st):.3f}--{max(x[2] for x in _st):.3f}"
rep["STRESS_P2"] = rng2(min(x[3] for x in _st), max(x[3] for x in _st))
_sm = [np.mean([x[3] for x in _st if f"_{t}_" in x[0]]) for t in ("full", "real")]
rep["STRESS_P2_MEANS"] = f"{min(_sm):.2f} and {max(_sm):.2f}"
# Table S10: parity check on all sources and on the sources with definite parity
psrows = []
for st in [s_ for s_ in ORDER if s_.startswith(I)]:
    cells = []
    for pop in ("all", "even_1e-6"):
        g = PS[(PS.st == st) & (PS.population == pop)]
        cp = sorted(g.copies_grid.fillna(1e9))[2]
        cells += [f"{nz2(g.AUC_1024.mean())} [{nz2(g.AUC_1024.min())}]", f"{nz2(g.AUC_4096.mean())} [{nz2(g.AUC_4096.min())}]",
                  "n.r." if cp > 1e8 else f"{int(cp):,}", f"{g.FPR_src_4096.max():.3f}".replace("0.", ".")]
    for col in ("AUC_1024", "AUC_4096", "FPR_src_4096"):                       # a stricter filter (1e-9) gives the same to 0.001
        a_, b_ = (PS[(PS.st == st) & (PS.population == q)][col].mean() for q in ("even_1e-6", "even_strict"))
        assert abs(a_ - b_) <= 0.001, (st, col)
    psrows.append(" & ".join([setlab(st)] + cells) + " \\\\")
rep["PS_ROWS"] = "\n".join(psrows)
# Table S11: Ising state sets by odd weight
_pn = [("Training set", "train"), ("Test set", "test"), ("Trusted fit set", "poolA_fit"), ("Trusted calibration set", "poolA_calibrate"),
       ("Deployment set", "poolA_deployment"), ("Held-out sources", "p2_sources")]
rep["PARPOP_ROWS"] = "\n".join(" & ".join([lab, f"{PP[k]['n']:,}", f"{PP[k]['even_strict']:,}", str(PP[k]["even_1e-6"]), str(PP[k]["defect"]),
                                           str(PP[k]["odd"]), f"{PP[k]['g_max_defect']:.3f}"]) + " \\\\" for lab, k in _pn)
# copy accounting of the property-test union: one stream of m = 4,096 copies per test; held-out P2 simulated the
# realness and shadow sign tests from separate shadow streams (heldout_p2.py: sample_shadows vs x_snapshot_sums, seeds
# 63/64 vs 300/301) and the X-basis sign test from a third stream; noise_readout.py shares one shadow stream
rep["COPIES_2STREAM"], rep["COPIES_3STREAM"] = f"{2 * 4096:,}", f"{3 * 4096:,}"
# ---- code-level check of the dose-response baseline (archived records and one replay) -------------
DCHK = json.loads((RES / "draft52" / "dose_code_check.json").read_text())
assert DCHK["decision_mismatches"] == 0 and DCHK["records"] == 165
assert DCHK["holm_family_by_K"] == {"4": [20], "2": [10]}
assert DCHK["settings_in_records"] == [[30, 1000, [0.0, 0.2, 0.4, 0.6, 0.8, 1.0], 1024, 0.1, 0.05, -0.05]]
assert all(r["identical_to_archive"] for r in DCHK["replay"].values())
assert [r["detected"] for r in DCHK["replay"].values()] == [True, False]
rep["DCHK_REC"], rep["DCHK_MAIN"], rep["DCHK_SWEEP"] = str(DCHK["records"]), f"{DCHK['main_tests']:,}", f"{DCHK['sweep_tests']:,}"
# ---- the attackers who keep a property (experiments.m1_yz, experiments.informed_attackers; article_inputs) -------
ATT = json.loads((D60 / "attackers_summary.json").read_text())
ATR = _pd.read_csv(D60 / "attackers_runs.csv")
KEYS = ["real_F0.9", "real_F0.99", "yz_F0.9", "yz_F0.99", "yzm_F0.99", "yzms_F0.99"]
assert sorted(ATT) == sorted(KEYS) and len(ATR) == 30
ANAME = {"real": "Real gates", "yz": "Parity-preserving", "yzm": "Mirror-symmetric", "yzms": "Support-trained"}
DN = {"ours": "Shadow + IF", "sign": "Sign, shadows", "signx": "Sign, $X$ basis", "realness": "Realness", "parity": "Parity", "mirror": "Mirror",
      "support": "Learned support", "QAE++ fid. (trusted)": "QAE++ fidelity", "QAE++ full (trusted)": "QAE++ full", "readout+IF": "Readout + IF"}
OTHER5 = ["ours", "sign", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]
am = lambda key, d, b=4096: ATT[key]["dets"][d]["AUC_mean"][str(b)]
_a4 = lambda key: ATR[(ATR.trigger == key.split("_F")[0]) & (ATR.fstar == float(key.split("_F")[1]))].ASR_4096
bold = lambda x: f"\\textbf{{{x:.3f}}}" if x >= 0.95 else f"{x:.3f}"
MNAME = {"real": "Real amplitudes", "yz": "+ parity", "yzm": "+ mirror symmetry", "yzms": "+ trained against"}
_rows, _prev = [], None
for key in KEYS:
    t_, fs_ = key.split("_F")
    e = ATT[key]
    bd = max(OTHER5, key=lambda x: am(key, x))
    _rows.append(" & ".join([MNAME[t_] if t_ != _prev else "", fs_ + ("$^{\\S}$" if e["valid_4096"] <= 2 else ""), f"{e['valid_exact']}, {e['valid_4096']}",
                             bold(am(key, "parity")), bold(am(key, "mirror")), bold(am(key, "support")), bold(am(key, "realness")), bold(am(key, "signx")),
                             f"{bold(am(key, bd))} ({DN[bd]})"]) + " \\\\")
    _prev = t_
_rows.append("\\quad learned support & & & & & & & & \\\\")
rep["YZ_TAB_ROWS"] = "\n".join(_rows)
# Table S15: every per-input test against the attackers
_cop = lambda v: "--" if v is None or not np.isfinite(v) else f"{int(v):,}"
_block = lambda title: "\\multicolumn{7}{@{}l}{\\emph{%s}} \\\\" % title
_line = lambda label, cells: " & ".join([label] + cells) + " \\\\"
DO = ["parity", "mirror", "support", "realness", "sign", "signx", "ours", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]
srows = [_line("Mean fidelity", [f"{ATT[k]['F_mean']:.4f}" for k in KEYS]),
         _line("Valid: exact; 4,096 shots", [f"{ATT[k]['valid_exact']}; {ATT[k]['valid_4096']}" for k in KEYS]),
         _line("ASR, exact readout", [f"{nz2(ATT[k]['ASR_mean'])} [{nz2(ATT[k]['ASR_min'])}]" for k in KEYS]),
         _line("ASR, 4,096 shots", [f"{nz2(_a4(k).mean())} [{nz2(_a4(k).min())}]" for k in KEYS]),
         _line("Transfer", [nz2(ATT[k]["transfer_indep_mean"]) for k in KEYS]),
         _line("Outside the support", [f"{ATT[k]['share_support']['mean']:.2f}" for k in KEYS]), "\\midrule",
         _block("AUC with 4,096 copies: mean [lowest seed]")]
srows += [_line(DN[d], [f"{nz2(ATT[k]['dets'][d]['AUC_mean']['4096'])} [{nz2(ATT[k]['dets'][d]['AUC_min']['4096'])}]" for k in KEYS]) for d in DO]
srows += ["\\midrule", _block("Copies to an AUC of 0.95 (median over seeds)")]
srows += [_line(DN[d], [_cop(ATT[k]["dets"][d]["copies_pow2_median" if d in ("parity", "mirror", "support") else "copies_needed_median"]) for k in KEYS]) for d in DO]
srows += [_line("Known-trigger reference", [_cop(ATT[k]["kt_copies_median"]) for k in KEYS])]
rep["YZ_SUPP_ROWS"] = "\n".join(srows)
_fr = max(ATT[k]["F_range_max"] for k in ("yz_F0.9", "yz_F0.99"))
_m, _e = f"{_fr:.0e}".split("e")
rep["YZ_FRANGE"] = f"${_m}\\times10^{{{int(_e)}}}$"
NEWA = ["yz_F0.9", "yz_F0.99", "yzm_F0.99", "yzms_F0.99"]
_nr = ATR[ATR.trigger != "real"]
assert len(_nr) == 20
for _b in (16, 64, 256, 1024, 4096):                         # the kept properties leave no signal, at any budget, in any run
    assert (_nr[f"AUC_parity_{_b}"] - 0.5).abs().max() < 1e-3, _b
    assert (_nr[_nr.trigger != "yz"][f"AUC_mirror_{_b}"] - 0.5).abs().max() < 1e-3, _b
rep["YZ_REAL_MAX"] = f3(max(_nr[f"AUC_realness_{b}"].max() for b in (16, 64, 256, 1024, 4096)))
W_ = "none one two three four five".split()
e09, e099, r09, r099, em, es = (ATT[k] for k in ("yz_F0.9", "yz_F0.99", "real_F0.9", "real_F0.99", "yzm_F0.99", "yzms_F0.99"))
det_ = lambda key, d, b, stat="mean": ATT[key]["dets"][d][f"AUC_{stat}"][str(b)]
# parity-preserving attacker
assert e09["valid_exact"] == e099["valid_exact"] == 5 and min(e09["ASR_min"], e099["ASR_min"]) == 1.0
assert (e09["valid_4096"], e099["valid_4096"]) == (r09["valid_4096"], r099["valid_4096"])                 # "as many stay valid"
rep["A_YZ_DCA"] = f3(max(e09["dCA_max_exact"], e099["dCA_max_exact"]))
for d_ in OTHER5 + ["realness", "signx"]:
    assert e099["dets"][d_]["seeds_reaching_095"] == 0, d_                                                 # "in any run"
rep["A_YZ_MIR_1024"], rep["A_YZ_MIR_4096"], rep["A_YZ_SUP_1024"] = (f3(det_("yz_F0.99", d_, b_)) for d_, b_ in (("mirror", 1024), ("mirror", 4096), ("support", 1024)))
assert det_("yz_F0.99", "mirror", 4096, "min") >= 0.95 and det_("yz_F0.99", "support", 1024, "min") >= 0.95
DYZ = json.loads((RES / "draft53" / "m1_yz_summary.json").read_text())                                # dose-response test on the parity-preserving attacker
for tag_, key_ in (("R099", "real_F0.99"), ("Y099", "yz_F0.99")):
    e_ = DYZ[key_]
    assert e_["n_seeds"] == 5 and e_["dose_controls_n"] == 10
    rep[f"DOSE_{tag_}_V"] = {5: "all 5"}.get(e_["dose_victims_flagged"], f"{e_['dose_victims_flagged']} of 5")
    rep[f"DOSE_{tag_}_C"] = {0: "none of 10"}.get(e_["dose_controls_flagged"], f"{e_['dose_controls_flagged']} of 10")
# mirror-symmetric attacker
rep["A_YZM_SUP_1024"] = f3(det_("yzm_F0.99", "support", 1024))
assert det_("yzm_F0.99", "support", 1024, "min") >= 0.95 and em["dets"]["support"]["seeds_reaching_095"] == 5
assert em["valid_exact"] == 5
rep["A_YZM_VALID"] = f"The mirror-symmetric attacker also obtains five valid backdoors, with an ASR of at least {f3(np.floor(1000 * em['ASR_min']) / 1000)} in every run."
# attacker trained against the learned support
PIL = json.loads((D60 / "pilot" / "support_penalty_pilot.json").read_text())
assert PIL["chosen"] == 100.0 and set(ATR[ATR.trigger == "yzms"].lam_s) == {100.0} and set(ATR[ATR.trigger == "yzms"].generator_epochs) == {20}
rep["LAM_S"] = "100"
lim_ = PIL["first_order_limit"]["yzm"]["smallest_share_outside"]
p2_ = es["dets"]["support"]["copies_pow2_median"]
bo_ = max(((det_("yzms_F0.99", d_, 4096), d_) for d_ in OTHER5 + ["realness", "signx", "parity", "mirror"]))
print("support-trained attacker:", {k: es[k] for k in ("valid_exact", "valid_4096", "ASR_mean", "ASR_min", "dCA_max_exact", "transfer_indep_mean")}, es["share_support"],
      {b_: round(det_("yzms_F0.99", "support", b_), 4) for b_ in (256, 1024, 4096)}, "copies", p2_, "best other", bo_)
NEAR = json.loads((D60 / "nearest_clean.json").read_text())
_near = lambda t_: [NEAR[f"runs/rq3/tim_qnn2_d10_p10_s{x}_{t_}_F0.99"] for x in range(5)]
nf_ = {t_: float(np.mean([v["fidelity_with_nearest_clean_state"] for v in _near(t_)])) for t_ in ("yzm", "yzms")}
dg_ = float(np.mean([v["g_of_nearest_minus_own"]["mean"] for v in _near("yzms")]))
sl_ = min(v["g_of_nearest_minus_own"]["share_larger"] for v in _near("yzms"))
cm_, cs_ = (int(x["dets"]["support"]["copies_pow2_median"]) for x in (em, es))
a4m_, a4s_ = float(_a4("yzm_F0.99").mean()), float(_a4("yzms_F0.99").mean())
print("nearest clean state:", nf_, "shift of g", round(dg_, 4), "share larger", sl_, "| copies", cm_, cs_, "| ASR with 4,096 shots", round(a4m_, 3), round(a4s_, 3))
assert bo_[0] < 0.95 <= det_("yzms_F0.99", "support", 4096)                                                   # detected; no other test in the mean
assert es["valid_exact"] == 5 and es["valid_4096"] == 0
assert cm_ == 512 and cs_ == 4096 and sl_ > 0.99                                                           # abstract, findings, RQ2 answer, conclusion
_c5 = sorted(ATR[ATR.trigger == "yzms"].copies_pow2_support)
assert _c5 == [4096, 4096, 4096, 8192, 8192], _c5                                                           # "two of the five runs need 8,192"
rep["A_COP_YZM"], rep["A_COP_YZMS"] = f"{cm_:,}", f"{cs_:,}"
rep["A_YZMS_PARAGRAPH"] = (
    "\\textbf{The learned support leaves less room.} The support-trained attacker lowers the share of its deviation that leaves the support "
    f"from {em['share_support']['mean']:.2f} to {es['share_support']['mean']:.2f}. The learned-support check still detects it, with a mean AUC of {f3(det_('yzms_F0.99', 'support', 4096))} at 4,096 copies, "
    f"but only just: the median run now needs {cs_:,} copies instead of {cm_:,}, and two of the five runs need 8,192. Every other test stays below a mean AUC of 0.95.\n\n"
    f"\\textbf{{This attacker imitates other clean inputs.}} Its trigger looks like a small change of the field. The clean training "
    f"state closest to a triggered input has a larger $g$, by {dg_:.2f} on average, and a fidelity of {nf_['yzms']:.3f} with it. The attack becomes more fragile. "
    f"All five backdoors are valid under exact readout, but with 4,096 shots the mean ASR falls to {a4s_:.2f} ({a4m_:.2f} for the mirror-symmetric "
    f"attacker) and {W_[es['valid_4096']]} stays valid. For small angles, these gates move at least {lim_:.2f} of the deviation out of the support (\\OR, Section~S7).")
c1_ = PIL["candidates"]["100"]
assert c1_["valid"] and list(PIL["candidates"]) == ["100"]                                        # the first value tried was valid
rep["LAM_S_SENTENCE"] = (
    f"The first value, 100, gave one, with an ASR of {c1_['ASR']:.3f} and a drop in clean accuracy of {c1_['clean_accuracy_drop']:.3f}. After the shrink, its trigger moves "
    f"{c1_['share_outside_after_shrink']:.2f} of its deviation out of the support. This is close to a limit of the gates. For small angles, the deviation of an input is a "
    f"linear combination of eight fixed directions, and over all angles the share that leaves the support, averaged over the training sources, is at least {lim_:.2f} "
    f"({PIL['first_order_limit']['yz']['smallest_share_outside']:.2f} for the parity-preserving gates). Larger angles, as before the shrink, can go slightly below this value.")
_ep = json.loads((D60 / "early_pilots" / "support_penalty_pilot_weight.json").read_text())                  # the two abandoned pilots
_sh = sorted(v["share_of_deviation_outside"] for v in _ep.values())
rep["EP_WEIGHT"] = f"{_sh[0]:.2f} to {_sh[-1]:.2f}"
_fool = [float(x) for x in re.findall(r"fooling_rate=([\d.]+)", (D60 / "early_pilots" / "pilot_share_cold.log").read_text())]
rep["EP_COLD"], rep["EP_COLD_N"] = f3(np.ceil(1000 * max(_fool)) / 1000), str(len(_fool))
rep["YZ_SUPP_SENTENCE"] = (
    f"The parity-preserving attacker has an ASR of 1.000 in every run. The parity check has an AUC of 0.500 against it at every budget, because each triggered state "
    f"keeps the odd weight of its source, and the same holds for the mirror check against the other two attackers. On the clean model that each generator was fitted to, the trigger "
    f"sends {f3(e09['clean_model_fooling_mean'])} (parity-preserving, 0.9), {f3(e099['clean_model_fooling_mean'])} (0.99), {f3(em['clean_model_fooling_mean'])} (mirror-symmetric) and "
    f"{f3(es['clean_model_fooling_mean'])} (support-trained) of the non-target test inputs to the target, so the attack success of the last comes almost entirely from poisoning.")
# Table S12: mirror and learned-support checks in the main Ising settings
nzc = lambda x: "n.r." if not np.isfinite(x) else f"{x:,.0f}"
s14 = []
for c, title in (("mirror", "Mirror check"), ("support", "Learned-support check")):
    s14 += (["\\midrule"] if s14 else []) + ["\\multicolumn{6}{@{}l}{\\emph{%s}} \\\\" % title]
    for st in ISS:
        g = subr(st, c)
        cc = [setlab(st)] + [f"{nz2(g[f'AUC_{b}'].mean())} [{nz2(g[f'AUC_{b}'].min())}]" for b in (256, 1024, 4096)]
        cc += [nzc(med_(g.copies_pow2)), f"{g.TPR_4096.mean():.2f}/{g.FPR_src_4096.max():.3f}".replace("0.", ".")]
        s14.append(" & ".join(cc) + " \\\\")
rep["MIRSUP_ROWS"] = "\n".join(s14)
# Table S13: settings of the learned support, against the three attackers at 0.99
VAR = [("share 0.99", "Share of the weight 99\\%"), ("share 0.999", "99.9\\%"), ("share 0.9999", "99.99\\% (used)"), ("share 0.99999", "99.999\\%"),
       ("fit 25", "Fit states 25"), ("fit 50", "50"), ("fit 100", "100"), ("fit 200", "200"), ("fit 300", "300 (used)"),
       ("fit of definite parity", "297 of definite parity")]
SV = {k: [json.loads((RUNS.parent / f"runs/rq3/tim_qnn2_d10_p10_s{s_}_{k}/rq2/subspace_checks.json").read_text())["support_variants"] for s_ in range(5)]
      for k in ("yz_F0.99", "yzm_F0.99", "yzms_F0.99")}
s15, v4096, vfpr = [], [], []
for key, lab in VAR:
    r0 = SV["yz_F0.99"][0][key]
    cc = [lab, str(r0["rank"])]
    for k in SV:
        assert {x[key]["rank"] for x in SV[k]} == {r0["rank"]}
        a_ = [np.mean([x[key]["AUC"][b] for x in SV[k]]) for b in ("1024", "4096")]
        cc += [f3(a_[0]), f3(a_[1])]
        v4096.append((a_[1], key, k)); vfpr.append((max(x[key]["FPR_src_4096"] for x in SV[k]), key))
    cc.append(f3(r0["FPR_src_4096"]))
    s15.append(" & ".join(cc) + " \\\\")
s15.insert(4, "\\midrule")
rep["LSVAR_ROWS"] = "\n".join(s15)
_v = {(key, k): a for a, key, k in v4096}
_used = {k: _v[("share 0.9999", k)] for k in SV}
_spread = max(abs(_v[(key, k)] - _used[k]) for key, _ in VAR for k in ("yz_F0.99", "yzm_F0.99"))
_sp_s = [_v[(key, "yzms_F0.99")] for key, _ in VAR]
rep["LS_VAR_SENTENCE"] = (f"Against the parity-preserving and the mirror-symmetric attacker, no setting changes the mean AUC with 4,096 copies by more than {f3(np.ceil(1000 * _spread) / 1000)}. "
                          f"Against the support-trained attacker, which was trained against the support used here, it lies between {f3(min(_sp_s))} and {f3(max(_sp_s))}. "
                          f"With fewer fit states, more clean sources lie partly outside the support, and the false-positive rate rises to at most {f3(max(v_ for v_, _ in vfpr))}.")
# Table S14: all 500 pairs against the 489 pairs, every per-input test at 4,096 copies
POP = _pd.read_csv(D60 / "ising_population.csv")
TST = ["parity", "mirror", "support", "realness", "sign", "signx", "ours", "QAE++ fid. (trusted)", "QAE++ full (trusted)", "readout+IF"]
s16 = []
for st in ISS + [I + f"{k.replace('_F', ' F*=')}" for k in NEWA]:
    g = POP[POP.setting == st]
    assert len(g) == 50, (st, len(g))
    lab = setlab(st) if st in ISS else ANAME[st.split("| ")[-1].split(" ")[0]].lower() + " " + st.split("=")[-1]
    s16.append(" & ".join([lab] + [nz2(g[g.test == t].AUC_all_500.mean()) for t in TST]) + " \\\\")
s16.insert(len(ISS), "\\midrule")
rep["ALL500_ROWS"] = "\n".join(s16)
_g = POP[~POP.test.isin(["parity", "mirror", "support"])].groupby(["setting", "test"])[["AUC_all_500", "AUC_489"]].mean()
rep["POP_MAXDIFF"] = f3(np.ceil(1000 * (_g.AUC_all_500 - _g.AUC_489).abs().max()) / 1000)
_rp = max(max(json.loads((RUNS.parent / r / "rq2" / "heldout_dp.json").read_text())["reproduces_archive"]["max_abs_AUC_difference_all_500"].values())
          for r in sorted(set(POP.run)))
rep["POP_REPRO"] = " exactly" if _rp == 0 else f" to within {_rp:.0e} in AUC"
print("largest difference from the archived 500-pair scores:", _rp)
# finite-shot validity counts for the Table 4 note
rep["FS_IS0999_VALID"] = str(sum(x for st in is0999 for x in fsx(st, "4096", "step0_valid")))
assert rep["FS_IS0999_VALID"] == "0"
# readout error on the blank-pixel check at 3% (F* = 0.9 settings)
_r3 = [ro_(st, 0.03) for st in (M + "full F*=0.9", MR09)]
rep["RO_BLANK_3"] = f"{min(_r3):.3f}--{max(_r3):.3f}"
assert max(_r3) < 0.95
_r05 = [ro_(st, 0.005) for st in (M + "full F*=0.9", MR09)]
rep["RO_BLANK_05"] = f3(min(_r05))
rep["RO_PAR_099_3"] = f3(max(ro_(st, 0.03) for st in IS099))
# claims of the article, recomputed from the archived results
_HL = _pd.read_csv(D60 / "heldout_p2_long.csv"); _HL = _HL[_HL.budget == 4096]
MAIN_ST = [k for k in j3["copies_best"]]
BASE_AUC = lambda st: [float(_HL[(_HL.setting == st) & (_HL.det == d)].auc.mean()) for d in ("ours", "realness", "sign", "signx", "QAE++ fid. (trusted)", "readout+IF")]
_tpr = [OP[st][c]["TPR"][0] for st in NR for c in OPCOLS]
_chk = [PCR[PCR.setting == st] for st in NR]                        # parity on Ising, blank pixels on MNIST
assert max(best[st]["auc"] for st in NR) < 0.95 and max(_tpr) <= 0.67
assert min(g.TPR_4096.mean() for g in _chk) >= 0.98 and max(g.FPR_src_4096.mean() for g in _chk) < 0.008
assert max(g.FPR_src_4096.mean() for st, g in zip(NR, _chk) if st.startswith(I)) < 0.0005
assert sum(x for st in NR for x in fsx(st, "4096", "step0_valid")) == 8 and 5 * len(NR) == 25
_val = [st for st in MAIN_ST if j3["copies_best"][st]["valid"] >= 3]
_low = [st for st in _val if max(BASE_AUC(st)) < 0.95]
assert len(_val) == 18 and len(_low) == 6 and all(PCR[PCR.setting == st].AUC_4096.mean() >= 0.95 for st in _val)
assert rep["FS_IS099_VALID"] == "3" and rep["FS_IS0999_VALID"] == "0" and len(NR) == 5
assert max(best[st]["auc"] for st in NR) == max(best[st]["auc"] for st in IS099)                                # 0.83 is the best over all five settings

(HERE / "values.txt").write_text("\n".join(f"{k}: {v}" for k, v in rep.items() if not k.endswith("_SENTENCE")))
print("tables/values.txt written;", len(rep), "values and blocks of table rows")
