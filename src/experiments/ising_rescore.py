"""Ising held-out scores on the source states with definite parity. Saved models only; nothing is retrained.

Eleven of the 500 held-out Ising sources are numerical artefacts: below g of about 0.03 the two lowest levels of the
Hamiltonian are closer than double precision, and the eigensolver returned a mixture of the even and the odd ground
state (experiments.parity_population). The article scores every Ising test on the other 489 pairs. The rule uses the
clean state only: a pair is kept if its clean source has odd weight p_odd <= 1e-6. The list of kept sources is read
from the archived file ising_p2_sources_parity.csv, so every run and test uses the same 489 pairs.

For each run this script repeats the held-out evaluation of experiments.heldout_p2 on all 500 pairs (same models,
same sampling seeds), checks that it reproduces the archived rq2/heldout.json, and then computes every measure from
the same per-input scores restricted to the kept pairs. The trusted set (fit and calibration states) is unchanged.

    python -m experiments.ising_rescore --keep ising_p2_sources_parity.csv --run RUN [RUN ...] [--deploy] [--raw DIR]
Writes RUN/rq2/heldout_dp.json (same fields as heldout.json, plus "population" and "reproduces_archive") and, with
--deploy, RUN/rq2/heldout_deploy_dp.json: the deployment check with the kept triggered inputs against the deployment
negatives of definite parity (592 of 600).
"""
from __future__ import annotations

import argparse
import csv
import json
import os

import numpy as np

from experiments import heldout_deploy, heldout_p2
from experiments.heldout_p2 import BUDGETS, N_REF, QS, det_metrics
from experiments.helstrom_per_input import summary as helstrom_summary
from experiments.review_extras import known_trigger

TOL_PARITY = 1e-6
# largest accepted difference from the archive: isolation-forest scores move by up to 0.002 AUC between environments
# (tests/test_heldout_p2.py); every other score is exact up to float summation order
TOL_ARCHIVE = {"ours": 0.005, "ours 1-qubit": 0.005, "ours Z only": 0.005, "readout+IF": 0.005}
RULE = "clean source has odd weight <= 1e-6 (ising_p2_sources_parity.csv, in_definite_parity_population)"


def kept_sources(path: str) -> np.ndarray:
    keep = np.array([int(r["in_definite_parity_population"]) == 1 for r in csv.DictReader(open(path))])
    assert len(keep) == 500 and keep.sum() == 489, (len(keep), keep.sum())
    return keep


def metrics(raw: dict, keep: np.ndarray, full: dict, seed: int) -> dict:
    """The fields of heldout.json for the pairs in `keep`, from the per-input scores in `raw`."""
    F = raw["F_pair"][keep]
    out = {"run": full["run"], "sources": "heldout", "n_pairs": int(keep.sum()), "budgets": full["budgets"],
           "fidelity": {"mean": float(F.mean()), "quantiles": {str(q): float(np.quantile(F, q)) for q in QS}},
           "helstrom": helstrom_summary(F), "P2": {m: {} for m in full["P2"]}, "pvalue_tests": {},
           "victim": {"target_rate_src": float(raw["pred_src"][keep].mean()), "ASR_trig": float(raw["pred_trig"][keep].mean())}}
    for m, dets in full["P2"].items():
        for det in dets:
            neg, pos, cal = raw["scores", det, m]
            out["P2"][m][det] = det_metrics(neg[keep], pos[keep], cal)
        P = {n: {k: np.asarray(v[k])[keep] for k in ("src", "trig")} for n, v in raw["pvalues", m].items()}
        row = {n: {"FPR_src@0.05": float(np.mean(v["src"] < 0.05)), "TPR_trig@0.05": float(np.mean(v["trig"] < 0.05))}
               for n, v in P.items()}
        for lab, al in (("union_each_0.05", 0.05), ("union_each_0.05/3", 0.05 / 3)):
            row[lab] = {"FPR_src": float(np.mean(np.any([P[n]["src"] < al for n in P], 0))),
                        "TPR_trig": float(np.mean(np.any([P[n]["trig"] < al for n in P], 0)))}
        out["pvalue_tests"][m] = row
    out["known_trigger"] = known_trigger(raw["src"][keep], raw["trig"][keep], seed=seed)
    out["qae_k"] = full["qae_k"]
    return out


