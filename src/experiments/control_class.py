"""Control: how much of the input-level detection comes from the TRIGGER, and how much from the
fact that poisoned inputs belong to other classes?

In the RQ2/RQ3 protocol the detector is fitted on clean target-class (class 0) states and asked to separate
clean class-0 inputs from triggered inputs of the other classes (dirty-label poisoning). A detector that only
notices "this is not a 0" already scores well there. Three protocols, same detector (isolation forest, same
features, same trusted-set size):

  P1  as in RQ2 (training-set setting): reference = clean class 0; negatives = clean pool samples labelled 0;
      positives = poisoned samples (other classes + trigger).
  C0  label flip only: as P1, but the positives are the SAME source images WITHOUT the trigger.
      High AUC here = the detector separates classes, not triggers.
  P2  trigger only: reference = clean states of all classes 0-3 (from the test split); negatives = the clean
      source images of the poisoned samples; positives = the same images with the trigger.
      This measures whether the detector sees the trigger itself (what the Helstrom bound is about).

    python -m experiments.control_class --run runs/rq1/qnn1_d10_p10_s0 [--copies 256 1024 4096]
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import torch

from attacks.qsuap import load_generator, poison_dataset, states
from defenses import features, shadows
from defenses.anomaly import OneClassDetector
from experiments.task import load_task, rebuild_poison
from experiments.metrics import auc, tpr_at_fpr

N = 8
PAIRS = features.default_pairs(N)
FEATS = {"ours (XYZ 1+2-qubit)": ("XYZ", True), "1-qubit only": ("XYZ", False), "Z only": ("Z", True)}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--copies", type=int, nargs="*", default=[1024])
    ap.add_argument("--n-ref", type=int, default=400)
    ap.add_argument("--n-eval", type=int, default=1000, help="negatives and positives per protocol (subsample)")
    a = ap.parse_args(argv)
    args = json.load(open(os.path.join(a.run, "results.json")))["args"]
    t, seed = args["target"], args["seed"]
    Xtr, ytr, Xte, yte = load_task(args)
    gen = load_generator(os.path.join(a.run, "generator.pt"))
    Xp, yp, is_poison = rebuild_poison(args, Xtr, ytr, gen)

    rng = np.random.default_rng(7)  # same trusted class-0 set as RQ2
    ref0 = rng.permutation(np.where(yte == t)[0])[: a.n_ref]
    n_fit = int(0.75 * a.n_ref)
    ref_all = np.random.default_rng(8).permutation(len(yte))[: a.n_ref]  # trusted set of all classes (P2)

    pool = np.where(yp == t)[0]
    truth = is_poison[pool]
    r = np.random.default_rng(9)
    neg = r.permutation(pool[~truth])[: a.n_eval]          # clean pool samples labelled 0
    pos_idx = r.permutation(pool[truth])[: a.n_eval]       # poisoned samples (positions in Xtr / Xp)
    sets = {"ref0": Xte[ref0][:n_fit], "refall": Xte[ref_all][:n_fit], "neg": Xp[neg],
            "trig": Xp[pos_idx], "src": Xtr[pos_idx]}

    budgets = [None] + list(a.copies)
    banks = {k: shadows.sample_shadows(v, N, max(a.copies), seed=50 + i) for i, (k, v) in enumerate(sets.items())} if a.copies else {}
    out = {"run": a.run, "n_eval": int(len(neg)), "n_pos": int(len(pos_idx)), "results": {}}
    for S in budgets:
        key = "exact" if S is None else str(S)
        if S is None:
            fe = {k: features.exact_local_features(v, N, PAIRS) for k, v in sets.items()}
        else:
            fe = {k: shadows.estimate_local(banks[k][0][:, :S], banks[k][1][:, :S], PAIRS) for k in sets}
        res = {}
        for name, (bases, pairs) in FEATS.items():
            F = {k: features.flatten(fe[k], bases, pairs=pairs) for k in sets}
            d0 = OneClassDetector("iforest", seed=seed).fit(F["ref0"])
            dall = OneClassDetector("iforest", seed=seed).fit(F["refall"])
            s_neg, s_trig, s_src = d0.score(F["neg"]), d0.score(F["trig"]), d0.score(F["src"])
            y = np.r_[np.zeros(len(s_neg), bool), np.ones(len(s_trig), bool)]
            p2_src, p2_trig = dall.score(F["src"]), dall.score(F["trig"])
            res[name] = {
                "P1 (as RQ2)": auc(y, np.r_[s_neg, s_trig]),
                "C0 label flip only": auc(y, np.r_[s_neg, s_src]),
                "P2 trigger only": auc(y, np.r_[p2_src, p2_trig]),
                "P1 TPR@5%FPR": tpr_at_fpr(y, np.r_[s_neg, s_trig]),
                "C0 TPR@5%FPR": tpr_at_fpr(y, np.r_[s_neg, s_src]),
                "P2 TPR@5%FPR": tpr_at_fpr(y, np.r_[p2_src, p2_trig]),
            }
        out["results"][key] = res
        print(key, json.dumps({n: {m: round(v, 3) for m, v in d.items()} for n, d in res.items()}), flush=True)
    os.makedirs(os.path.join(a.run, "rq2"), exist_ok=True)
    json.dump(out, open(os.path.join(a.run, "rq2", "control_class.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
