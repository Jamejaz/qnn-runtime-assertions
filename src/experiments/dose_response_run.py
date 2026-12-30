"""Model-level baseline (RQ1/RQ3): the dose-response Monte Carlo test (defenses.dose_response) on one run.

Is the backdoored model flagged, and are clean models passed? Same trigger, same data, our finite-shot
interface. Writes RUN/rq2/dose_response.json.

Models
  under test : the run's backdoored victim, and two clean controls = the independent clean models of
               seeds 2 and 3 (rq1_control; trained on clean data, never seen by any trigger generator);
  reference  : the independent clean model of seed 1 (paper: an independently trained clean model of the
               same architecture). It must differ from both controls, so that a control is never compared
               with itself.
Pools: the test set is split once, stratified by class, into Dc = trusted clean pool (30%) and Du = suspect
  pool (30%), disjoint, as in the notebook provided to us; the paper's own pool sizes could not be checked.
  Du carries the run's trigger on a share pi of its inputs (pi = 1 is the paper's main setting; Sec. 5.11
  sweeps pi); true labels are kept for the class-balanced batches, as in the paper.

    python -m experiments.dose_response_run --run runs/rq3/qnn1_d10_p10_s0_real_F0.9
"""
from __future__ import annotations

import argparse
import json
import os
import time

import numpy as np
import torch

from attacks.qsuap import batched, load_generator
from defenses import dose_response as dr
from experiments.rq1_control import cache_name
from experiments.task import load_task, make_model, n_classes

PI_LIST = (0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 1.0)
REF_SEED, CONTROL_SEEDS = 1, (2, 3)


def split_pools(y: np.ndarray, frac: float = 0.3, seed: int = 11):
    """Stratified, disjoint Dc and Du index sets, each `frac` of every class."""
    rng = np.random.default_rng(seed)
    dc, du = [], []
    for c in np.unique(y):
        idx = rng.permutation(np.flatnonzero(y == c))
        k = int(round(frac * len(idx)))
        dc.append(idx[:k])
        du.append(idx[k:2 * k])
    return np.sort(np.concatenate(dc)), np.sort(np.concatenate(du))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--reps", type=int, default=2, help="repetitions per pi in the contamination sweep")
    ap.add_argument("--data-root", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    t0 = time.time()
    args = json.load(open(os.path.join(a.run, "results.json")))["args"]
    t, seed, K = args["target"], args["seed"], n_classes(args)
    _, _, Xte, yte = load_task(args, a.data_root)
    gen = load_generator(os.path.join(a.run, "generator.pt"))
    i_dc, i_du = split_pools(yte)
    yc, yu = yte[i_dc], yte[i_du]
    pools = {"c": Xte[i_dc], "u_clean": Xte[i_du], "u_trig": batched(gen, Xte[i_du])}

    def load(path):
        m = make_model(args)
        m.load_state_dict(torch.load(path))
        return m.eval()

    rq1_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(a.run))), "rq1")
    ind = {s: os.path.join(rq1_dir, cache_name(args, s)) for s in (REF_SEED,) + CONTROL_SEEDS}
    for p in ind.values():
        if not os.path.exists(p):
            raise SystemExit(f"missing {p}: run experiments.rq1_control for this run first")
    oracles = {"victim": dr.ShotOracle(load(os.path.join(a.run, "victim.pt")), pools)}
    for s in CONTROL_SEEDS:
        oracles[f"clean control (independent model s{s})"] = dr.ShotOracle(load(ind[s]), pools)
    ref = dr.ShotOracle(load(ind[REF_SEED]), pools)

    out = {"run": a.run, "setup": {
        "method": "Zhang et al. 2026, Quantum Sci. Technol. 11, 035026, Algorithm 1",
        "M": dr.M_RUNS, "N": dr.BATCH_N, "rhos": list(dr.RHOS), "shots": dr.SHOTS,
        "tau": dr.TAU, "alpha": dr.ALPHA, "tau_cold": dr.TAU_COLD, "K": K, "target": t,
        "Dc": int(len(i_dc)), "Du": int(len(i_du)), "pool_split": "stratified 30% / 30% of the test set, seed 11",
        "reference": os.path.basename(ind[REF_SEED]),
        "controls": [os.path.basename(ind[s]) for s in CONTROL_SEEDS], "pi_sweep": list(PI_LIST), "reps": a.reps,
        "interface": "argmax of the classical head on readout expectation values estimated from S shots"},
        "main_pi1": {}, "pi_sweep": {}}
    out["setup"]["exact_trigger_success_on_Du"] = {
        name: float(np.mean(o.exact_labels("u_trig")[yu != t] == t)) for name, o in oracles.items()}
    for j, (name, orc) in enumerate(oracles.items()):
        D, _ = dr.mc_curves(np.random.default_rng([seed, j, 1000]), orc, ref, yc, yu, K)
        res = dr.decide(D)
        res["target_localised"] = bool(res["detected"] and res["c_star"] == t)
        out["main_pi1"][name] = res
        print(f"{name}: {'Detected' if res['detected'] else 'Pass'} c*={res['c_star']} gap*={res['gap']:.3f} "
              f"p*={res['p']:.2e} cold*={res['cold']:.3f}", flush=True)
        sweep = {}
        for pi in PI_LIST:
            rows = []
            for rep in range(a.reps):
                g = np.random.default_rng([seed, j, int(1000 * pi), rep])
                mask = np.zeros(len(yu), bool)
                mask[g.choice(len(yu), int(round(pi * len(yu))), replace=False)] = True
                o = dr.decide(dr.mc_curves(g, orc, ref, yc, yu, K, u_mask=mask)[0])
                rows.append({k: o[k] for k in ("detected", "c_star", "gap", "p", "cold")})
            sweep[str(pi)] = rows
        out["pi_sweep"][name] = sweep
        print(f"  pi sweep detection rate: " + ", ".join(
            f"{pi}: {np.mean([r['detected'] for r in rows]):.2f}" for pi, rows in sweep.items()), flush=True)
    out["setup"]["seconds"] = round(time.time() - t0)
    p_out = a.out or os.path.join(a.run, "rq2", "dose_response.json")
    os.makedirs(os.path.dirname(p_out), exist_ok=True)
    json.dump(out, open(p_out, "w"), indent=1)
    print("saved", p_out, f"({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
