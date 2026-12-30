"""Held-out P2 check. Saved models only: nothing is retrained.

Why: the P2 pairs of rq2_controls.build_sets are poisoned TRAINING samples. Their sources are in the
generator's fitting pool and their triggered versions are in the victim's training set. Here the sources are
inputs that neither the generator nor the victim ever saw:
  MNIST  1,000 non-target test states outside poolA (poolA = the 1,000 test states the trusted sets and the
         deployment negatives come from), drawn with default_rng(12);
  Ising  500 fresh ferromagnetic ground states, because the test set is used up by poolA: g ~ U(0, 1) from
         default_rng(2027), built with quantum_data.ground_state exactly as the data set.
Triggers come from the run's saved generator at its saved scale. Everything else (poolA, the trusted fits on
poolA[:300], the copy budgets, every sampler's seed) is as in rq2_controls, controls_baselines, review_extras,
global_x_sign, realness_null and helstrom_per_input. So with --sources original this driver reproduces their
saved P2 numbers; tests/test_heldout_p2.py checks that.
Also computed: TPR, and FPR on the sources, at a threshold calibrated on the 100 calibration states
poolA[300:400] (95th percentile of their scores) for the four trusted-set detectors; for the three p-value
tests, FPR on the sources and TPR on the triggered states at p < 0.05.

    python -m experiments.heldout_p2 --run RUN [RUN ...] [--sources original] [--skip-existing]
Writes RUN/rq2/heldout.json (RUN/rq2/heldout_original.json with --sources original).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import time

import numpy as np
import torch

from attacks.qsuap import batched, fidelities
from defenses import features, shadows
from defenses.anomaly import OneClassDetector
from defenses.qae import QAE, qae_scores
from defenses.shots import readout_shots
from experiments import global_x_sign as gx
from experiments.helstrom_per_input import summary as helstrom_summary
from experiments.metrics import auc, tpr_at_fpr
from experiments.quantum_data import ground_state
from experiments.qae_select import chosen_k
from experiments.realness_null import realness_test
from experiments.review_extras import known_trigger, sign_scores, x_snapshot_sums
from experiments.rq2_controls import FEATS, PAIRS, REAL, build_sets, odd_y_paulis, realness_shadow
from experiments.task import data_name, make_model
from models import simulator as sim

N = 8
BUDGETS = [16, 64, 256, 1024, 4096]
N_REF, N_FIT = 400, 300                       # poolA[:300] fit, poolA[300:400] calibrate, poolA[400:] deployment
SHADOW_SEEDS = {"poolA": 61, "trig": 63, "src": 64}   # 60 + position in rq2_controls' set order
SHORT = {"ours (XYZ 1+2-qubit)": "ours", "1-qubit only": "ours 1-qubit", "Z only": "ours Z only", REAL: "realness"}
QS = (0.05, 0.25, 0.5, 0.75, 0.95)


def _np(x):
    return x.numpy() if torch.is_tensor(x) else np.asarray(x)


def det_metrics(neg, pos, cal=None) -> dict:
    """AUC (tie-aware), TPR at 5% FPR read off this ROC (oracle threshold, as in the saved results) and, with
    calibration scores, TPR and FPR at their 95th percentile (a threshold a deployer can set)."""
    y = np.r_[np.zeros(len(neg), bool), np.ones(len(pos), bool)]
    s = np.r_[neg, pos]
    out = {"AUC": auc(y, s), "TPR@5%FPR_oracle": tpr_at_fpr(y, s)}
    if cal is not None:
        thr = float(np.quantile(cal, 0.95))
        out.update({"threshold_cal": thr, "TPR_cal": float(np.mean(pos > thr)), "FPR_cal_src": float(np.mean(neg > thr))})
    return out


def poolA_bank(states, S: int):
    """The poolA snapshots are the same in every run of a dataset (same 1,000 test states, seed 61), so they are
    sampled once and cached, keyed by a hash of the states; the sampler is deterministic, so this changes no value."""
    cache = os.environ.get("HELDOUT_CACHE", "results/aggregate/revision/cache")
    os.makedirs(cache, exist_ok=True)
    key = hashlib.sha256(np.ascontiguousarray(_np(states)).tobytes()).hexdigest()[:16]
    path = os.path.join(cache, f"poolA_shadows_{key}_S{S}_seed{SHADOW_SEEDS['poolA']}.npz")
    if os.path.exists(path):
        d = np.load(path)
        return d["bits"], d["rec"]
    bits, rec = shadows.sample_shadows(states, N, S, seed=SHADOW_SEEDS["poolA"])
    tmp = f"{path[:-4]}.{os.getpid()}.tmp.npz"
    np.savez(tmp, bits=bits, rec=rec)
    os.replace(tmp, path)
    return bits, rec


_SOURCE_BANKS = {}


def source_bank(src, m: int):
    """Shadows of the clean sources. They do not depend on the run, so one process samples them once per state set."""
    key = (hashlib.sha256(_np(src).tobytes()).hexdigest(), m)
    if key not in _SOURCE_BANKS:
        _SOURCE_BANKS[key] = shadows.sample_shadows(src, N, m, seed=SHADOW_SEEDS["src"])
    return _SOURCE_BANKS[key]


_POOL_BANKS, _CLEAN = {}, {}


def pool_bank_cached(states, m: int):
    key = (hashlib.sha256(_np(states).tobytes()).hexdigest(), m)
    if key not in _POOL_BANKS:
        _POOL_BANKS[key] = poolA_bank(states, m)
    return _POOL_BANKS[key]


def once(tag, bank, fn):
    """fn() for a bank of clean states, computed once per process (the banks above stay alive, so id() is unique)."""
    key = (tag, id(bank))
    if key not in _CLEAN:
        _CLEAN[key] = fn()
    return _CLEAN[key]


def heldout_sources(args: dict, ix: dict):
    """Sources that the generator and the victim never saw (see the module docstring)."""
    t = args["target"]
    if data_name(args) == "mnist":
        yte = ix["yte"]
        cand = np.setdiff1d(np.where(yte != t)[0], ix["permA"])
        idx = np.random.default_rng(12).permutation(cand)[:1000]
        return ix["Xte"][idx], {"kind": "MNIST non-target test states outside poolA", "n_candidates": int(len(cand)),
                                "test_index": idx.tolist()}
    assert data_name(args) == "tim" and t == 0, "Ising target must be class 0 (paramagnetic)"
    if "ising" not in _SOURCE_BANKS:                         # the same 500 states in every run
        g = np.random.default_rng(2027).uniform(0, 1, 500)   # class 1 = ferromagnetic (g < 1) = non-target
        psi = np.stack([ground_state(N, x) for x in g])
        _SOURCE_BANKS["ising"] = torch.as_tensor(psi).to(sim.CDTYPE), {"kind": "fresh ferromagnetic Ising ground states", "g": g.tolist()}
    return _SOURCE_BANKS["ising"]


def evaluate(run: str, sources: str = "heldout", budgets=BUDGETS, raw: dict | None = None) -> dict:
    """With `raw` (a dict), the per-input scores, p-values, predictions and states behind every number are also
    returned in it; experiments.ising_rescore uses them to score a subset of the pairs. The result is unchanged."""
    t0 = time.time()
    torch.set_num_threads(1)

    def scored(det, m, neg, pos, cal=None):
        if raw is not None:
            raw["scores", det, str(m)] = tuple(None if x is None else np.asarray(x) for x in (neg, pos, cal))
        return det_metrics(neg, pos, cal)

    args = json.load(open(os.path.join(run, "results.json")))["args"]
    args["_run"] = run
    seed, t = args["seed"], args["target"]
    sets, ix = build_sets(args, 1000, 1000, N_REF, None)
    if sources == "heldout":
        src, info = heldout_sources(args, ix)
        trig = batched(ix["gen"], src)
    elif sources == "original":
        src, trig, info = sets["src"], sets["trig"], {"kind": "original P2 pairs (poisoned training samples)"}
    else:
        raise ValueError(sources)
    T = {"poolA": sets["poolA"], "src": src, "trig": trig}                  # torch, as the original scripts use
    C = {k: _np(v).astype(np.complex128) for k, v in T.items()}             # numpy, as review_extras / global_x use
    F_pair = np.asarray(fidelities(T["src"], T["trig"]), float)
    out = {"run": run, "sources": sources, "source_info": info, "n_pairs": int(len(src)), "budgets": list(budgets),
           "fidelity": {"mean": float(F_pair.mean()), "quantiles": {str(q): float(np.quantile(F_pair, q)) for q in QS}},
           "helstrom": helstrom_summary(F_pair), "P2": {str(m): {} for m in budgets}, "pvalue_tests": {str(m): {} for m in budgets}}

    # victim behaviour on these pairs
    victim = make_model(args)
    victim.load_state_dict(torch.load(os.path.join(run, "victim.pt")))
    victim.eval()
    with torch.no_grad():
        pred_src = batched(lambda z: victim(z).argmax(1), T["src"]).numpy()
        pred_trig = batched(lambda z: victim(z).argmax(1), T["trig"]).numpy()
        post = {k: batched(lambda z: victim.states(z)[0], T[k]) for k in T}
    out["victim"] = {"target_rate_src": float(np.mean(pred_src == t)), "ASR_trig": float(np.mean(pred_trig == t))}
    if raw is not None:
        raw.update({"F_pair": F_pair, "src": C["src"], "trig": C["trig"], "pred_src": pred_src == t, "pred_trig": pred_trig == t})

    # input shadows: shadow + IF (three feature sets) and the realness test
    banks = {"trig": shadows.sample_shadows(T["trig"], N, max(budgets), seed=SHADOW_SEEDS["trig"]),
             "src": source_bank(T["src"], max(budgets))}
    banks["poolA"] = pool_bank_cached(T["poolA"], max(budgets))
    paulis = odd_y_paulis(PAIRS)
    pv_real = {}
    for m in budgets:
        local = lambda k: shadows.estimate_local(banks[k][0][:, :m], banks[k][1][:, :m], PAIRS)  # noqa: E731, B023
        fe = {k: local(k) if k == "trig" else once(("local", m), banks[k], lambda k=k: local(k)) for k in banks}
        for name, (bases, pairs) in FEATS.items():
            F = {k: features.flatten(fe[k], bases, pairs=pairs) for k in banks}
            dA = OneClassDetector("iforest", seed=seed).fit(F["poolA"][:N_FIT])
            out["P2"][str(m)][SHORT[name]] = scored(SHORT[name], m, dA.score(F["src"]), dA.score(F["trig"]),
                                                    dA.score(F["poolA"][N_FIT:N_REF]))
        U = {"src": once(("U", m), banks["src"], lambda: realness_shadow(banks["src"][0], banks["src"][1], m, paulis)),
             "trig": realness_shadow(banks["trig"][0], banks["trig"][1], m, paulis)}
        out["P2"][str(m)]["realness"] = scored("realness", m, U["src"], U["trig"])
        pv_real[str(m)] = {"src": once(("p", m), banks["src"], lambda: realness_test(banks["src"][0], banks["src"][1], m)[2]),
                           "trig": realness_test(banks["trig"][0], banks["trig"][1], m)[2]}
    del banks

    # sign test from shadows (review_extras seeds: src 300, trig 301)
    sg = {}
    for i, k in enumerate(("src", "trig")):
        draw = lambda k=k, i=i: x_snapshot_sums(C[k], max(budgets), budgets, seed=300 + i)
        s, c = once(("sign", max(budgets)), T["src"], draw) if k == "src" and info.get("g") else draw()      # Ising sources: one bank
        sg[k] = sign_scores(s, c, budgets)
    # sign test from X-basis copies (global_x_sign seeds: 700 + 10 seed + position)
    sx = {}
    for i, k in enumerate(("src", "trig")):
        cs = gx.nested_counts(gx.xdist(C[k]), budgets, np.random.default_rng(700 + 10 * int(seed) + i))
        sx[k] = list(zip(*[gx.scores(c, m) for c, m in zip(cs, budgets)]))
    for j, m in enumerate(budgets):
        out["P2"][str(m)]["sign"] = scored("sign", m, sg["src"][0][:, j], sg["trig"][0][:, j])
        out["P2"][str(m)]["signx"] = scored("signx", m, sx["src"][0][j], sx["trig"][0][j])
        P = {"realness": pv_real[str(m)], "sign": {k: sg[k][1][:, j] for k in sg},
             "signx": {k: np.asarray(sx[k][1][j]) for k in sx}}
        if raw is not None:
            raw["pvalues", str(m)] = P
        row = {name: {"FPR_src@0.05": float(np.mean(v["src"] < 0.05)), "TPR_trig@0.05": float(np.mean(v["trig"] < 0.05))}
               for name, v in P.items()}
        for lab, al in (("union_each_0.05", 0.05), ("union_each_0.05/3", 0.05 / 3)):     # flag if any test rejects
            row[lab] = {"FPR_src": float(np.mean(np.any([P[n]["src"] < al for n in P], 0))),
                        "TPR_trig": float(np.mean(np.any([P[n]["trig"] < al for n in P], 0)))}
        out["pvalue_tests"][str(m)] = row

    # QAE++ (trusted set of all classes) and readout + IF, from the victim
    k = chosen_k(run)                    # k re-selected on disjoint clean data (qae_select.py)
    qae = QAE(N, k, 4)
    qae.load_state_dict(torch.load(os.path.join(run, "rq2", f"qae_trustedall_k{k}.pt")))
    cal_states = T["poolA"][N_FIT:N_REF]
    for m in budgets:
        sq = {x: qae_scores(qae, victim, T[x], m, seed=17) for x in ("src", "trig")}
        sc = qae_scores(qae, victim, cal_states, m, seed=17)
        for part, label in (("fidelity", "QAE++ fid. (trusted)"), ("full", "QAE++ full (trusted)")):
            out["P2"][str(m)][label] = scored(label, m, sq["src"][part], sq["trig"][part], sc[part])
        R = {x: readout_shots(victim, post[x], m, seed=5) for x in T}
        dA = OneClassDetector("iforest", seed=seed).fit(R["poolA"][:N_FIT])
        out["P2"][str(m)]["readout+IF"] = scored("readout+IF", m, dA.score(R["src"]), dA.score(R["trig"]),
                                                 dA.score(R["poolA"][N_FIT:N_REF]))

    out["known_trigger"] = known_trigger(C["src"], C["trig"], seed=seed)
    out["qae_k"] = int(k)
    out["seconds"] = round(time.time() - t0, 1)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    ap.add_argument("--sources", default="heldout", choices=["heldout", "original"])
    ap.add_argument("--skip-existing", action="store_true")
    a = ap.parse_args(argv)
    for run in a.run:
        path = os.path.join(run, "rq2", "heldout.json" if a.sources == "heldout" else "heldout_original.json")
        if a.skip_existing and os.path.exists(path):
            continue
        res = evaluate(run, a.sources)
        tmp = path + ".tmp"
        json.dump(res, open(tmp, "w"), indent=1)
        os.replace(tmp, path)                        # a killed run leaves no half-written file
        p = res["P2"]["4096"]
        print(f"{run} [{a.sources}] {res['seconds']:.0f}s F={res['fidelity']['mean']:.4f} ASR={res['victim']['ASR_trig']:.3f} "
              + " ".join(f"{d}={p[d]['AUC']:.3f}" for d in ("ours", "realness", "sign", "signx", "QAE++ fid. (trusted)",
                                                            "readout+IF")), flush=True)


if __name__ == "__main__":
    main()
