"""Two attackers that know the mirror check and the learned-support check (Ising, F* = 0.99, seeds 0-4).

They extend the parity-preserving attacker of experiments.m1_yz one step at a time:
  yzm    the same gates, each paired with its mirror image at the same angle: keeps realness, parity and mirror
         symmetry whatever the angles (attacks.qsuap, gates "yzm"). Only the gate set differs from "yz".
  yzms   starts from the trained yzm generator of the seed and trains it on for 20 epochs with a term that penalises
         the share of the trigger's deviation outside the defender's learned support. The weight of the term comes from
         experiments.support_penalty_pilot (the largest weight whose backdoor is valid on seed 0; no test was scored).
Everything else (clean model, Algorithm 1, final shrink to F*, poisoning, victim training, seeds) is the recipe of
m1_yz. Stages per run, each skipped when its output exists: attack, transfer to three independent clean models, QAE++
autoencoders (prepared as in m1_yz), all per-input tests on the held-out pairs (experiments.ising_rescore), and at the
end validity with sampled readout (experiments.finite_shot_validity). The subspace checks are scored for every Ising
run together in experiments.ising_subspace_checks.

    python -m experiments.informed_attackers --trigger yzm  --keep KEEP.csv --out DIR
    python -m experiments.informed_attackers --trigger yzms --lam-s W --keep KEEP.csv --out DIR
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time

from experiments.m1_yz import ENV, prepare_qae, sh


def run_dir(seed: int, trigger: str, fstar: float) -> str:
    return f"runs/rq3/tim_qnn2_d10_p10_s{seed}_{trigger}_F{fstar}"


def one(seed: int, a) -> str:
    run = run_dir(seed, a.trigger, a.fstar)
    os.makedirs(os.path.join(a.out, "logs"), exist_ok=True)
    t0 = time.time()
    with open(os.path.join(a.out, "logs", f"{a.trigger}_s{seed}.log"), "a") as log:
        log.write(f"=== {run} start {time.ctime()}\n")
        if not os.path.exists(os.path.join(run, "results.json")):
            cmd = ["--data", "tim", "--arch", "qnn2", "--depth", "10", "--seed", str(seed), "--fidelity", str(a.fstar),
                   "--trigger", a.trigger, "--clean-from", f"runs/rq1/tim_qnn2_d10_p10_s{seed}", "--threads", "1",
                   "--no-defenses"]
            if a.lam_s is not None:
                cmd += ["--lam-s", str(a.lam_s), "--support-term", a.support_term, "--gen-init", run_dir(seed, "yzm", a.fstar)]
            sh([sys.executable, "-m", "experiments.rq1_qsuap", *cmd], log)
        for m in (1, 2, 3):
            if not os.path.exists(os.path.join(run, f"control_s{m}.json")):
                sh([sys.executable, "-m", "experiments.rq1_control", "--run", run, "--seed", str(m)], log)
        p_rec = os.path.join(run, "rq2", "qae_prepared.json")
        if not os.path.exists(p_rec):
            json.dump(prepare_qae(run, seed), open(p_rec, "w"), indent=1)
        if not os.path.exists(os.path.join(run, "rq2", "heldout_dp.json")):
            sh([sys.executable, "-m", "experiments.ising_rescore", "--keep", a.keep, "--raw", os.path.join(a.out, "raw"),
                "--run", run], log)
        log.write(f"=== {run} done in {(time.time() - t0) / 60:.1f} min\n")
    return run


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--trigger", required=True, choices=["yzm", "yzms"])
    ap.add_argument("--lam-s", type=float, default=None)
    ap.add_argument("--support-term", default="share", choices=["share", "weight"])
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    ap.add_argument("--fstar", type=float, default=0.99)
    ap.add_argument("--keep", required=True, help="ising_p2_sources_parity.csv")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    os.environ.update({k: v for k, v in ENV.items() if k != "PYTHONPATH"})
    done = []
    for s in a.seeds:
        done.append(one(s, a))
        print("finished", done[-1], flush=True)
    subprocess.run([sys.executable, "-m", "experiments.finite_shot_validity", "--run", *done, "--out",
                    os.path.join(a.out, f"finite_shot_{a.trigger}.json")], env=ENV, check=True)
    print("all done", flush=True)


if __name__ == "__main__":
    main()
