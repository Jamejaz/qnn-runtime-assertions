"""Export the exact evaluation splits of the study as index files, and check them against the archive.

Every split below is a deterministic function of the test labels and a fixed seed in the source code; this tool
recomputes each one with the same expressions and writes it to results/aggregate/splits/, so a reader can use the
splits without running the study code. Where an archived per-run file records a split, the recomputed one is
compared with it.

  poolA          np.random.default_rng(8).permutation(n_test)[:1000]       (rq2_controls.build_sets)
                 [:300] fit, [300:400] calibrate, [400:] 600 deployment negatives; trusted set = [:400]
  pool0          np.random.default_rng(7).permutation(class-0 test indices) (P1/C0 trusted target-class set)
  P2 sources     MNIST: default_rng(12).permutation(non-target test indices outside poolA)[:1000]
                 Ising: 500 fresh ferromagnetic ground states, g = default_rng(2027).uniform(0, 1, 500)
                 (heldout_p2.heldout_sources)
  QAE++ k check  MNIST: 1,000 test indices outside poolA and the P2 sources, default_rng(33)
                 Ising: 1,000 fresh labelled states, default_rng(2031) (qae_k_reselect.validation_set)
  dose pools     dose_response_run.split_pools(yte, frac=0.3, seed=11): stratified, disjoint Dc and Du

Indices refer to the test set as load_task returns it (MNIST digits 0-3 in file order; Ising test set of
tim_n8_5000_1000_s0.npz). Run from a folder that contains data/ and runs/ (the weights are not needed):

    PYTHONPATH=src python tools/export_splits.py --out results/aggregate/splits
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os

import numpy as np

from experiments.dose_response_run import split_pools
from experiments.task import load_task


def mnist_like_splits(yte: np.ndarray, target: int = 0) -> dict:
    permA = np.random.default_rng(8).permutation(len(yte))[:1000]
    perm0 = np.random.default_rng(7).permutation(np.where(yte == target)[0])
    out = {"poolA": permA, "poolA_fit": permA[:300], "poolA_calibrate": permA[300:400],
           "poolA_deployment_negatives": permA[400:], "trusted_target_class_pool0": perm0}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/aggregate/splits")
    ap.add_argument("--check-runs", nargs="*", default=["runs/rq1/qnn1_d10_p10_s0", "runs/rq1/tim_qnn2_d10_p10_s0"])
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    record = {"files": {}, "checks": {}}

    def save(name: str, arr, note: str):
        arr = np.asarray(arr)
        path = os.path.join(a.out, name + (".csv" if arr.dtype.kind in "iu" else ".csv"))
        fmt = "%d" if arr.dtype.kind in "iu" else "%.17g"
        np.savetxt(path, arr, fmt=fmt, header=note, comments="# ")
        record["files"][os.path.basename(path)] = {"n": int(arr.size), "note": note,
                                                   "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()}

    for data in ("mnist", "tim"):
        _, _, _, yte = load_task({"data": data}, "data")
        yte = np.asarray(yte)
        tag = "mnist" if data == "mnist" else "ising"
        s = mnist_like_splits(yte)
        for k, v in s.items():
            save(f"{tag}_{k}", v, f"{tag}: {k}; indices into the {len(yte)}-state test set")
        dc, du = split_pools(yte)
        save(f"{tag}_dose_Dc_trusted", dc, f"{tag}: dose-response trusted pool Dc, split_pools(seed=11)")
        save(f"{tag}_dose_Du_suspect", du, f"{tag}: dose-response suspect pool Du, split_pools(seed=11)")
        record["checks"][f"{tag}_dose_pool_sizes"] = {
            "Dc": int(len(dc)), "Du": int(len(du)), "disjoint": not np.intersect1d(dc, du).size,
            "Dc_per_class": {int(c): int((yte[dc] == c).sum()) for c in np.unique(yte)},
            "Du_per_class": {int(c): int((yte[du] == c).sum()) for c in np.unique(yte)}}
        if data == "mnist":
            cand = np.setdiff1d(np.where(yte != 0)[0], s["poolA"])
            held = np.random.default_rng(12).permutation(cand)[:1000]
            save("mnist_p2_sources", held, "mnist: P2 held-out sources (non-target test states outside poolA)")
            free = np.setdiff1d(np.arange(len(yte)), np.union1d(s["poolA"], held))
            val = np.sort(np.random.default_rng(33).choice(free, 1000, replace=False))
            save("mnist_qae_k_validation", val, "mnist: QAE++ latent-size validation states (outside poolA and P2)")
            record["checks"]["mnist_disjoint_poolA_p2_qae"] = (
                not np.intersect1d(s["poolA"], held).size and not np.intersect1d(val, np.union1d(s["poolA"], held)).size)
        else:
            g = np.random.default_rng(2027).uniform(0, 1, 500)
            save("ising_p2_sources_g", g, "ising: transverse-field values g of the 500 fresh ferromagnetic P2 sources")
            r = np.random.default_rng(2031)
            gv = np.r_[r.uniform(0, 1, 500), r.uniform(1, 2, 500)]
            save("ising_qae_k_validation_g", gv, "ising: g of the 1,000 fresh QAE++ validation states (label 1 if g<1)")

    # agreement with what the archived runs recorded
    for run in a.check_runs:
        h = json.load(open(os.path.join(run, "rq2", "heldout.json")))
        info = h.get("source_info", {})
        if "test_index" in info:
            ref = np.loadtxt(os.path.join(a.out, "mnist_p2_sources.csv"), dtype=int)
            record["checks"][run + ":p2_sources_equal_archive"] = bool(np.array_equal(ref, np.asarray(info["test_index"])))
        elif "g" in info:
            ref = np.loadtxt(os.path.join(a.out, "ising_p2_sources_g.csv"))
            record["checks"][run + ":p2_sources_equal_archive"] = bool(np.array_equal(ref, np.asarray(info["g"])))
        dr = os.path.join(run, "rq2", "dose_response.json")
        if os.path.exists(dr):
            d = json.load(open(dr))
            st = d.get("setup", {})
            record["checks"][run + ":dose_pool_sizes_archive"] = {k: st[k] for k in st if k in ("Dc", "Du", "N", "K")}
    json.dump(record, open(os.path.join(a.out, "splits_record.json"), "w"), indent=1)
    print(json.dumps(record["checks"], indent=1))


if __name__ == "__main__":
    main()
