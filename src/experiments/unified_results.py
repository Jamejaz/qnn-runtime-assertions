"""One long table of every detection result of the held-out and training-pair analyses.

Columns: protocol, setting, run, seed, test, budget, copies (actual copies: 2 x budget for the QAE++ full score),
AUC, TPR, FPR, threshold (how the decision was made: alpha=0.05, alpha/3 each, calibrated 95th percentile, oracle).
Protocols:
  P2_heldout          heldout.json
  deploy_heldout      heldout_deploy.json (Table 5)
  known_trigger       heldout.json known_trigger (AUC per m; copies_needed in the 'copies' column of budget 'needed')
  P2_trainpairs       detectors.csv P2 rows + review_extras sign + global_x signx (earlier analysis; supplement)

    python -m experiments.unified_results --runs runs --tables runs/final_tables --out FILE.csv
"""
import argparse
import glob
import json
import os

import pandas as pd

FULL = "QAE++ full (trusted)"
TRUSTED = ["ours", "ours 1-qubit", "ours Z only", "QAE++ fid. (trusted)", FULL, "readout+IF"]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--tables", default="runs/final_tables")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    R = pd.read_csv(os.path.join(a.tables, "runs.csv")).set_index("run")
    rows = []
    add = lambda **k: rows.append(k)
    cp = lambda det, b: 2 * int(b) if det == FULL else int(b)
    for f in sorted(glob.glob(os.path.join(a.runs, "*", "*", "rq2", "heldout.json"))):
        d = json.load(open(f))
        run = d["run"]
        st, seed = R.loc[run, "setting"], int(R.loc[run, "seed"])
        base = {"setting": st, "run": run, "seed": seed}
        for b, dets in d["P2"].items():
            pvt = d["pvalue_tests"][b]
            for det, v in dets.items():
                if det in TRUSTED:
                    add(protocol="P2_heldout", **base, test=det, budget=int(b), copies=cp(det, b), AUC=v["AUC"],
                        TPR=v["TPR_cal"], FPR=v["FPR_cal_src"], threshold="calibrated 95th pct of poolA[300:400]")
                else:
                    add(protocol="P2_heldout", **base, test=det, budget=int(b), copies=int(b), AUC=v["AUC"],
                        TPR=pvt[det]["TPR_trig@0.05"], FPR=pvt[det]["FPR_src@0.05"], threshold="p < 0.05")
            for u, th in (("union_each_0.05", "any of 3 at p < 0.05"), ("union_each_0.05/3", "any of 3 at p < 0.05/3")):
                add(protocol="P2_heldout", **base, test=u, budget=int(b), copies=2 * int(b), AUC=None,
                    TPR=pvt[u]["TPR_trig"], FPR=pvt[u]["FPR_src"], threshold=th)
        kt = d["known_trigger"]
        for m, auc in kt["AUC"].items():
            add(protocol="known_trigger", **base, test="known-trigger projector", budget=int(m), copies=int(m), AUC=auc,
                TPR=None, FPR=None, threshold="none (AUC)")
        add(protocol="known_trigger", **base, test="known-trigger projector", budget="needed", copies=kt["copies_needed"],
            AUC=kt["AUC_exact_q"], TPR=None, FPR=None, threshold="limit AUC of the projector score")
        g = os.path.join(os.path.dirname(f), "heldout_deploy.json")
        if os.path.exists(g):
            e = json.load(open(g))
            for det, auc in e["deploy"].items():
                op = e["operating_point"][det]
                add(protocol="deploy_heldout", **base, test=det, budget=e["copies"], copies=cp(det, e["copies"]), AUC=auc,
                    TPR=op["TPR"], FPR=op["FPR"], threshold="calibrated 95th pct" if det in TRUSTED else "p < 0.05")
            for u in ("union_each_0.05", "union_each_0.05/3"):
                op = e["operating_point"][u]
                add(protocol="deploy_heldout", **base, test=u, budget=e["copies"], copies=2 * e["copies"], AUC=None,
                    TPR=op["TPR"], FPR=op["FPR"], threshold=u.replace("union_each_", "any of 3 at p < "))
    C = pd.read_csv(os.path.join(a.tables, "detectors.csv"))
    C = C[C.protocol.eq("P2") & C.run.isin(R.index)]
    for r in C.itertuples():
        if r.run not in R.index:
            continue
        b = str(r.budget)
        add(protocol="P2_trainpairs", setting=R.loc[r.run, "setting"], run=r.run, seed=int(R.loc[r.run, "seed"]), test=r.detector,
            budget=b, copies=cp(r.detector, b) if b.isdigit() else None, AUC=r.AUC, TPR=None, FPR=None,
            threshold="none (AUC)" if b.isdigit() else "exact expectations (no shot noise)")
    for f in sorted(glob.glob(os.path.join(a.runs, "*", "*", "rq2", "review_extras.json"))):
        d = json.load(open(f))
        if d["run"] not in R.index:
            continue
        for b, v in d["sign_test"].items():
            add(protocol="P2_trainpairs", setting=R.loc[d["run"], "setting"], run=d["run"], seed=int(R.loc[d["run"], "seed"]), test="sign",
                budget=int(b), copies=int(b), AUC=v["P2"]["AUC"], TPR=v["TPR_trig@0.05"], FPR=v["FPR_src@0.05"], threshold="p < 0.05")
    for f in sorted(glob.glob(os.path.join(a.runs, "*", "*", "rq2", "global_x.json"))):
        d = json.load(open(f))
        for b, v in d["test"].items():
            add(protocol="P2_trainpairs", setting=R.loc[d["run"], "setting"], run=d["run"], seed=int(R.loc[d["run"], "seed"]), test="signx",
                budget=int(b), copies=int(b), AUC=v["P2"], TPR=v["TPR_trig@0.05"], FPR=v["FPR_src@0.05"], threshold="p < 0.05")
    U = pd.DataFrame(rows)
    U.to_csv(a.out, index=False)
    print(U.groupby("protocol").size().to_dict(), "->", a.out)


if __name__ == "__main__":
    main()
