"""Exact-property checks on the held-out P2 pairs. Saved models only.

Two trigger-blind per-input checks that test a property every clean input has exactly:
  Ising   parity check. The TFIM Hamiltonian commutes with P = X^(x8); its ground state for g > 0 has <P> = +1.
          Measure all qubits in the X basis; a copy is "odd" if it has an odd number of -1 outcomes.
          p_odd = (1 - Re<psi|P|psi>)/2, with P|i> = |255 - i>. Needs no trusted data.
  MNIST   blank-pixel check. B = pixels whose amplitude is zero in all 300 trusted images poolA[:300] (the fit set of
          the other trusted-set tests). Measure each copy in the computational basis; count outcomes in B.
          p_blank = sum_{i in B} |psi_i|^2.
Score of an input = number of event outcomes in m copies ~ Binomial(m, p). Everything is computed exactly from the
per-input binomials, so there is no sampling seed:
  AUC (ties 1/2)       between the clean sources and their triggered versions (P2 pairs of experiments.heldout_p2);
  copies to AUC 0.95   first budget on the study grid {16, 64, 256, 1024, 4096}, and first power of two;
  operating point      parity: reject on any odd outcome (exact level 0 for states with definite parity);
                       blank pixels: reject if the count exceeds the 95th percentile of the count distribution of
                       the 100 calibration states poolA[300:400] (as the other trusted-set tests); TPR on the
                       triggered states, FPR on the sources and on the 600 deployment negatives poolA[400:];
  readout error        per-bit asymmetric flips a = P(1|0), b = P(0|1) applied to the outcome distribution (X basis
                       for parity, computational basis for blank pixels); twirled readout = symmetric (a+b)/2. Under
                       readout error the parity rule "any odd" is replaced by the calibrated count threshold.
Clean-state diagnostics: number of clean states without definite parity (p_odd > 1e-6) in the sources and poolA.

    python -m experiments.property_checks --run RUN [RUN ...]       (from a folder with runs/ and data/)
Writes RUN/rq2/property_checks.json.
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import torch
from scipy.stats import binom

from attacks.qsuap import batched, fidelities, load_generator
from experiments.heldout_p2 import heldout_sources
from experiments.task import data_name, load_task

N = 8
BUDGETS = [16, 64, 256, 1024, 4096]
POW2 = [2 ** k for k in range(0, 15)]
READOUT = [("symmetric", 0.005, 0.005), ("symmetric", 0.01, 0.01), ("symmetric", 0.03, 0.03),
           ("asymmetric", 0.01, 0.03), ("asymmetric", 0.03, 0.01), ("asymmetric", 0.01, 0.05), ("asymmetric", 0.05, 0.01),
           ("twirled", 0.01, 0.05), ("twirled", 0.05, 0.01)]
NOISE_BUDGETS = [256, 1024, 4096]
_POP = np.array([bin(i).count("1") for i in range(2 ** N)])
ODD = _POP % 2 == 1


def _np(x):
    x = x.numpy() if torch.is_tensor(x) else np.asarray(x)
    x = x.astype(np.complex128)
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def pmf_mix(p, m):
    """Mixture over inputs of Binomial(m, p_i): pmf of the count of one input drawn at random."""
    k = np.arange(m + 1)
    return binom.pmf(k[None, :], m, np.clip(np.asarray(p, float), 0, 1)[:, None]).mean(0)


def auc_from_pmf(neg, pos):
    below = np.r_[0.0, np.cumsum(neg)[:-1]]
    return float(np.sum(pos * (below + 0.5 * neg)))


def auc_counts(p_neg, p_pos, m):
    return auc_from_pmf(pmf_mix(p_neg, m), pmf_mix(p_pos, m))


def first_reaching(p_neg, p_pos, grid, target=0.95):
    for m in grid:
        if auc_counts(p_neg, p_pos, m) >= target:
            return int(m)
    return None


def threshold_95(p_cal, m):
    """Smallest count t with P(count <= t) >= 0.95 under the calibration mixture: reject if count > t."""
    return int(np.searchsorted(np.cumsum(pmf_mix(p_cal, m)), 0.95))


def reject_rate(p, m, t):
    return float(binom.sf(t, m, np.clip(np.asarray(p, float), 0, 1)).mean())


def walsh_hadamard(psi):
    """H^(x8) applied to each row (amplitudes in the X basis)."""
    a = psi.reshape(len(psi), *([2] * N)).copy()
    for ax in range(1, N + 1):
        a0, a1 = np.take(a, 0, axis=ax), np.take(a, 1, axis=ax)
        a = np.stack([a0 + a1, a0 - a1], axis=ax) / np.sqrt(2)
    return a.reshape(len(psi), -1)


def readout(q, a, b):
    """Per-bit readout error on outcome distributions q (rows): observed = N^(x8) q with N = [[1-a, b], [a, 1-b]]."""
    M = np.array([[1 - a, b], [a, 1 - b]])
    t = q.reshape(len(q), *([2] * N))
    for ax in range(1, N + 1):
        t = np.moveaxis(np.tensordot(M, np.moveaxis(t, ax, 0), axes=(1, 0)), 0, ax)
    return t.reshape(len(q), -1)


def event_prob(psi, kind, blank=None, a=0.0, b=0.0):
    if kind == "parity":
        q = np.abs(walsh_hadamard(psi)) ** 2
        mask = ODD
    else:
        q = np.abs(psi) ** 2
        mask = blank
    if a or b:
        q = readout(q, a, b)
    return q[:, mask].sum(1)


def p_odd_exact(psi):
    return (1.0 - np.einsum("ij,ij->i", psi.conj(), psi[:, ::-1]).real) / 2.0


def evaluate(run: str) -> dict:
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    args["_run"] = run
    d = data_name(args)
    _, _, Xte, yte = load_task(args, None)
    yte = np.asarray(yte)
    permA = np.random.default_rng(8).permutation(len(yte))[:1000]
    src, info = heldout_sources(args, {"yte": yte, "permA": permA, "Xte": Xte})
    gen = load_generator(os.path.join(run, "generator.pt"))
    with torch.no_grad():
        trig = batched(gen, src)
    F = np.asarray(fidelities(src, trig), float)
    S, T, A = _np(src), _np(trig), _np(Xte[permA])
    kind = "parity" if d == "tim" else "blank pixels"
    blank = None
    out = {"run": run, "dataset": d, "check": kind, "n_pairs": int(len(S)), "fidelity_mean": float(F.mean())}
    if kind == "parity":
        pS, pT, pA = event_prob(S, kind), event_prob(T, kind), event_prob(A, kind)
        assert np.allclose(pS, p_odd_exact(S), atol=1e-9) and np.allclose(pT, p_odd_exact(T), atol=1e-9)
        out["clean_without_definite_parity"] = {"sources": int((pS > 1e-6).sum()), "poolA": int((pA > 1e-6).sum())}
    else:
        blank = (np.abs(A[:300]) ** 2).max(0) == 0
        pS, pT, pA = (event_prob(X, kind, blank) for X in (S, T, A))
        out["n_blank_pixels"] = int(blank.sum())
        out["clean_sources_with_blank_weight"] = int((pS > 0).sum())
    out["p_event"] = {"sources_mean": float(pS.mean()), "sources_max": float(pS.max()), "triggered_mean": float(pT.mean()),
                      "triggered_q05": float(np.quantile(pT, 0.05)), "triggered_median": float(np.median(pT))}
    out["AUC"] = {str(m): auc_counts(pS, pT, m) for m in BUDGETS}
    out["copies_to_095"] = {"grid": first_reaching(pS, pT, BUDGETS), "pow2": first_reaching(pS, pT, POW2)}
    op = {}
    for m in BUDGETS:
        if kind == "parity":
            op[str(m)] = {"rule": "any odd outcome", "TPR": reject_rate(pT, m, 0), "FPR_src": reject_rate(pS, m, 0),
                          "FPR_deploy": reject_rate(pA[400:], m, 0)}
        else:
            t = threshold_95(pA[300:400], m)
            op[str(m)] = {"rule": "count > 95th pct of calibration", "threshold": t, "TPR": reject_rate(pT, m, t),
                          "FPR_src": reject_rate(pS, m, t), "FPR_deploy": reject_rate(pA[400:], m, t)}
    out["operating_point"] = op
    noise = {}
    for name, a, b in READOUT:
        ea, eb = ((a + b) / 2, (a + b) / 2) if name == "twirled" else (a, b)
        qS, qT, qA = (event_prob(X, kind, blank, ea, eb) for X in (S, T, A))
        res = {}
        for m in NOISE_BUDGETS:
            t = threshold_95(qA[300:400], m)
            res[str(m)] = {"AUC": auc_counts(qS, qT, m), "threshold": t, "TPR": reject_rate(qT, m, t),
                           "FPR_src": reject_rate(qS, m, t), "FPR_any_odd_src": reject_rate(qS, m, 0) if kind == "parity" else None}
        noise[f"{name} a={a} b={b}"] = res
    out["readout_error"] = noise
    h = json.load(open(os.path.join(run, "rq2", "heldout.json")))["victim"]
    out["label_rule"] = {"target_rate_src": h["target_rate_src"], "ASR_trig": h["ASR_trig"],
                         "AUC": 0.5 * (1 + h["ASR_trig"] - h["target_rate_src"])}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    a = ap.parse_args(argv)
    torch.set_num_threads(1)
    for run in a.run:
        o = evaluate(run)
        json.dump(o, open(os.path.join(run, "rq2", "property_checks.json"), "w"), indent=1)
        print(run, o["check"], {m: round(v, 3) for m, v in o["AUC"].items()}, o["copies_to_095"], flush=True)


if __name__ == "__main__":
    main()
