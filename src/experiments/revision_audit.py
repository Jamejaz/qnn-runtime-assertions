"""Checks of the saved runs that the article relies on. Saved runs only; nothing retrained.

A  Two-state counterexamples to a naive sign test, computed exactly.
B  Clean Ising states are non-negative (minimum amplitude, negative X-strings, small-g range).
C  Absolute accuracies, ASR, transfer and fidelity quantiles from each run's results.json; victim's
   target-class rate on clean non-target test inputs (the base rate ASR should be read against) and per-class recall.
D  Provenance of the P2 pairs (training-pool indices, inside the generator's fitting pool) and mean
   trigger fidelity on the P2 sources versus on held-out test inputs; exact duplicates between P2 sources and the
   trusted/deployment test states.
E  False-positive rate of the union of the three property tests on clean inputs (noise_readout.json, no noise).

    python -m experiments.revision_audit --out ../results/qip_journal/revision_audit.json
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os

import numpy as np
import torch

from attacks.qsuap import batched, fidelities, load_generator, predict
from experiments import global_x_sign as gx
from experiments.rq2_controls import build_sets, odd_y_paulis
from experiments.task import load_task, make_model

N = 8
I2 = np.eye(2)
PX = np.array([[0, 1], [1, 0]], complex)
PY = np.array([[0, -1j], [1j, 0]])
PZ = np.diag([1.0, -1.0]).astype(complex)
PAULI = {0: PX, 1: PY, 2: PZ}


def pauli_op(qubits, bases):
    ops = [I2] * N
    for q, b in zip(qubits, bases):
        ops[q] = PAULI[b]
    out = ops[0]
    for o in ops[1:]:
        out = np.kron(out, o)
    return out


def counterexamples():
    ghz_i = np.zeros(2**N, complex)
    ghz_i[0], ghz_i[-1] = 1 / np.sqrt(2), 1j / np.sqrt(2)
    odd = [float(np.real(np.vdot(ghz_i, pauli_op(q, b) @ ghz_i))) for q, b in odd_y_paulis()]
    # can a global phase make it real? needs psi(1..1)/psi(0..0) real
    ratio = ghz_i[-1] / ghz_i[0]
    two = np.zeros(2**N)
    two[[0b00000000, 0b01000000, 0b10000000, 0b11000000]] = [0.5, 0.5, 0.5, -0.5]   # qubits 0,1 = MSBs
    xs = gx.xdist(two[None]) @ gx.SIGN.T
    return {"realness_counterexample": {"state": "(|0..0> + i|1..1>)/sqrt2", "n_odd_y": len(odd),
                                        "max_abs_odd_y": float(np.max(np.abs(odd))),
                                        "phase_ratio_is_real": bool(abs(ratio.imag) < 1e-12)},
            "sign_counterexample": {"state": "(|00>+|01>+|10>-|11>)/2 (x) |0>^6", "has_negative_amplitude": True,
                                    "min_X_string": float(xs.min()), "max_abs_X_string": float(np.abs(xs).max())}}


def ising_checks():
    from experiments.quantum_data import make_tim_dataset
    psi_tr, y_tr, g_tr, psi_te, y_te, g_te = make_tim_dataset(8, 5000, 1000, seed=0, cache_dir="data")
    allpsi = np.r_[psi_tr, psi_te]
    ex = gx.xdist(allpsi) @ gx.SIGN.T
    g = np.r_[g_tr, g_te]
    return {"n_states": int(len(allpsi)), "min_amplitude": float(allpsi.min()),
            "n_states_with_negative_X_string(<-1e-9)": int((ex.min(1) < -1e-9).sum()),
            "min_X_string": float(ex.min()), "min_g": float(g.min()), "n_g_below_0.05": int((g < 0.05).sum()),
            "n_g_below_0.01": int((g < 0.01).sum())}


def sha(v: np.ndarray) -> str:
    return hashlib.sha1(np.round(np.asarray(v), 10).tobytes()).hexdigest()


def run_checks(run: str) -> dict:
    res = json.load(open(os.path.join(run, "results.json")))
    args, att = res["args"], res["attack"]
    args["_run"] = run
    t = args["target"]
    Xtr, ytr, Xte, yte = load_task(args)
    victim = make_model(args)
    victim.load_state_dict(torch.load(os.path.join(run, "victim.pt")))
    victim.eval()
    pred = predict(victim, Xte)
    nt = yte != t
    recall = {int(c): float(np.mean(pred[yte == c] == c)) for c in np.unique(yte)}
    sets, ix = build_sets(args, 1000, 1000, 400, None)
    gen = ix["gen"]
    src = sets["src"]
    fid_src = np.asarray(fidelities(src, sets["trig"]), dtype=float)
    pos_idx = ix["pos_idx"]
    # P2 sources are training indices of non-target samples (the generator's fitting pool is Xtr[ytr != t])
    in_gen_pool = float(np.mean(ix["ytr"][pos_idx] != t))
    h_src = {sha(v) for v in _np(src)}
    h_test = {sha(v) for v in _np(sets["poolA"])}
    return {"run": run, "data": args.get("data", "mnist"), "seed": args["seed"],
            "clean_model_CA": att["clean_model_CA"], "victim_CA": att["victim_CA"], "victim_ASR": att["victim_ASR"],
            "own_clean_model_fooling": att["clean_model_fooling_rate"],
            "fidelity_test_mean": att["trigger_fidelity_mean"], "fidelity_test_quantiles": att["trigger_fidelity_quantiles"],
            "victim_target_rate_on_clean_nontarget_test": float(np.mean(pred[nt] == t)),
            "victim_recall_by_class": recall,
            "n_test_nontarget": int(nt.sum()),
            "P2_n_pairs": int(len(pos_idx)), "P2_sources_in_generator_fit_pool": in_gen_pool,
            "P2_triggered_in_victim_training_set": True,
            "fidelity_P2_sources_mean": float(fid_src.mean()),
            "exact_duplicates_P2src_vs_poolA": int(len(h_src & h_test))}


def _np(x):
    return x.numpy() if torch.is_tensor(x) else np.asarray(x)


def union_fpr():
    ro = json.load(open("runs/noise_readout.json"))
    row = ro["results"]["none a=0.0 b=0.0"]
    out = {}
    for s in ("clean mnist", "clean ising"):
        p = {k: np.asarray(row[s]["4096"][k]["p"]) for k in ("realness", "sign", "signx")}
        anyrej = (p["realness"] < 0.05) | (p["sign"] < 0.05) | (p["signx"] < 0.05)
        bonf = (p["realness"] < 0.05 / 3) | (p["sign"] < 0.05 / 3) | (p["signx"] < 0.05 / 3)
        out[s] = {"n": int(len(anyrej)), "each": {k: float(np.mean(v < 0.05)) for k, v in p.items()},
                  "union_at_0.05_each": float(anyrej.mean()), "union_bonferroni_0.05/3": float(bonf.mean())}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="../results/qip_journal/revision_audit.json")
    a = ap.parse_args(argv)
    runs = sorted(os.path.dirname(os.path.dirname(f)) for f in glob.glob("runs/*/*/rq2/review_extras.json"))
    out = {"A_counterexamples": counterexamples(), "B_ising": ising_checks(), "E_union_fpr": union_fpr(), "C_D_runs": []}
    for r in runs:
        out["C_D_runs"].append(run_checks(r))
        print(r, "done", flush=True)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(out, open(a.out, "w"), indent=1)
    return out


if __name__ == "__main__":
    main()
