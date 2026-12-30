"""Held-out deployment check. Saved models only; nothing is retrained.

The earlier deployment check compared triggered *training* samples with 600 clean test inputs of all classes. Here the
positives are the held-out triggered inputs of heldout_p2.py (MNIST: 1,000 non-target test states outside poolA;
Ising: 500 fresh ferromagnetic ground states) and the negatives are the same 600 clean test inputs poolA[400:]
(all classes; no test was fitted or calibrated on them). The two sets are disjoint by construction (heldout_p2
tests). Every sampler uses the seed of the original scripts, so the triggered inputs get exactly the scores they
have in heldout.json. 4,096 copies, as Table 5.

Also reported, as the actual operating point: for the p-value tests, the rejection rate at alpha = 0.05 on the
negatives (FPR) and positives (TPR) and of the union rule at alpha/3; for the trusted-set tests, TPR and FPR at
the threshold calibrated on poolA[300:400] (95th percentile). And the class proportions of the negatives.

    python -m experiments.heldout_deploy --run RUN [RUN ...]       -> RUN/rq2/heldout_deploy.json
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np
import torch

from attacks.qsuap import batched
from defenses import features, shadows
from defenses.anomaly import OneClassDetector
from defenses.qae import QAE, qae_scores
from experiments.qae_select import chosen_k
from defenses.shots import readout_shots
from experiments import global_x_sign as gx
from experiments.heldout_p2 import BUDGETS, FEATS, N, N_FIT, N_REF, PAIRS, SHADOW_SEEDS, SHORT, _np, heldout_sources, poolA_bank
from experiments.metrics import auc
from experiments.realness_null import realness_test
from experiments.review_extras import sign_scores, x_snapshot_sums
from experiments.rq2_controls import build_sets, odd_y_paulis, realness_shadow
from experiments.task import make_model

M = 4096


def _auc(neg, pos):
    return auc(np.r_[np.zeros(len(neg), bool), np.ones(len(pos), bool)], np.r_[neg, pos])


def evaluate(run: str, keep_pos=None, keep_neg=None) -> dict:
    """keep_pos, keep_neg: optional boolean masks over the triggered inputs and the 600 clean inputs; the scores are
    those of the full sets (every input is measured as before) and only the masked inputs enter the rates and AUCs."""
    t0 = time.time()
    kp = slice(None) if keep_pos is None else np.asarray(keep_pos, bool)
    kn = slice(None) if keep_neg is None else np.asarray(keep_neg, bool)
    torch.set_num_threads(1)
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    args["_run"] = run
    seed, t = args["seed"], args["target"]
    sets, ix = build_sets(args, 1000, 1000, N_REF, None)
    src, info = heldout_sources(args, ix)
    trig = batched(ix["gen"], src)
    poolA = sets["poolA"]
    yA = np.asarray(ix["yte"])[ix["permA"]]
    neg_cls = {str(int(c)): int(n) for c, n in zip(*np.unique(yA[N_REF:][kn], return_counts=True))}
    out = {"run": run, "copies": M, "n_pos": int(len(np.arange(len(trig))[kp])), "n_neg": int(len(np.arange(len(poolA) - N_REF)[kn])),
           "neg_class_counts": neg_cls, "deploy": {}, "operating_point": {}}

    # shadows: triggered inputs (seed 63, as heldout_p2) and the cached poolA snapshots (seed 61)
    bt = shadows.sample_shadows(trig, N, M, seed=SHADOW_SEEDS["trig"])
    ba = poolA_bank(poolA, M)
    fe_t = shadows.estimate_local(bt[0][:, :M], bt[1][:, :M], PAIRS)
    fe_a = shadows.estimate_local(ba[0][:, :M], ba[1][:, :M], PAIRS)
    name = "ours (XYZ 1+2-qubit)"
    bases, pairs = FEATS[name]
    Ft, Fa = features.flatten(fe_t, bases, pairs=pairs), features.flatten(fe_a, bases, pairs=pairs)
    dA = OneClassDetector("iforest", seed=seed).fit(Fa[:N_FIT])
    s_neg, s_pos, s_cal = dA.score(Fa[N_REF:])[kn], dA.score(Ft)[kp], dA.score(Fa[N_FIT:N_REF])
    thr = float(np.quantile(s_cal, 0.95))
    out["deploy"]["ours"] = _auc(s_neg, s_pos)
    out["operating_point"]["ours"] = {"TPR": float(np.mean(s_pos > thr)), "FPR": float(np.mean(s_neg > thr))}
    paulis = odd_y_paulis(PAIRS)
    out["deploy"]["realness"] = _auc(realness_shadow(ba[0][N_REF:], ba[1][N_REF:], M, paulis)[kn],
                                     realness_shadow(bt[0], bt[1], M, paulis)[kp])
    p_real = {"neg": realness_test(ba[0][N_REF:], ba[1][N_REF:], M)[2][kn], "pos": realness_test(bt[0], bt[1], M)[2][kp]}
    del bt, ba

    # sign tests (review_extras seeds: trig 301, poolA 302; global_x: trig +1, poolA +2)
    C_t, C_a = _np(trig).astype(np.complex128), _np(poolA).astype(np.complex128)
    st_t, sc_t = x_snapshot_sums(C_t, M, [M], seed=301)
    st_a, sc_a = x_snapshot_sums(C_a, M, [M], seed=302)
    sg_t, sg_a = sign_scores(st_t, sc_t, [M]), sign_scores(st_a, sc_a, [M])
    out["deploy"]["sign"] = _auc(sg_a[0][N_REF:, 0][kn], sg_t[0][:, 0][kp])
    # nested draws over the same budget grid as heldout_p2.py, so the counts at M are the same draws as in P2
    assert BUDGETS[-1] == M
    cx_t = gx.nested_counts(gx.xdist(C_t), BUDGETS, np.random.default_rng(700 + 10 * int(seed) + 1))
    cx_a = gx.nested_counts(gx.xdist(C_a), BUDGETS, np.random.default_rng(700 + 10 * int(seed) + 2))
    sx_t, sx_a = gx.scores(cx_t[-1], M), gx.scores(cx_a[-1], M)
    out["deploy"]["signx"] = _auc(np.asarray(sx_a[0])[N_REF:][kn], np.asarray(sx_t[0])[kp])
    P = {"realness": p_real, "sign": {"neg": sg_a[1][N_REF:, 0][kn], "pos": sg_t[1][:, 0][kp]},
         "signx": {"neg": np.asarray(sx_a[1])[N_REF:][kn], "pos": np.asarray(sx_t[1])[kp]}}
    for k, v in P.items():
        out["operating_point"][k] = {"TPR": float(np.mean(v["pos"] < 0.05)), "FPR": float(np.mean(v["neg"] < 0.05))}
    for lab, al in (("union_each_0.05", 0.05), ("union_each_0.05/3", 0.05 / 3)):
        out["operating_point"][lab] = {"TPR": float(np.mean(np.any([P[k]["pos"] < al for k in P], 0))),
                                       "FPR": float(np.mean(np.any([P[k]["neg"] < al for k in P], 0)))}

    # QAE++ and readout + IF, from the victim
    victim = make_model(args)
    victim.load_state_dict(torch.load(os.path.join(run, "victim.pt")))
    victim.eval()
    k = chosen_k(run)                    # k re-selected on disjoint clean data (qae_select.py)
    qae = QAE(N, k, 4)
    qae.load_state_dict(torch.load(os.path.join(run, "rq2", f"qae_trustedall_k{k}.pt")))
    sq_t = qae_scores(qae, victim, trig, M, seed=17)
    sq_a = qae_scores(qae, victim, poolA[N_REF:], M, seed=17)
    sq_c = qae_scores(qae, victim, poolA[N_FIT:N_REF], M, seed=17)
    for part, lab in (("fidelity", "QAE++ fid. (trusted)"), ("full", "QAE++ full (trusted)")):
        out["deploy"][lab] = _auc(sq_a[part][kn], sq_t[part][kp])
        thr = float(np.quantile(sq_c[part], 0.95))
        out["operating_point"][lab] = {"TPR": float(np.mean(sq_t[part][kp] > thr)), "FPR": float(np.mean(sq_a[part][kn] > thr))}
    with torch.no_grad():
        post_t = batched(lambda z: victim.states(z)[0], trig)
        post_a = batched(lambda z: victim.states(z)[0], poolA)
    R_t, R_a = readout_shots(victim, post_t, M, seed=5), readout_shots(victim, post_a, M, seed=5)
    dA = OneClassDetector("iforest", seed=seed).fit(R_a[:N_FIT])
    s_neg, s_pos, s_cal = dA.score(R_a[N_REF:])[kn], dA.score(R_t)[kp], dA.score(R_a[N_FIT:N_REF])
    thr = float(np.quantile(s_cal, 0.95))
    out["deploy"]["readout+IF"] = _auc(s_neg, s_pos)
    out["operating_point"]["readout+IF"] = {"TPR": float(np.mean(s_pos > thr)), "FPR": float(np.mean(s_neg > thr))}
    out["seconds"] = round(time.time() - t0, 1)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    ap.add_argument("--skip-existing", action="store_true")
    a = ap.parse_args(argv)
    for run in a.run:
        path = os.path.join(run, "rq2", "heldout_deploy.json")
        if a.skip_existing and os.path.exists(path):
            continue
        res = evaluate(run)
        json.dump(res, open(path + ".tmp", "w"), indent=1)
        os.replace(path + ".tmp", path)
        print(run, f"{res['seconds']:.0f}s", " ".join(f"{k}={v:.3f}" for k, v in res["deploy"].items()), flush=True)


if __name__ == "__main__":
    main()
