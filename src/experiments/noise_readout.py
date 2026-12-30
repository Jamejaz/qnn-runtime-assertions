"""Property-based tests under asymmetric readout error, with and without readout twirling.
Reanalysis on the saved seed-0 runs; nothing is retrained.

Readout model, independently on every measured bit: a = P(read 1 | true 0), b = P(read 0 | true 1). With
outcome s = +1 for bit 0 and -1 for bit 1, E[s_read | s] = (1 - a - b) s + (b - a). So for a k-local Pauli
estimate the mean becomes sum over subsets T of the support of (1-a-b)^|T| (b-a)^(k-|T|) <P_T>:
  * realness test: an odd-Y string of a real state gets mean (b - a) (one-local Y) or (1-a-b)(b-a)<Z> + (b-a)^2
    (Y Z), which is not 0 when a != b, so the null of the test fails and false alarms grow with the copies;
    symmetric flips (a = b) keep the mean at 0 (noise_realness.py).
  * sign tests: <X_S> picks up terms with the sign of (b - a); for a > b clean states can read negative.
Readout twirling (an X gate before measurement with probability 1/2, undone on the recorded bit) turns the
error into a symmetric flip with probability (a + b)/2, which keeps both properties.

The shadow tests (realness, 16-string sign test) use the noise-free snapshots of noise_realness.noisy_shadows
(same seeds), to which each readout model is applied as independent bit flips: the rows differ only in readout.
The X-basis sign test applies the readout confusion matrix exactly to each state's X-basis outcome distribution
and samples m copies from it.

Sets: 300 clean MNIST and 300 clean Ising test states of all classes (the clean sets of noise_realness.py),
300 triggered MNIST states of the complex trigger at F* = 0.9 (realness power) and 300 of the real trigger at
F* = 0.75 (sign-test power), seed-0 runs.

    python -m experiments.noise_readout --out runs/noise_readout.json   (then: --report > runs/noise_readout.md)
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np
import torch
from scipy import stats

from attacks.qsuap import batched, load_generator
from experiments import global_x_sign as gx
from experiments.noise_realness import noisy_shadows
from experiments.realness_null import realness_test
from experiments.review_extras import MASK, X_STRINGS, sign_scores
from experiments.task import load_task

N = 8
READOUT = [("none", 0.0, 0.0, False), ("symmetric", 0.03, 0.03, False),
           ("asymmetric", 0.01, 0.03, False), ("asymmetric", 0.03, 0.01, False),
           ("asymmetric", 0.01, 0.05, False), ("asymmetric", 0.05, 0.01, False),
           ("twirled", 0.01, 0.05, True), ("twirled", 0.05, 0.01, True)]
RUNS = {"mnist": "runs/rq3/qnn1_d10_p10_s0_full_F0.9", "ising": "runs/rq1/tim_qnn2_d10_p10_s0"}
TRIG = {"triggered mnist complex F*=0.9": "runs/rq3/qnn1_d10_p10_s0_full_F0.9",
        "triggered mnist real F*=0.75": "runs/rq3/qnn1_d10_p10_s0_real_F0.75"}
QS16 = [[q for q in range(N) if S & MASK[q]] for S in X_STRINGS]


def build_sets(n_per: int, data_root=None) -> dict:
    out = {}
    for data, run in RUNS.items():                       # identical to the clean sets of noise_realness.py
        args = json.load(open(os.path.join(run, "results.json")))["args"]
        _, _, Xte, yte = load_task(args, data_root)
        out[f"clean {data}"] = Xte[np.sort(np.random.default_rng(5).permutation(len(yte))[:n_per])]
    for name, run in TRIG.items():
        args = json.load(open(os.path.join(run, "results.json")))["args"]
        _, _, Xte, yte = load_task(args, data_root)
        src = np.sort(np.random.default_rng(6).permutation(np.flatnonzero(yte != args["target"]))[:n_per])
        with torch.no_grad():
            out[name] = batched(load_generator(os.path.join(run, "generator.pt")), Xte[src])
    return out


def flip_bits(bits: np.ndarray, a: float, b: float, twirl: bool, rng) -> np.ndarray:
    """Recorded bits after readout error (and twirling): flip probability a for a physical 0, b for a physical 1."""
    if a == 0 and b == 0:
        return bits
    t = (rng.random(bits.shape) < 0.5).astype(np.uint8) if twirl else np.zeros_like(bits)
    phys = bits ^ t
    u = rng.random(bits.shape)
    flip = np.where(phys == 0, u < a, u < b).astype(np.uint8)
    return bits ^ flip                                    # = (phys ^ flip) ^ t


def shadow_sign(bits: np.ndarray, rec: np.ndarray, budgets):
    """16-string sign test of review_extras.py computed from snapshot bits and recipes (recipe 0 = X basis)."""
    sums = np.zeros((len(bits), len(budgets), 16))
    cnts = np.zeros_like(sums)
    idx = np.array(budgets) - 1
    for j, qs in enumerate(QS16):
        inA = np.all(rec[:, :, qs] == 0, axis=2)
        val = np.where(inA, 3.0 ** len(qs) * np.prod(1 - 2 * bits[:, :, qs].astype(float), axis=2), 0.0)
        sums[:, :, j] = np.cumsum(val, axis=1)[:, idx]
        cnts[:, :, j] = np.cumsum(inA, axis=1)[:, idx]
    return sign_scores(sums, cnts, budgets)


def confuse(p: np.ndarray, a: float, b: float, twirl: bool) -> np.ndarray:
    """Exact recorded-outcome distribution: per-qubit confusion A[read, true] on each row of p (qubit 0 = MSB)."""
    if twirl:
        a = b = (a + b) / 2
    A = np.array([[1 - a, b], [a, 1 - b]])
    t = p.reshape((len(p),) + (2,) * N)
    for q in range(N):
        t = np.moveaxis(np.tensordot(A, t, axes=([1], [q + 1])), 0, q + 1)
    return t.reshape(len(p), -1)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-per-set", type=int, default=300)
    ap.add_argument("--copies", type=int, nargs="*", default=[1024, 4096])
    ap.add_argument("--data-root", default=None)
    ap.add_argument("--out", default="runs/noise_readout.json")
    ap.add_argument("--report", action="store_true")
    a_ = ap.parse_args(argv)
    if a_.report:
        return report(json.load(open(a_.out)))
    t0 = time.time()
    sets = build_sets(a_.n_per_set, a_.data_root)
    Smax = max(a_.copies)
    res = {"setup": {"n_per_set": a_.n_per_set, "copies": a_.copies, "sets": list(sets), "runs": {**RUNS, **TRIG},
                     "readout": READOUT}, "results": {}}
    for j, (name, X) in enumerate(sets.items()):
        bits0, rec = noisy_shadows(X, Smax, "none", 0.0, seed=2000 + j)
        px = gx.xdist(np.asarray(X.numpy() if hasattr(X, "numpy") else X))
        for i, (kind, a, b, tw) in enumerate(READOUT):
            key = f"{kind} a={a} b={b}"
            rng = np.random.default_rng(3000 + 100 * j + i)
            bits = flip_bits(bits0, a, b, tw, rng)
            ss, sp = shadow_sign(bits, rec, a_.copies)
            pr = confuse(px, a, b, tw)
            ex = pr @ gx.SIGN.T
            gcounts = gx.nested_counts(pr, a_.copies, rng)
            row = {"exact_neg_any255": float((ex.min(1) < -1e-12).mean()), "exact_min": float(ex.min())}
            for k, S in enumerate(a_.copies):
                U, z, pv = realness_test(bits, rec, S)
                gs, gp = gx.scores(gcounts[k], S)
                row[str(S)] = {"realness": {"U": U.tolist(), "p": pv.tolist()},
                               "sign": {"score": ss[:, k].tolist(), "p": sp[:, k].tolist()},
                               "signx": {"score": gs.tolist(), "p": gp.tolist()}}
            res["results"].setdefault(key, {})[name] = row
            r4 = row[str(Smax)]
            print(f"{name} | {key}: reject realness {np.mean(np.array(r4['realness']['p']) < 0.05):.3f}, "
                  f"sign {np.mean(np.array(r4['sign']['p']) < 0.05):.3f}, X-basis {np.mean(np.array(r4['signx']['p']) < 0.05):.3f}; "
                  f"exact negative {row['exact_neg_any255']:.3f}  ({time.time() - t0:.0f} s)", flush=True)
    res["setup"]["seconds"] = round(time.time() - t0)
    os.makedirs(os.path.dirname(a_.out) or ".", exist_ok=True)
    json.dump(res, open(a_.out + ".tmp", "w"))
    os.replace(a_.out + ".tmp", a_.out)
    print("saved", a_.out)


def report(res: dict):
    S = str(max(res["setup"]["copies"]))
    rej = lambda r, t: np.asarray(r[S][t]["p"]) < 0.05

    def cell(r, t):
        k = rej(r, t)
        lo, hi = stats.binomtest(int(k.sum()), len(k)).proportion_ci(method="wilson")
        return f"{k.mean():.3f} [{lo:.3f}, {hi:.3f}]"

    L = ["# Property-based tests under readout error", "",
         f"{res['setup']['n_per_set']} inputs per set, {S} copies; rejection rate at α = 0.05 with Wilson 95% "
         "interval (false-positive rate on clean sets, true-positive rate on triggered sets). a = P(read 1 | 0), "
         "b = P(read 0 | 1); twirled: random X before measurement, undone on the recorded bit. "
         "Exact neg.: share of clean states whose recorded X-basis distribution gives some <X_S> < 0.", "",
         "| Readout | a | b | Realness FPR MNIST | Realness FPR Ising | Sign FPR MNIST | Sign FPR Ising | "
         "X-basis FPR MNIST | X-basis FPR Ising | Exact neg. MNIST | Exact neg. Ising | Realness TPR (complex 0.9) | "
         "Sign TPR (real 0.75) | X-basis TPR (real 0.75) |", "|---" * 14 + "|"]
    for key, r in res["results"].items():
        kind, a, b = key.split(" ")
        cm, ci = r["clean mnist"], r["clean ising"]
        tc, tr = r["triggered mnist complex F*=0.9"], r["triggered mnist real F*=0.75"]
        L.append(f"| {kind} | {a[2:]} | {b[2:]} | " + " | ".join(
            [cell(cm, "realness"), cell(ci, "realness"), cell(cm, "sign"), cell(ci, "sign"), cell(cm, "signx"),
             cell(ci, "signx"), f"{cm['exact_neg_any255']:.3f}", f"{ci['exact_neg_any255']:.3f}",
             f"{rej(tc, 'realness').mean():.3f}", f"{rej(tr, 'sign').mean():.3f}", f"{rej(tr, 'signx').mean():.3f}"]) + " |")
    print("\n".join(L))


if __name__ == "__main__":
    main()
