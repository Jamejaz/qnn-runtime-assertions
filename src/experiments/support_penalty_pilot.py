"""Choice of the support term of the attacker trained against the learned-support check, on seed 0.

Runs the attack (experiments.rq1_qsuap, trigger "yzms") with each candidate weight lam_s: the generator starts from the
trained mirror-symmetric generator (before its shrink) and trains on for 20 epochs with the scale-free support term
(attacks.qsuap.train_qsuap, support_term "share"); then poisoning and victim training as in every run. Rule: the
largest weight whose backdoor is valid under exact readout (ASR >= 0.90, drop in clean accuracy <= 0.05); the weights
are tried from the largest down, and the search stops at the first valid one. The attacker can check this rule alone;
no detection test is scored. Also records a first-order limit: for small angles, the
smallest share of the trigger's deviation that any choice of angles moves out of the support.

    python -m experiments.support_penalty_pilot --lam-s 10 30 100 --out DIR
Writes DIR/lam{W}/ (the attack runs) and DIR/support_penalty_pilot.json.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys

import numpy as np

from experiments.m1_yz import ENV


def first_order_limit(X, V, gates: str = "yzm") -> dict:
    """Small angles: the deviation of G(psi) is sum_a theta_a K_a psi with the gates' generators K_a = -i Y Z. Returns the
    smallest share of its squared length outside the support, over all angles, for the mean over the states X."""
    from scipy.linalg import eigh
    n, k = 8, np.arange(256)
    b = (k[:, None] >> (n - 1 - np.arange(n))) & 1
    X = np.asarray(X).real.astype(float)
    X = X / np.linalg.norm(X, axis=1, keepdims=True)
    V = np.asarray(V)

    def gen(a, c):
        return X[:, k ^ (1 << (n - 1 - a))] * ((2.0 * b[:, a] - 1) * (1 - 2.0 * b[:, c]))

    D = [gen(j, (j + 1) % n) + (gen(n - 1 - j, (n - 2 - j) % n) if gates == "yzm" else 0) for j in range(n)]
    O = [d - ((d @ V.conj()) @ V.T).real for d in D]
    A = np.array([[np.sum(o * q) for q in O] for o in O])
    C = np.array([[np.sum(o * q) for q in D] for o in D])
    w, U = eigh(A, C)
    return {"gates": gates, "smallest_share_outside": float(w[0]), "largest_share_outside": float(w[-1]),
            "angles": (U[:, 0] / np.abs(U[:, 0]).max()).tolist()}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--lam-s", type=float, nargs="+", default=[10, 30, 100])
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--fstar", type=float, default=0.99)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    res = {"rule": "largest weight whose backdoor is valid under exact readout", "seed": a.seed, "fstar": a.fstar, "candidates": {}}
    for lam in sorted(a.lam_s, reverse=True):
        out = os.path.join(a.out, f"lam{lam:g}")
        if not os.path.exists(os.path.join(out, "results.json")):
            subprocess.run([sys.executable, "-m", "experiments.rq1_qsuap", "--data", "tim", "--arch", "qnn2", "--depth", "10", "--seed",
                            str(a.seed), "--fidelity", str(a.fstar), "--trigger", "yzms", "--lam-s", str(lam), "--support-term", "share",
                            "--gen-init", f"runs/rq3/tim_qnn2_d10_p10_s{a.seed}_yzm_F{a.fstar}", "--clean-from",
                            f"runs/rq1/tim_qnn2_d10_p10_s{a.seed}", "--threads", "1", "--no-defenses", "--out", out], env=ENV, check=True)
        r = json.load(open(os.path.join(out, "results.json")))["attack"]
        h = json.load(open(os.path.join(out, "generator_history.json")))
        drop = r["clean_model_CA"] - r["victim_CA"]
        res["candidates"][f"{lam:g}"] = {"ASR": r["victim_ASR"], "clean_accuracy_drop": drop, "valid": bool(r["victim_ASR"] >= 0.90 and drop <= 0.05),
                                         "fooling_rate_of_the_clean_model": r["clean_model_fooling_rate"],
                                         "share_outside_before_shrink": h[-2]["outside_share"], "share_outside_after_shrink": h[-1]["outside_share"],
                                         "outside_support_after_shrink": h[-1]["outside_support"], "mean_fidelity": h[-1]["mean_fidelity"]}
        print(lam, res["candidates"][f"{lam:g}"], flush=True)
        if res["candidates"][f"{lam:g}"]["valid"]:
            break
    ok = [float(k) for k, v in res["candidates"].items() if v["valid"]]
    res["chosen"] = max(ok) if ok else None
    from defenses.subspace import learned_support
    from experiments.task import load_task
    args = json.load(open(f"runs/rq1/tim_qnn2_d10_p10_s{a.seed}/results.json"))["args"]
    Xtr, ytr, Xte, yte = load_task(args)
    V = learned_support(Xte[np.random.default_rng(8).permutation(len(yte))[:1000][:300]].numpy())
    res["first_order_limit"] = {g: first_order_limit(Xtr[ytr != 0].numpy(), V, g) for g in ("yzm", "yz")}
    json.dump(res, open(os.path.join(a.out, "support_penalty_pilot.json"), "w"), indent=1)
    print("chosen:", res["chosen"], "| first-order limit:", {g: round(x["smallest_share_outside"], 3) for g, x in res["first_order_limit"].items()})


if __name__ == "__main__":
    main()
