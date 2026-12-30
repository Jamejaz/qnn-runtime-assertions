"""Parity, mirror and learned-support checks on every Ising run (definitions in defenses.subspace). Saved models only.

Score of an input = number of copies, out of m, that leave the checked subspace, a Binomial(m, p) count. All values are
computed from the exact binomials, so there is no sampling seed. Pairs: the held-out sources of experiments.heldout_p2
and their triggered versions, for the 489 sources with definite parity (population "dp", reported in the article) and
for all 500 (population "all", Online Resource 1). Rules at the operating point:
  parity, mirror     reject on any odd outcome (no trusted data);
  learned support    built from the 300 fit states poolA[:300]; reject if the count exceeds the 95th percentile of the
                     counts of the 100 calibration states poolA[300:400], as the other trusted-set tests.
Also computed: copies to AUC 0.95 on the study grid and on powers of two; share of the trigger's deviation that leaves
the subspace, p / (1 - F); parity and mirror under symmetric readout error, with a calibrated count threshold (parity
from the X basis, mirror from the Bell-basis circuit); the learned support for other weight shares, for fewer fit
states and without the fit states of undefined parity.

    python -m experiments.ising_subspace_checks --keep ising_p2_sources_parity.csv --run RUN [RUN ...]
Writes RUN/rq2/subspace_checks.json. Use one BLAS thread (OMP_NUM_THREADS=1), as for experiments.heldout_p2.
"""
from __future__ import annotations

import argparse
import json
import os
from functools import lru_cache

import numpy as np
import torch
from scipy.special import gammaln

from attacks.qsuap import batched, load_generator
from defenses.subspace import (SHARE, learned_support, odd_mirror_weight, odd_parity_weight, odd_singlet_probability,
                               outside_support_weight)
from experiments.heldout_p2 import heldout_sources
from experiments.ising_rescore import TOL_PARITY, kept_sources
from experiments.property_checks import BUDGETS, NOISE_BUDGETS, POW2, _np, auc_from_pmf, event_prob
from experiments.task import load_task

ERRORS = (0.005, 0.01, 0.03)
SHARES = (0.99, 0.999, 0.9999, 0.99999)
N_FITS = (25, 50, 100, 200, 300)


@lru_cache(maxsize=None)
def _logbinom(m: int) -> np.ndarray:
    k = np.arange(m + 1)
    return gammaln(m + 1) - gammaln(k + 1) - gammaln(m - k + 1)


def pmf_mix(p, m: int) -> np.ndarray:
    """Mixture over the inputs of Binomial(m, p_i), as property_checks.pmf_mix, evaluated in log space."""
    p = np.clip(np.asarray(p, float), 0.0, 1.0)
    out = np.zeros(m + 1)
    out[0] += (p == 0).sum()
    out[m] += (p == 1).sum()
    q = p[(p > 0) & (p < 1)][:, None]
    if len(q):
        k = np.arange(m + 1)[None, :]
        out += np.exp(_logbinom(m)[None, :] + k * np.log(q) + (m - k) * np.log1p(-q)).sum(0)
    return out / len(p)


def auc(p_neg, p_pos, m: int) -> float:
    return auc_from_pmf(pmf_mix(p_neg, m), pmf_mix(p_pos, m))


def first_reaching(p_neg, p_pos, grid, target: float = 0.95):
    return next((int(m) for m in grid if auc(p_neg, p_pos, m) >= target), None)


def rejected(p, m: int, t: int) -> float:
    return float(pmf_mix(p, m)[t + 1:].sum())


def threshold(p_cal, m: int) -> int:
    return int(np.searchsorted(np.cumsum(pmf_mix(p_cal, m)), 0.95))


def score(pS, pT, pD, pC=None) -> dict:
    """pS sources, pT triggered, pD deployment negatives, pC calibration states (None: reject on any event)."""
    out = {"AUC": {str(m): auc(pS, pT, m) for m in BUDGETS},
           "copies_to_095": {"grid": first_reaching(pS, pT, BUDGETS), "pow2": first_reaching(pS, pT, POW2)},
           "AUC_deploy_4096": auc(pD, pT, 4096), "operating_point": {}}
    for m in BUDGETS:
        t = 0 if pC is None else threshold(pC, m)
        out["operating_point"][str(m)] = {"threshold": t, "TPR": rejected(pT, m, t), "FPR_src": rejected(pS, m, t),
                                          "FPR_deploy": rejected(pD, m, t)}
    return out


