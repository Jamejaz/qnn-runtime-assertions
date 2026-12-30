"""Audit of the dose-response batch sampler. Changes nothing; reruns nothing that is
reported.

1. Pools and sampling rule, from the code (src/defenses/dose_response.py, src/experiments/dose_response_run.py) and the
   archived run records: for each dataset, the class sizes of the trusted pool Dc and the suspect pool Du, the per-class
   batch share N/K, and, for every mixing ratio rho, how many inputs each class draws from Dc and Du and whether the
   draw is with replacement (`rng.choice(..., replace=n > pool)`: without replacement unless the request exceeds the
   class pool). The number of distinct states per batch is estimated by simulating the same draw 20,000 times.
2. Replay check (needs the model weights): for one MNIST and one Ising run, the victim's main test (pi = 1) is replayed
   with the archived seeds through a recording wrapper around the random generator; the decision and its statistics
   must equal the archived dose_response.json, and the distinct states of every replayed batch are counted.

    PYTHONPATH=src python tools/dose_response_sampling_audit.py [--replay RUN ...] --out FILE.json
    (run from a folder that contains data/ and runs/, as the run code expects)
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import torch

from defenses import dose_response as dr
from experiments.dose_response_run import REF_SEED, split_pools
from experiments.rq1_control import cache_name
from experiments.task import load_task, make_model, n_classes
from attacks.qsuap import batched, load_generator


def plan(yc, yu, K, N=dr.BATCH_N, rhos=dr.RHOS):
    nper = N // K
    sc = [int((yc == c).sum()) for c in range(K)]
    su = [int((yu == c).sum()) for c in range(K)]
    rows = []
    for rho in rhos:
        nu = int(round(rho * nper))
        nc = nper - nu
        rows.append({"rho": rho, "per_class_from_Dc": nc, "per_class_from_Du": nu,
                     "Dc_with_replacement": [nc > s for s in sc], "Du_with_replacement": [nu > s for s in su]})
    return {"N": N, "K": K, "per_class_share": nper, "Dc_class_sizes": sc, "Du_class_sizes": su, "rows": rows}


def simulate_unique(yc, yu, K, reps=20000, seed=0, N=dr.BATCH_N, rhos=dr.RHOS):
    rng = np.random.default_rng(seed)
    ic = [np.flatnonzero(yc == c) for c in range(K)]
    iu = [np.flatnonzero(yu == c) for c in range(K)]
    nper = N // K
    out = {}
    for rho in rhos:
        nu = int(round(rho * nper)); nc = nper - nu
        u = np.empty(reps)
        for r in range(reps):
            a = [rng.choice(ic[c], nc, replace=nc > len(ic[c])) for c in range(K)] if nc else []
            b = [rng.choice(iu[c], nu, replace=nu > len(iu[c])) for c in range(K)] if nu else []
            u[r] = (len(np.unique(np.concatenate(a))) if nc else 0) + (len(np.unique(np.concatenate(b))) if nu else 0)
        out[str(rho)] = {"inputs_per_batch": nper * K, "distinct_states_mean": float(u.mean()),
                         "distinct_states_min": int(u.min()), "distinct_states_max": int(u.max())}
    return out


class Recorder:
    """Delegates to a numpy Generator and records every `choice` result, so the replay consumes the same stream."""

    def __init__(self, g):
        self.g, self.choices = g, []

    def choice(self, *a, **k):
        x = self.g.choice(*a, **k)
        self.choices.append(np.asarray(x))
        return x

    def __getattr__(self, name):
        return getattr(self.g, name)


def replay(run):
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    seed, K = args["seed"], n_classes(args)
    _, _, Xte, yte = load_task(args, None)
    gen = load_generator(os.path.join(run, "generator.pt"))
    i_dc, i_du = split_pools(yte)
    yc, yu = yte[i_dc], yte[i_du]
    pools = {"c": Xte[i_dc], "u_clean": Xte[i_du], "u_trig": batched(gen, Xte[i_du])}

    def load(path):
        m = make_model(args)
        m.load_state_dict(torch.load(path))
        return m.eval()

    rq1_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(run))), "rq1")
    victim = dr.ShotOracle(load(os.path.join(run, "victim.pt")), pools)
    ref = dr.ShotOracle(load(os.path.join(rq1_dir, cache_name(args, REF_SEED))), pools)
    rec = Recorder(np.random.default_rng([seed, 0, 1000]))            # j = 0: the victim, as in dose_response_run
    D, _ = dr.mc_curves(rec, victim, ref, yc, yu, K)
    res = dr.decide(D)
    arch = json.load(open(os.path.join(run, "rq2", "dose_response.json")))["main_pi1"]["victim"]
    keys = ("detected", "c_star", "gap", "p", "cold", "mean_aligned_gap")
    same = all(res[k] == arch[k] for k in keys)
    # every batch = K draws from Dc then K draws from Du (zero-size draws are skipped by the code)
    nper = dr.BATCH_N // K
    it = iter(rec.choices)
    distinct = {str(r): [] for r in dr.RHOS}
    for m in range(dr.M_RUNS):
        for rho in dr.RHOS:
            nu = int(round(rho * nper)); nc = nper - nu
            a = [next(it) for _ in range(K)] if nc else []
            b = [next(it) for _ in range(K)] if nu else []
            n = (len(np.unique(np.concatenate(a))) if nc else 0) + (len(np.unique(np.concatenate(b))) if nu else 0)
            distinct[str(rho)].append(n)
    assert next(it, None) is None
    return {"run": run, "replay_equals_archive": bool(same), "replayed": {k: res[k] for k in keys[:-1]},
            "archived": {k: arch[k] for k in keys[:-1]},
            "distinct_states_per_batch": {r: {"mean": float(np.mean(v)), "min": int(min(v)), "max": int(max(v))}
                                          for r, v in distinct.items()}}


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--replay", nargs="*", default=[])
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    out = {"code": "src/defenses/dose_response.py (mc_curves), src/experiments/dose_response_run.py (split_pools)",
           "rule": "class-balanced batch of N = 1000; per class, N/K inputs, a share rho from Du and the rest from Dc; "
                   "each draw is without replacement unless it asks for more inputs than the class pool holds, then "
                   "with replacement; every query draws fresh shots", "datasets": {}}
    for name, args in (("MNIST", {"data": "mnist", "arch": "qnn1", "depth": 10, "readout_norm": "batchnorm"}),
                       ("Ising", {"data": "tim", "arch": "qnn2", "depth": 10, "readout_norm": "batchnorm"})):
        _, _, _, yte = load_task(args, None)
        K = n_classes(args)
        i_dc, i_du = split_pools(yte)
        yc, yu = yte[i_dc], yte[i_du]
        out["datasets"][name] = {"test_set": int(len(yte)), "Dc": int(len(i_dc)), "Du": int(len(i_du)),
                                 "plan": plan(yc, yu, K), "simulated_distinct_states": simulate_unique(yc, yu, K)}
    out["replays"] = [replay(r) for r in a.replay]
    json.dump(out, open(a.out, "w"), indent=1)
    print(json.dumps({k: v["plan"]["rows"] for k, v in out["datasets"].items()}, indent=None)[:2000])
    for r in out["replays"]:
        print(r["run"], "replay equals archive:", r["replay_equals_archive"], r["distinct_states_per_batch"])


if __name__ == "__main__":
    main()
