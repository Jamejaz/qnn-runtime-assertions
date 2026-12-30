"""Overlap of the QAE++ latent-size selection states with the evaluation sets.

rq2_shadow_detect.py L146 picks k on np.random.default_rng(3).choice(n_test, 1000, replace=False); poolA is
np.random.default_rng(8).permutation(n_test)[:1000] (rq2_controls.build_sets); the MNIST held-out sources are the
test indices stored in heldout.json (one list for all MNIST runs); the Ising held-out sources are fresh states.

    python -m experiments.qae_k_overlap --runs runs --out FILE
"""
import argparse
import glob
import json
import os

import numpy as np


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", default="runs")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    out = {}
    for name, n, pat in (("mnist", 4157, "qnn1_*"), ("ising", 1000, "tim_qnn2_*")):
        sel = np.random.default_rng(3).choice(n, 1000, replace=False)
        perm = np.random.default_rng(8).permutation(n)[:1000]
        lists = {tuple(json.load(open(f))["source_info"].get("test_index", []))
                 for f in glob.glob(os.path.join(a.runs, "*", pat, "rq2", "heldout.json"))}
        assert len(lists) == 1, (name, len(lists))
        held = np.array(lists.pop(), dtype=int)
        ov = lambda s: int(len(np.intersect1d(sel, s)))
        out[name] = {"n_selection": int(len(np.unique(sel))), "heldout_sources": [ov(held), int(len(held))],
                     "trusted_fit": [ov(perm[:300]), 300], "calibration": [ov(perm[300:400]), 100],
                     "deployment_negatives": [ov(perm[400:]), 600]}
    k = [json.load(open(f))["setup"]["qae_k"] for f in glob.glob(os.path.join(a.runs, "*", "*", "rq2", "results.json"))]
    out["k_counts"] = {str(v): k.count(v) for v in sorted(set(k))}
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps(out))


if __name__ == "__main__":
    main()