def evaluate(run: str, keep: np.ndarray, extras: bool) -> dict:
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    args["_run"] = run
    assert args["data"] == "tim"
    _, _, Xte, yte = load_task(args, None)
    yte = np.asarray(yte)
    permA = np.random.default_rng(8).permutation(len(yte))[:1000]
    src, _ = heldout_sources(args, {"yte": yte, "permA": permA, "Xte": Xte})
    with torch.no_grad():
        T = _np(batched(load_generator(os.path.join(run, "generator.pt")), src))
    S, A = _np(src), _np(Xte[permA])
    F = np.abs(np.einsum("ij,ij->i", S.conj(), T)) ** 2
    okA = odd_parity_weight(A) <= TOL_PARITY
    fit, cal, dep = A[:300], A[300:400], A[400:]
    V = learned_support(fit)
    weights = {"parity": odd_parity_weight, "mirror": odd_mirror_weight, "support": lambda x: outside_support_weight(x, V)}
    out = {"run": run, "trigger": args["trigger"], "fstar": args.get("fidelity"), "seed": args["seed"],
           "support_rank": int(V.shape[1]), "populations": {}, "clean": {}}
    for name, f in weights.items():
        out["clean"][name] = {k: {"mean": float(np.mean(v)), "max": float(np.max(v))} for k, v in
                              (("sources_dp", f(S[keep])), ("sources_all", f(S)), ("calibration", f(cal)))}
    for pop, ks, kd in (("dp", keep, okA[400:]), ("all", np.ones(len(S), bool), np.ones(len(dep), bool))):
        res = {"n_pairs": int(ks.sum()), "n_deploy": int(kd.sum()), "fidelity_mean": float(F[ks].mean())}
        for name, f in weights.items():
            r = score(f(S[ks]), f(T[ks]), f(dep[kd]), f(cal) if name == "support" else None)
            p = f(T[ks])
            cap = p / np.maximum(1 - F[ks], 1e-12)
            r["p_triggered"] = {"mean": float(p.mean()), "min": float(p.min()), "max": float(p.max())}
            r["share_of_deviation"] = {"mean": float(cap.mean()), "min": float(cap.min()), "max": float(cap.max())}
            res[name] = r
        out["populations"][pop] = res
    # symmetric readout error, article population; the rule "any odd outcome" becomes a calibrated count threshold
    calp = cal[okA[300:400]]
    out["readout_error"] = {}
    for e in ERRORS:
        row = {}
        for name, f in (("parity", lambda x: event_prob(x, "parity", None, e, e)),
                        ("mirror", lambda x: odd_singlet_probability(x, e))):
            qS, qT, qC = f(S[keep]), f(T[keep]), f(calp)
            row[name] = {str(m): {"AUC": auc(qS, qT, m), "TPR": rejected(qT, m, threshold(qC, m)),
                                  "FPR_src": rejected(qS, m, threshold(qC, m))} for m in NOISE_BUDGETS}
            row[name]["p_clean_mean"] = float(qS.mean())
        out["readout_error"][str(e)] = row
    if extras:                                              # learned support: how it depends on its two settings
        variants = {f"share {s}": learned_support(fit, s) for s in SHARES}
        variants.update({f"fit {k}": learned_support(fit[:k], SHARE) for k in N_FITS})
        variants["fit of definite parity"] = learned_support(fit[okA[:300]], SHARE)
        out["support_variants"] = {}
        for name, W in variants.items():
            g = lambda x, W=W: outside_support_weight(x, W)  # noqa: E731
            pS, pT = g(S[keep]), g(T[keep])
            out["support_variants"][name] = {"rank": int(W.shape[1]), "p_clean_max": float(pS.max()),
                                             "AUC": {str(m): auc(pS, pT, m) for m in (256, 1024, 4096)},
                                             "FPR_src_4096": rejected(pS, 4096, threshold(g(cal), 4096))}
    f_old = os.path.join(run, "rq2", "property_checks.json")
    if os.path.exists(f_old):                               # the parity values of the archive, all 500 pairs
        old = json.load(open(f_old))["AUC"]
        dev = max(abs(old[str(m)] - out["populations"]["all"]["parity"]["AUC"][str(m)]) for m in BUDGETS)
        assert dev < 5e-4, (run, dev)
        out["max_abs_AUC_difference_from_archive"] = {"parity, all 500": dev}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    ap.add_argument("--keep", required=True)
    ap.add_argument("--extras", action="store_true", help="also score the variants of the learned support")
    a = ap.parse_args(argv)
    torch.set_num_threads(1)
    keep = kept_sources(a.keep)
    for run in a.run:
        o = evaluate(run, keep, a.extras)
        json.dump(o, open(os.path.join(run, "rq2", "subspace_checks.json"), "w"), indent=1)
        d = o["populations"]["dp"]
        print(run, " | ".join(f"{c} {d[c]['AUC']['256']:.3f} {d[c]['AUC']['1024']:.3f} {d[c]['AUC']['4096']:.3f} "
                              f"[{d[c]['copies_to_095']['pow2']}]" for c in ("parity", "mirror", "support")), flush=True)


if __name__ == "__main__":
    main()