def against_archive(new: dict, old: dict) -> dict:
    dev = {}
    for m, dets in old["P2"].items():
        for det, v in dets.items():
            dev[det] = max(dev.get(det, 0.0), abs(new["P2"][m][det]["AUC"] - v["AUC"]))
    for det, d in dev.items():
        assert d <= TOL_ARCHIVE.get(det, 2e-4), (new["run"], det, d)
    assert new["known_trigger"]["copies_needed"] == old["known_trigger"]["copies_needed"], new["run"]
    assert new["victim"] == old["victim"], (new["victim"], old["victim"])
    return dev


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    ap.add_argument("--keep", required=True)
    ap.add_argument("--deploy", action="store_true")
    ap.add_argument("--raw", default=None, help="also save the per-input scores (npz, single precision) in this folder")
    ap.add_argument("--skip-existing", action="store_true")
    a = ap.parse_args(argv)
    keep = kept_sources(a.keep)
    for run in a.run:
        args = json.load(open(os.path.join(run, "results.json")))["args"]
        assert args.get("data") == "tim", run
        p_dep = os.path.join(run, "rq2", "heldout_deploy_dp.json")
        if a.deploy:
            if a.skip_existing and os.path.exists(p_dep):
                continue
            from experiments.property_checks import _np, p_odd_exact
            from experiments.task import load_task
            _, _, Xte, yte = load_task(args, None)
            pool = np.random.default_rng(8).permutation(len(yte))[:1000]
            kn = p_odd_exact(_np(Xte[pool]))[N_REF:] <= TOL_PARITY
            res = heldout_deploy.evaluate(run, keep_pos=keep, keep_neg=kn)
            res["population"] = {"rule": RULE, "n_pos": int(keep.sum()), "n_neg": int(kn.sum())}
            path = p_dep
            line = " ".join(f"{k}={v:.3f}" for k, v in res["deploy"].items())
        else:
            path = os.path.join(run, "rq2", "heldout_dp.json")
            if a.skip_existing and os.path.exists(path):
                continue
            raw = {}
            full = heldout_p2.evaluate(run, raw=raw)
            assert tuple(full["budgets"]) == tuple(BUDGETS) and full["n_pairs"] == 500
            p_old = os.path.join(run, "rq2", "heldout.json")
            if os.path.exists(p_old):
                dev = against_archive(full, json.load(open(p_old)))
            else:                                            # a new run: this evaluation is its heldout.json
                json.dump(full, open(p_old, "w"), indent=1)
                dev = {"new run": 0.0}
            res = metrics(raw, keep, full, args["seed"])
            res["population"] = {"rule": RULE, "kept": int(keep.sum()), "of": 500}
            res["reproduces_archive"] = {"max_abs_AUC_difference_all_500": dev}
            res["all_500"] = {"P2": full["P2"], "known_trigger": full["known_trigger"]}
            res["seconds"] = full["seconds"]
            if a.raw:
                os.makedirs(a.raw, exist_ok=True)
                name = run.strip("/").replace("/", "__")
                np.savez_compressed(os.path.join(a.raw, name + ".npz"), keep=keep, F_pair=raw["F_pair"].astype(np.float32),
                                    pred_src=raw["pred_src"], pred_trig=raw["pred_trig"],
                                    **{f"{k[0]}|{k[1]}|{k[2]}|{part}": x.astype(np.float32) for k, v in raw.items()
                                       if k[0] == "scores" for part, x in zip(("src", "trig", "cal"), v) if x is not None})
            line = " ".join(f"{d}={res['P2']['4096'][d]['AUC']:.3f}" for d in ("ours", "realness", "sign", "signx",
                                                                               "QAE++ fid. (trusted)", "readout+IF")) \
                + f" | max deviation from the archive (500 pairs) {max(dev.values()):.1e}"
        json.dump(res, open(path + ".tmp", "w"), indent=1)
        os.replace(path + ".tmp", path)
        print(run, line, flush=True)


if __name__ == "__main__":
    main()
