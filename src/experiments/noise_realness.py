"""Realness test under noise.

The realness test (experiments.realness_null) assumes that a clean input is a real state, so every Pauli string with
an odd number of Y's has expectation 0. Noise on the delivered copies, or on the defender's readout, can change that.
What theory predicts (each statement is checked numerically here):
  * Channels whose Kraus operators are real matrices map real density matrices to real ones (K rho K^T is real):
    depolarizing (the Y Kraus term gives Y rho Y^dagger, also real), amplitude damping, dephasing (phase flip).
    Clean inputs stay real, so the null of the test still holds and the false-positive rate stays at alpha; only
    power falls, because noise shrinks the odd-Y expectations of triggered states.
  * Symmetric readout bit flips (probability q per measured bit) multiply every k-local estimate's mean by (1-2q)^k,
    so <P_odd-Y> stays 0 on clean inputs, and leave E[x_P^2] = 3^k unchanged: calibrated, lower power.
  * A coherent over-rotation RZ(eps) on every qubit is a complex unitary: it turns X into cos(eps) X + sin(eps) Y,
    so a clean state acquires <Y> = sin(eps) <X> != 0, and the test should start flagging clean inputs.
Noise acts independently on every qubit of every delivered copy, before the defender's random-Pauli measurement;
mixed states are sampled exactly by drawing one Kraus outcome per copy (quantum trajectories). Strengths are a sweep
(1% and 5% per qubit; eps = 0.01, 0.05, 0.1 rad), not a claim about any particular device.

Sets (seed-0 runs): clean MNIST test states (all classes), clean Ising test states, and the triggered versions of
MNIST source images (published trigger; full trigger at F* = 0.9) and of Ising states (published trigger).

    python -m experiments.noise_realness --out runs/noise_realness.json   (then: --report > runs/noise_realness.md)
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
from defenses.shadows import ROTATIONS
from experiments.metrics import auc
from experiments.realness_null import realness_test
from experiments.task import load_task
from models import simulator as sim

N = 8
_I = np.eye(2)
_X = np.array([[0, 1], [1, 0]])
_Y = np.array([[0, -1j], [1j, 0]])
_Z = np.diag([1, -1])
PAULIS = torch.tensor(np.stack([_I, _X, _Y, _Z]), dtype=sim.CDTYPE)

NOISES = [("none", 0.0)] + [(k, v) for k in ("depolarizing", "amplitude damping", "dephasing", "readout flip")
                            for v in (0.01, 0.05)] + [("coherent RZ (rad)", v) for v in (0.01, 0.05, 0.1)]
RUNS = {"mnist published": "runs/rq1/qnn1_d10_p10_s0", "mnist full F*=0.9": "runs/rq3/qnn1_d10_p10_s0_full_F0.9",
        "ising published": "runs/rq1/tim_qnn2_d10_p10_s0"}


def _apply_1q_rows(st: torch.Tensor, U: torch.Tensor, q: int, n: int = N) -> torch.Tensor:
    """Apply a different 2x2 matrix U[r] to qubit q of every row r (qubit 0 = most significant bit)."""
    R = st.shape[0]
    return torch.einsum("rij,rajc->raic", U, st.reshape(R, 2**q, 2, 2 ** (n - q - 1))).reshape(R, 2**n)


def apply_noise(st: torch.Tensor, kind: str, p: float, g: torch.Generator) -> torch.Tensor:
    """One trajectory of the per-qubit channel for every row (one row = one delivered copy)."""
    R = st.shape[0]
    if kind in ("none", "readout flip") or p == 0:
        return st
    if kind == "coherent RZ (rad)":  # deterministic unitary RZ(eps) = diag(e^{-i eps/2}, e^{i eps/2}) on every qubit
        U = torch.tensor(np.diag([np.exp(-0.5j * p), np.exp(0.5j * p)]), dtype=sim.CDTYPE).expand(R, 2, 2)
        for q in range(N):
            st = _apply_1q_rows(st, U, q)
        return st
    for q in range(N):
        u = torch.rand(R, generator=g)
        if kind == "depolarizing":  # rho -> (1-p) rho + p I/2: with prob p, a uniformly random Pauli (I, X, Y or Z)
            idx = torch.where(u < p, torch.randint(0, 4, (R,), generator=g), torch.zeros(R, dtype=torch.long))
            st = _apply_1q_rows(st, PAULIS[idx], q)
        elif kind == "dephasing":   # phase flip: Z with probability p
            idx = torch.where(u < p, torch.full((R,), 3), torch.zeros(R, dtype=torch.long))
            st = _apply_1q_rows(st, PAULIS[idx], q)
        elif kind == "amplitude damping":  # K0 = diag(1, sqrt(1-p)), K1 = sqrt(p) |0><1|; outcome prob = ||K psi||^2
            v = st.reshape(R, 2**q, 2, 2 ** (N - q - 1))
            p1 = p * (v[:, :, 1].abs() ** 2).sum((1, 2))
            jump = u < p1
            k0 = v.clone()
            k0[:, :, 1] *= (1 - p) ** 0.5
            k1 = torch.zeros_like(v)
            k1[:, :, 0] = v[:, :, 1]
            new = torch.where(jump[:, None, None, None], k1, k0).reshape(R, 2**N)
            st = new / new.norm(dim=1, keepdim=True)
        else:
            raise ValueError(kind)
    return st


def noisy_shadows(states: torch.Tensor, S: int, kind: str, p: float, seed: int, chunk: int = 8192):
    """Random-Pauli snapshots of noisy copies: bits (N, S, n), recipes (N, S, n), bit 0 = +1 (as defenses.shadows)."""
    g = torch.Generator().manual_seed(seed)
    Ns = states.shape[0]
    recipes = torch.randint(0, 3, (Ns * S, N), generator=g)
    bits = torch.empty((Ns * S, N), dtype=torch.uint8)
    rots = torch.tensor(ROTATIONS, dtype=sim.CDTYPE)
    shifts = torch.arange(N - 1, -1, -1)
    for start in range(0, Ns * S, chunk):
        rows = torch.arange(start, min(start + chunk, Ns * S))
        st = apply_noise(states[rows // S].clone(), kind, p, g)
        rec = recipes[rows]
        for q in range(N):
            st = _apply_1q_rows(st, rots[rec[:, q]], q)
        probs = st.abs() ** 2
        idx = torch.multinomial(probs / probs.sum(1, keepdim=True), 1, generator=g).squeeze(1)
        b = ((idx[:, None] >> shifts) & 1).to(torch.uint8)
        if kind == "readout flip" and p > 0:
            b ^= (torch.rand(b.shape, generator=g) < p).to(torch.uint8)
        bits[rows] = b
    return bits.reshape(Ns, S, N).numpy(), recipes.reshape(Ns, S, N).to(torch.uint8).numpy()


def build_sets(n_per: int, data_root=None) -> dict:
    out = {}
    for name, run in RUNS.items():
        args = json.load(open(os.path.join(run, "results.json")))["args"]
        _, _, Xte, yte = load_task(args, data_root)
        g = np.random.default_rng(5)
        data = name.split()[0]
        if f"clean {data}" not in out:
            out[f"clean {data}"] = Xte[np.sort(g.permutation(len(yte))[:n_per])]
        src = np.sort(np.random.default_rng(6).permutation(np.flatnonzero(yte != args["target"]))[:n_per])
        with torch.no_grad():
            out[f"triggered, {name}"] = batched(load_generator(os.path.join(run, "generator.pt")), Xte[src])
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--n-per-set", type=int, default=300)
    ap.add_argument("--copies", type=int, nargs="*", default=[1024, 4096])
    ap.add_argument("--data-root", default=None)
    ap.add_argument("--out", default="runs/noise_realness.json")
    ap.add_argument("--report", action="store_true", help="print the markdown summary of --out and exit")
    a = ap.parse_args(argv)
    if a.report:
        return report(json.load(open(a.out)))
    t0 = time.time()
    sets = build_sets(a.n_per_set, a.data_root)
    Smax = max(a.copies)
    res = {"setup": {"n_per_set": a.n_per_set, "copies": a.copies, "sets": list(sets), "runs": RUNS,
                     "noises": NOISES, "paulis": "40 odd-Y 1- and 2-local Paulis on ring pairs (as realness_null)"},
           "results": {}}
    if os.path.exists(a.out):  # resume: keep finished noise settings (the script saves after each one)
        res["results"] = json.load(open(a.out)).get("results", {})
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    for kind, p in NOISES:
        key = f"{kind}={p}"
        if key in res["results"] and len(res["results"][key]) == len(sets):
            continue
        res["results"][key] = {}
        for j, (name, X) in enumerate(sets.items()):
            bits, rec = noisy_shadows(X, Smax, kind, p, seed=1000 + j)
            row = {}
            for S in a.copies:
                U, z, pv = realness_test(bits, rec, S)
                row[str(S)] = {"U": U.tolist(), "p": pv.tolist(), "z_mean": float(z.mean()), "z_sd": float(z.std()),
                               "reject_0.05": float((pv < 0.05).mean()), "reject_0.01": float((pv < 0.01).mean())}
            res["results"][key][name] = row
        print(f"{key}: " + "; ".join(f"{n} {res['results'][key][n][str(Smax)]['reject_0.05']:.3f}" for n in sets)
              + f"  ({time.time() - t0:.0f} s)", flush=True)
        json.dump(res, open(a.out + ".tmp", "w"))
        os.replace(a.out + ".tmp", a.out)
    res["setup"]["seconds"] = round(time.time() - t0)
    json.dump(res, open(a.out + ".tmp", "w"))
    os.replace(a.out + ".tmp", a.out)
    print("saved", a.out)


def report(res: dict):
    sets, copies = res["setup"]["sets"], res["setup"]["copies"]
    clean = [s for s in sets if s.startswith("clean")]
    trig = [s for s in sets if s.startswith("triggered")]
    L = ["# Realness test under noise", "",
         f"{res['setup']['n_per_set']} inputs per set (seed-0 runs); noise on every qubit of every delivered copy "
         "(readout flip: on every measured bit). Rejection rate at α = 0.05 = false-positive rate on clean sets, "
         "true-positive rate on triggered sets. AUC = clean vs triggered of the same data set, by the realness "
         "score U. Theory: real Kraus channels and symmetric readout flips keep clean states' odd-Y expectations at 0 "
         "(false-positive rate stays near 0.05); a coherent Z over-rotation does not.", ""]
    for S in copies:
        L += [f"## {S} copies", "",
              "| Noise | strength | " + " | ".join(f"FPR {c.replace('clean ', '')}" for c in clean) + " | "
              + " | ".join(f"TPR {t.replace('triggered, ', '')}" for t in trig) + " | "
              + " | ".join(f"AUC {t.replace('triggered, ', '')}" for t in trig) + " |",
              "|---|---|" + "---|" * (len(clean) + 2 * len(trig))]
        for key, r in res["results"].items():
            kind, p = key.rsplit("=", 1)
            cells = []
            for c in clean:  # false-positive rate with its Wilson 95% interval (n inputs per set)
                pv = np.asarray(r[c][str(S)]["p"])
                lo, hi = stats.binomtest(int((pv < 0.05).sum()), len(pv)).proportion_ci(method="wilson")
                cells.append(f"{(pv < 0.05).mean():.3f} [{lo:.3f}, {hi:.3f}]")
            cells += [f"{r[t][str(S)]['reject_0.05']:.3f}" for t in trig]
            for t in trig:
                c = "clean " + t.split(", ")[1].split()[0]
                y = np.r_[np.zeros(len(r[c][str(S)]["U"])), np.ones(len(r[t][str(S)]["U"]))]
                cells.append(f"{auc(y.astype(bool), np.r_[r[c][str(S)]['U'], r[t][str(S)]['U']]):.3f}")
            L.append(f"| {kind} | {p} | " + " | ".join(cells) + " |")
        L.append("")
    L += ["Null checks on clean sets, 4,096 copies: z = standardized statistic (about 0 and 1 when the null holds); "
          "KS = Kolmogorov-Smirnov test of the p-values against uniform (a small value = miscalibrated).", ""]
    for key, r in res["results"].items():
        Sx = str(max(copies))
        L.append(f"- {key}: " + "; ".join(
            f"{c}: z {r[c][Sx]['z_mean']:+.2f} ± {r[c][Sx]['z_sd']:.2f}, KS p = "
            f"{stats.kstest(np.asarray(r[c][Sx]['p']), 'uniform').pvalue:.2g}" for c in clean))
    print("\n".join(L))


if __name__ == "__main__":
    main()
