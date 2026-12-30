"""QAE++ latent size re-selected on clean data that no evaluation set uses.

rq2_shadow_detect.py chose k on np.random.default_rng(3).choice(n_test, 1000): those 1,000 test states overlap the
MNIST held-out sources, the trusted fit, calibration and deployment sets, and they are the whole Ising test set.
Here the same rule is applied, unchanged, to a validation set disjoint from every evaluation set:
  rule   the smallest k in (5, 6, 7) whose reconstructions keep the victim's accuracy within 0.01 of its accuracy
         on the originals; if none does, the k with the highest reconstruction accuracy (as rq2_shadow_detect);
  QAEs   the saved qae_clean_k5/6/7.pt (trained on the clean training set; selection does not train anything);
  MNIST  1,000 test states drawn with default_rng(33) from those outside poolA (default_rng(8) permutation [:1000])
         and outside the held-out sources (default_rng(12), as heldout_p2.heldout_sources);
  Ising  1,000 fresh labelled ground states (500 with g ~ U(0, 1), label 1; 500 with g ~ U(1, 2), label 0), drawn
         with default_rng(2031) and built with quantum_data.ground_state, the data set's recipe. The test set is
         used up by poolA and the held-out sources are fresh states from default_rng(2027).

    python -m experiments.qae_k_reselect --runs runs --out FILE
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import time

import numpy as np
import torch

from attacks.qsuap import predict
from defenses.qae import QAE, reconstruction_probs
from experiments.quantum_data import ground_state
from experiments.task import data_name, load_task, make_model
from models import simulator as sim

N, KS, TOL = 8, (5, 6, 7), 0.01


def _np(x):
    return x.detach().numpy() if torch.is_tensor(x) else np.asarray(x)


def validation_set(args: dict, Xte, yte):
    if data_name(args) == "mnist":
        t = args["target"]
        permA = np.random.default_rng(8).permutation(len(yte))[:1000]
        cand = np.setdiff1d(np.where(yte != t)[0], permA)
        held = np.random.default_rng(12).permutation(cand)[:1000]
        free = np.setdiff1d(np.arange(len(yte)), np.union1d(permA, held))
        idx = np.sort(np.random.default_rng(33).choice(free, 1000, replace=False))
        assert not np.intersect1d(idx, np.union1d(permA, held)).size
        return Xte[idx], np.asarray(yte)[idx], {"kind": "MNIST test states outside poolA and the held-out sources",
                                                "n_free": int(len(free)), "test_index": idx.tolist()}
    r = np.random.default_rng(2031)
    g = np.r_[r.uniform(0, 1, 500), r.uniform(1, 2, 500)]
    y = (g < 1).astype(np.int64)
    X = torch.as_tensor(np.stack([ground_state(N, x) for x in g])).to(sim.CDTYPE)
    return X, y, {"kind": "fresh labelled Ising ground states", "seed": 2031, "n": 1000}


def reselect(run: str, cache: dict) -> dict:
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    key = data_name(args)                     # load_task depends only on the data set (fixed seed 0)
    if key not in cache:
        _, _, Xte, yte = load_task(args)
        cache[key] = validation_set(args, Xte, np.asarray(yte))
    X, y, info = cache[key]
    victim = make_model(args)
    victim.load_state_dict(torch.load(os.path.join(run, "victim.pt")))
    victim.eval()
    with torch.no_grad():
        acc_o = float(np.mean(_np(predict(victim, X)) == y))
        rep, chosen = {}, None
        for k in KS:
            q = QAE(N, k, 4)
            q.load_state_dict(torch.load(os.path.join(run, "rq2", f"qae_clean_k{k}.pt")))
            acc_r = float(np.mean(_np(reconstruction_probs(q, victim, X)).argmax(1) == y))
            rep[str(k)] = {"acc_reconstruction": acc_r, "acc_original": acc_o}
            if chosen is None and acc_r >= acc_o - TOL:
                chosen = k
    rule = "smallest k within 0.01"
    if chosen is None:
        chosen, rule = int(max(KS, key=lambda k: rep[str(k)]["acc_reconstruction"])), "fallback: highest accuracy"
    saved = json.load(open(os.path.join(run, "rq2", "results.json")))["setup"]
    return {"run": run, "dataset": data_name(args), "k_saved": int(saved["qae_k"]), "k_disjoint": int(chosen),
            "rule_used": rule, "check_disjoint": rep, "check_saved": saved.get("qae_check"), "validation": info["kind"]}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    torch.set_num_threads(1)
    runs = sorted(os.path.dirname(os.path.dirname(f)) for f in glob.glob(os.path.join(a.runs, "*", "*", "rq2", "qae_clean_k7.pt")))
    t0, cache, rows = time.time(), {}, []
    for run in runs:
        rows.append(reselect(run, cache))
        r = rows[-1]
        print(f"{run} k_saved={r['k_saved']} k_disjoint={r['k_disjoint']} ({r['rule_used']}) {time.time() - t0:.0f}s", flush=True)
    summ = {}
    for ds in sorted({r["dataset"] for r in rows}):
        rr = [r for r in rows if r["dataset"] == ds]
        summ[ds] = {"runs": len(rr), "agree": sum(r["k_saved"] == r["k_disjoint"] for r in rr),
                    "k_saved_counts": {str(k): sum(r["k_saved"] == k for r in rr) for k in KS},
                    "k_disjoint_counts": {str(k): sum(r["k_disjoint"] == k for r in rr) for k in KS},
                    "fallback": sum(r["rule_used"] != "smallest k within 0.01" for r in rr)}
    out = {"rule": "smallest k in (5,6,7) with reconstruction accuracy >= original accuracy - 0.01 (else highest)",
           "validation": {k: v[2] for k, v in cache.items()}, "summary": summ,
           "changed": [r["run"] for r in rows if r["k_saved"] != r["k_disjoint"]], "runs": rows}
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps(summ), "changed:", len(out["changed"]))


if __name__ == "__main__":
    main()
