"""Tests for experiments/heldout_p2.py.

1. The held-out MNIST sources are non-target test states outside poolA, with no exact copy in the training set
   (the generator's fitting pool and the victim's training set are both drawn from it) or in poolA.
2. The fresh Ising sources are ferromagnetic (g < 1) ground states whose g values differ from every training and
   test value, real and non-negative like the data set.
3. With the original P2 pairs, the driver reproduces the saved P2 numbers of controls.json,
   controls_baselines.json, review_extras.json, global_x.json and helstrom.json (slow: about 6 minutes; reads
   RUN/rq2/heldout_original.json when it exists). Exactly (1e-6) for realness, both sign tests, QAE++ and the
   known-trigger reference. The three isolation-forest scores were saved on LUMI (python 3.12, torch 2.15, numpy
   2.5.5, AMD EPYC); here they reproduce to 0.002 AUC: small floating-point differences in the features and the
   readout samples move a few points across isolation-forest splits (first check, 22 Dec: largest difference 0.0014,
   readout + IF at 256 copies; shadow + IF at most 0.00017). In the batch environment of the held-out runs (BLAS
   limited to one thread), float summation order also moves near-tied realness and QAE++ full scores, by at most
   3.3e-5 and 6.9e-5 AUC (realness_null.py records the same effect, about 1e-4); the in-process check of 22 Dec,
   with default threads, was exact for both. So the non-forest tolerance is 1e-4.
Run from the repository root (the run folders are relative to it).
"""
import json
import os

import numpy as np
import pytest

from experiments.heldout_p2 import BUDGETS, evaluate, heldout_sources
from experiments.quantum_data import make_tim_dataset
from experiments.rq2_controls import OURS, REAL, build_sets

MNIST_RUN = "runs/rq3/qnn1_d10_p10_s0_real_F0.9"
ISING_RUN = "runs/rq3/tim_qnn2_d10_p10_s0_real_F0.99"
P2 = "P2 trigger only"
TOL = 1e-4                      # float summation order (see 3. above)
TOL_IF = 2e-3                   # isolation-forest scores, saved on another platform (see 3. above)
IF_SCORES = {"ours", "ours 1-qubit", "ours Z only", "readout+IF"}


def _args(run):
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    args["_run"] = run
    return args


def _keys(X):
    """Exact identity of each state (bytes of its complex64 amplitudes)."""
    a = np.ascontiguousarray(np.asarray(X.numpy() if hasattr(X, "numpy") else X).astype(np.complex64))
    return {r.tobytes() for r in a}


def test_mnist_sources_are_held_out():
    args = _args(MNIST_RUN)
    sets, ix = build_sets(args, 1000, 1000, 400, None)
    src, info = heldout_sources(args, ix)
    idx = np.array(info["test_index"])
    assert len(src) == len(idx) == 1000 and len(set(idx)) == 1000
    assert not set(idx) & set(ix["permA"].tolist())
    assert np.all(ix["yte"][idx] != args["target"])
    ks = _keys(src)
    assert not ks & _keys(ix["Xtr"]), "a held-out source is an exact copy of a training state"
    assert not ks & _keys(sets["poolA"]), "a held-out source is an exact copy of a poolA state"


def test_ising_sources_are_fresh():
    args = _args(ISING_RUN)
    sets, ix = build_sets(args, 1000, 1000, 400, None)
    src, info = heldout_sources(args, ix)
    g = np.array(info["g"])
    assert len(src) == 500 and np.all((g > 0) & (g < 1))
    _, _, g_tr, _, _, g_te = make_tim_dataset(8, 5000, 1000, seed=0, cache_dir="data")
    assert np.min(np.abs(g[:, None] - np.r_[g_tr, g_te][None, :])) > 0
    a = np.asarray(src.numpy())
    assert np.allclose(np.linalg.norm(a, axis=1), 1, atol=1e-5)
    assert np.abs(a.imag).max() < 1e-7 and a.real.min() > -1e-6       # real, non-negative (Perron-Frobenius)
    assert not _keys(src) & (_keys(ix["Xtr"]) | _keys(ix["Xte"]))


@pytest.mark.slow
def test_original_pairs_reproduce_saved_p2():
    cached = os.path.join(MNIST_RUN, "rq2", "heldout_original.json")
    res = json.load(open(cached)) if os.path.exists(cached) else evaluate(MNIST_RUN, "original")
    d = os.path.join(MNIST_RUN, "rq2")
    ctrl = json.load(open(os.path.join(d, "controls.json")))["results"]
    base = json.load(open(os.path.join(d, "controls_baselines.json")))["results"]
    rx = json.load(open(os.path.join(d, "review_extras.json")))
    gxs = json.load(open(os.path.join(d, "global_x.json")))["test"]
    hel = json.load(open(os.path.join(d, "helstrom.json")))["P2"]
    diffs = {}
    for m in map(str, BUDGETS):
        p = res["P2"][m]
        pairs = {"ours": ctrl[m][OURS][P2]["AUC"], "ours 1-qubit": ctrl[m]["1-qubit only"][P2]["AUC"],
                 "ours Z only": ctrl[m]["Z only"][P2]["AUC"], "realness": ctrl[m][REAL][P2]["AUC"],
                 "QAE++ fid. (trusted)": base[m]["QAE++ fidelity only [trusted set]"][P2]["AUC"],
                 "QAE++ full (trusted)": base[m]["QAE++ full score [trusted set]"][P2]["AUC"],
                 "readout+IF": base[m]["Readout + IF (output, clean reference)"][P2]["AUC"],
                 "sign": rx["sign_test"][m]["P2"]["AUC"], "signx": gxs[m]["P2"]}
        for det, saved in pairs.items():
            diffs[(det, m)] = abs(p[det]["AUC"] - saved)
    print("largest |AUC - saved|:", sorted(diffs.items(), key=lambda kv: -kv[1])[:5])
    bad = {k: v for k, v in diffs.items() if v > (TOL_IF if k[0] in IF_SCORES else TOL)}
    assert not bad, bad
    kt = res["known_trigger"]
    assert kt["copies_needed"] == rx["known_trigger"]["copies_needed"]
    assert abs(kt["AUC_exact_q"] - rx["known_trigger"]["AUC_exact_q"]) <= TOL
    assert abs(res["helstrom"]["fidelity_mean"] - hel["fidelity_mean"]) <= 1e-6
