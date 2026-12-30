"""Additional analyses of the finished runs (sign test, known-trigger reference, deployment check); nothing is retrained.

C  Sign test (the defender's answer to the real-gate trigger).
   Amplitude-encoded images (non-negative pixels) and ground states of the transverse-field Ising chain
   (stoquastic Hamiltonian, Perron-Frobenius) have non-negative amplitudes, so every X-string expectation
   <X_S> = sum_x psi(x) psi(x xor S) is >= 0 on a clean input. RY + CZ triggers can create negative amplitudes.
   Per input we estimate the 16 X-strings X_q and X_q X_{q+1} (ring pairs, as in the shadow features) from
   random-Pauli snapshots, form one-sided z-scores z_S = mean / standard error, and use
       score = -min_S z_S,    p = min(1, 16 * Phi(min_S z_S))      (Bonferroni over the 16 strings).
   No trusted data and no training. The snapshots are simulated exactly: a snapshot measures each qubit in
   X with probability 1/3; only those qubits enter an X-string estimate, and their joint outcome distribution
   is that of the state with H applied to them (the bases of the other qubits do not change it).

D  Known-trigger reference: a defender who knows the trigger ensemble but not the input.
   rho0 = mean clean source state, rho1 = mean triggered state, both fitted on one half of the P2 pairs;
   Pi = projector on the positive eigenspace of rho1 - rho0 (single-copy Helstrom measurement).
   On the other half, every copy is measured with {Pi, 1 - Pi}; score = number of Pi outcomes in m copies.
   This is an achievable strategy, so the copies it needs bound from above what an optimal known-trigger
   defender needs. Reported: single-copy trace distance (fit half) and its out-of-sample analogue, the exact
   AUC of the per-input probability q = <phi|Pi|phi> (m -> infinity), and AUC for m = 1, 2, 4, ..., 4096.

E  Deployment-style AUC: triggered inputs against clean test inputs of all classes that no
   detector was fitted on (poolA[n_ref:], 600 states). QAE++ (trusted set of all classes; fidelity and full
   score), readout + IF, and the sign test; with --full-shadows also shadow + IF and the realness test.

    python -m experiments.review_extras --run runs/rq3/qnn1_d10_p10_s0_real_F0.9 [--full-shadows]
Writes RUN/rq2/review_extras.json.
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np
import torch
from scipy.stats import norm

from attacks.qsuap import batched
from defenses import features, shadows
from defenses.anomaly import OneClassDetector
from defenses.qae import QAE, qae_scores
from defenses.shots import readout_shots
from experiments.metrics import auc, tpr_at_fpr
from experiments.rq2_controls import FEATS, OURS, PAIRS, build_sets, odd_y_paulis, realness_shadow
from experiments.task import make_model
from models import simulator as sim

N = 8
BUDGETS = [16, 64, 256, 1024, 4096]
MASK = [1 << (N - 1 - q) for q in range(N)]  # qubit 0 = most significant bit, as in the simulator
X_STRINGS = [MASK[q] for q in range(N)] + [MASK[a] | MASK[b] for a, b in PAIRS]
PARITY = np.array([bin(i).count("1") & 1 for i in range(2**N)])


def metrics(neg, pos) -> dict:
    y = np.r_[np.zeros(len(neg), bool), np.ones(len(pos), bool)]
    s = np.r_[neg, pos]
    return {"AUC": auc(y, s), "TPR@5%FPR": tpr_at_fpr(y, s)}


def _np(x):
    return x.numpy() if torch.is_tensor(x) else np.asarray(x)


def exact_x_strings(psi: np.ndarray) -> np.ndarray:
    """Exact <X_S> = Re sum_x conj(psi(x)) psi(x xor S) for the 16 strings; (n_states, 16)."""
    idx = np.arange(2**N)
    return np.stack([np.real(np.sum(np.conj(psi) * psi[:, idx ^ S], axis=1)) for S in X_STRINGS], axis=1)


def x_snapshot_sums(psi: np.ndarray, m: int, budgets, seed: int, batch: int = 50):
    """Signed sums and match counts of the 16 X-string estimators over the first S snapshots, S in budgets.

    Returns sums, counts with shape (n_states, len(budgets), 16)."""
    rng = np.random.default_rng(seed)
    D = 2**N
    w = np.array([3.0 ** bin(S).count("1") for S in X_STRINGS])
    Smask = np.array(X_STRINGS)
    out_s = np.zeros((len(psi), len(budgets), 16))
    out_c = np.zeros((len(psi), len(budgets), 16))
    bidx = np.array(budgets) - 1
    for b0 in range(0, len(psi), batch):
        st = psi[b0:b0 + batch].astype(np.complex128)
        B = len(st)
        T = st[:, None, :]  # (B, subsets so far, D); subset index bit order matches MASK
        for q in range(N):
            v = T.reshape(B, T.shape[1], 2**q, 2, 2 ** (N - q - 1))
            hv = np.stack([(v[..., 0, :] + v[..., 1, :]) / np.sqrt(2), (v[..., 0, :] - v[..., 1, :]) / np.sqrt(2)], axis=-2)
            T = np.stack([T, hv.reshape(B, T.shape[1], D)], axis=2).reshape(B, T.shape[1] * 2, D)
        P = np.abs(T) ** 2
        P /= P.sum(-1, keepdims=True)
        G = (np.cumsum(P, -1) + np.arange(D)[None, :, None]).reshape(B, D * D)
        Xq = rng.random((B, m, N)) < 1 / 3
        A = (Xq * np.array(MASK)).sum(-1)  # subset measured in X
        u = rng.random((B, m))
        flat = np.stack([np.searchsorted(G[i], A[i] + u[i]) for i in range(B)])
        bits = np.clip(flat - A * D, 0, D - 1)
        inA = (A[..., None] & Smask) == Smask  # (B, m, 16)
        par = PARITY[bits[..., None] & Smask]
        val = np.where(inA, w * (1 - 2 * par), 0.0)
        out_s[b0:b0 + B] = np.cumsum(val, axis=1)[:, bidx, :]
        out_c[b0:b0 + B] = np.cumsum(inA, axis=1)[:, bidx, :]
    return out_s, out_c


def sign_scores(sums, counts, budgets):
    """score = -min_S z_S and Bonferroni p-value, per input and budget; arrays (n_states, len(budgets))."""
    w2 = np.array([9.0 ** bin(S).count("1") for S in X_STRINGS])
    m = np.array(budgets, float)[None, :, None]
    mean = sums / m
    var = (counts * w2 / m - mean**2) * m / np.maximum(m - 1, 1)  # unbiased per-snapshot variance
    se = np.sqrt(np.maximum(var, 0) / m)
    z = np.where(se > 0, mean / np.where(se > 0, se, 1), np.where(mean < 0, -50.0, 0.0))
    zmin = np.clip(z.min(-1), -50, 50)
    p = np.minimum(1.0, 16 * norm.cdf(zmin))
    return -zmin, p


def known_trigger(src: np.ndarray, trig: np.ndarray, seed: int = 0, draws: int = 5):
    rng = np.random.default_rng(seed)
    n = len(src)
    perm = rng.permutation(n)
    fit, ev = perm[: n // 2], perm[n // 2:]
    rho0 = (src[fit].T @ np.conj(src[fit])) / len(fit)
    rho1 = (trig[fit].T @ np.conj(trig[fit])) / len(fit)
    vals, vecs = np.linalg.eigh(rho1 - rho0)
    V = vecs[:, vals > 0]
    q0 = np.sum(np.abs(np.conj(V.T) @ src[ev].T) ** 2, axis=0)
    q1 = np.sum(np.abs(np.conj(V.T) @ trig[ev].T) ** 2, axis=0)
    out = {"D1_fit": float(vals[vals > 0].sum()), "D1_eval": float(q1.mean() - q0.mean()),
           "AUC_exact_q": auc(np.r_[np.zeros(len(q0), bool), np.ones(len(q1), bool)], np.r_[q0, q1]), "AUC": {}}
    for j in range(13):
        mm = 2**j
        a = []
        for d in range(draws):
            g = np.random.default_rng(1000 * j + d)
            c0, c1 = g.binomial(mm, np.clip(q0, 0, 1)), g.binomial(mm, np.clip(q1, 0, 1))
            a.append(auc(np.r_[np.zeros(len(c0), bool), np.ones(len(c1), bool)], np.r_[c0, c1]))
        out["AUC"][str(mm)] = float(np.mean(a))
    need = [int(k) for k, v in out["AUC"].items() if v >= 0.95]
    out["copies_needed"] = min(need) if need else None
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--deploy", action="store_true", help="E for QAE++ and readout + IF")
    ap.add_argument("--full-shadows", action="store_true", help="E for shadow + IF and realness (implies --deploy)")
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    t0 = time.time()
    torch.set_num_threads(1)
    args = json.load(open(os.path.join(a.run, "results.json")))["args"]
    args["_run"] = a.run
    seed = args["seed"]
    sets, ix = build_sets(args, 1000, 1000, 400, None)
    sets = {k: _np(v).astype(np.complex128) for k, v in sets.items()}
    n_ref, n_fit = 400, 300
    dep = sets["poolA"][n_ref:]  # clean test states of all classes not used for any fit
    out = {"run": a.run, "setup": {"budgets": BUDGETS, "n_src": len(sets["src"]), "n_trig": len(sets["trig"]),
                                   "n_deploy_neg": len(dep), "x_strings": len(X_STRINGS)}}

    # ---------------- C: sign test
    ex = {k: exact_x_strings(sets[k]) for k in ("src", "trig", "poolA")}
    out["sign_exact"] = {k: {"frac_min_negative": float((v.min(1) < -1e-9).mean()), "min": float(v.min())}
                         for k, v in ex.items()}
    sc, pv = {}, {}
    for i, k in enumerate(("src", "trig", "poolA")):
        s, c = x_snapshot_sums(sets[k], max(BUDGETS), BUDGETS, seed=300 + i)
        sc[k], pv[k] = sign_scores(s, c, BUDGETS)
    out["sign_test"] = {}
    for j, S in enumerate(BUDGETS):
        out["sign_test"][str(S)] = {
            "P2": metrics(sc["src"][:, j], sc["trig"][:, j]),
            "deploy": metrics(sc["poolA"][n_ref:, j], sc["trig"][:, j]),
            "FPR_src@0.05": float((pv["src"][:, j] < 0.05).mean()),
            "FPR_clean_all@0.05": float((pv["poolA"][:, j] < 0.05).mean()),
            "TPR_trig@0.05": float((pv["trig"][:, j] < 0.05).mean())}
    t_c = time.time() - t0

    # ---------------- D: known-trigger reference
    out["known_trigger"] = known_trigger(sets["src"], sets["trig"], seed=seed)

    # ---------------- E: deployment-style AUC for the cheap per-input baselines
    if not (a.deploy or a.full_shadows):
        out["deploy"] = {S: {"Sign test": out["sign_test"][S]["deploy"]} for S in out["sign_test"]}
        return _finish(a, out, t0, t_c)
    victim = make_model(args)
    victim.load_state_dict(torch.load(os.path.join(a.run, "victim.pt")))
    victim.eval()
    T = {k: torch.as_tensor(sets[k]).to(sim.CDTYPE) for k in ("poolA", "trig")}
    rq2 = json.load(open(os.path.join(a.run, "rq2", "results.json")))
    k = rq2["setup"]["qae_k"]
    qae = QAE(N, k, 4)
    qae.load_state_dict(torch.load(os.path.join(a.run, "rq2", f"qae_trustedall_k{k}.pt")))
    with torch.no_grad():
        post = {x: batched(lambda z: victim.states(z)[0], T[x]) for x in T}
    dep_res = {}
    for S in BUDGETS:
        r = {}
        sq = {x: qae_scores(qae, victim, T[x], S, seed=17) for x in T}
        for part, label in (("fidelity", "QAE++ fidelity [trusted]"), ("full", "QAE++ full score [trusted]")):
            r[label] = metrics(sq["poolA"][part][n_ref:], sq["trig"][part])
        R = {x: readout_shots(victim, post[x], S, seed=5) for x in T}
        dA = OneClassDetector("iforest", seed=seed).fit(R["poolA"][:n_fit])
        r["Readout + IF"] = metrics(dA.score(R["poolA"][n_ref:]), dA.score(R["trig"]))
        r["Sign test"] = out["sign_test"][str(S)]["deploy"]
        dep_res[str(S)] = r
    if a.full_shadows:
        banks = {x: shadows.sample_shadows(sets[x], N, max(BUDGETS), seed=70 + i) for i, x in enumerate(("poolA", "trig"))}
        paulis = odd_y_paulis(PAIRS)
        bases, pairs = FEATS[OURS]
        for S in BUDGETS:
            fe = {x: shadows.estimate_local(banks[x][0][:, :S], banks[x][1][:, :S], PAIRS) for x in banks}
            F = {x: features.flatten(fe[x], bases, pairs=pairs) for x in banks}
            d = OneClassDetector("iforest", seed=seed).fit(F["poolA"][:n_fit])
            dep_res[str(S)]["Shadow + IF"] = metrics(d.score(F["poolA"][n_ref:]), d.score(F["trig"]))
            rr = {x: realness_shadow(banks[x][0], banks[x][1], S, paulis) for x in banks}
            dep_res[str(S)]["Realness test"] = metrics(rr["poolA"][n_ref:], rr["trig"])
    out["deploy"] = dep_res
    return _finish(a, out, t0, t_c)


def _finish(a, out, t0, t_c):
    out["seconds"] = {"sign_test": round(t_c, 1), "total": round(time.time() - t0, 1)}
    path = a.out or os.path.join(a.run, "rq2", "review_extras.json")
    json.dump(out, open(path, "w"), indent=1)
    print(a.run, f"{time.time() - t0:.0f}s",
          "sign P2@4096 %.3f deploy %.3f" % (out["sign_test"]["4096"]["P2"]["AUC"], out["sign_test"]["4096"]["deploy"]["AUC"]),
          "| known-trigger copies", out["known_trigger"]["copies_needed"], "D1 %.3f" % out["known_trigger"]["D1_eval"])


if __name__ == "__main__":
    main()
