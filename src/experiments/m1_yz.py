"""Parity-preserving attacker in the study's own pipeline (Section 4.2 and Online Resource 1, Section S7).

What changes: only the generator's gate set (attacks.qsuap, gates "yz": exp(-i theta Y_j Z_{j+1} / 2) ring layers, which
keep realness and parity). Everything else is the Ising RQ3 recipe of the real-trigger runs, unchanged: QNN2-10 with
BatchNorm, the clean model of the seed's rq1 run (--clean-from), Algorithm 1 with 50 layers and 8 angles per layer,
clip 0.5, stop at fooling rate 0.98, KD weight 0.2, no frequency loss, final common shrink to the fidelity bound F*,
10% dirty-label poisoning, 30 victim epochs; seeds 0-4; F* in {0.9, 0.99}.

Stages per run, each skipped when its output exists (a rerun after an interruption repeats nothing):
  attack     experiments.rq1_qsuap ... --trigger yz                     -> results.json, generator.pt, victim.pt
  transfer   experiments.rq1_control --seed 1, 2, 3 (cached models)       -> control_s{1,2,3}.json
  qae        the QAE++ autoencoders. qae_clean_k{5,6,7}.pt are trained on the clean training set with seed + k and do
             not depend on the trigger: they are byte-identical in every archived run of a seed, and are copied from
             those runs (identity asserted). The latent size k is chosen by the rule of qae_k_reselect (smallest
             k in 5, 6, 7 whose reconstructions keep this victim's accuracy within 0.01 on fresh labelled Ising states)
             -> rq2/qae_k_round3.json. qae_trustedall_k{k}.pt (poolA[:300], seed + k) is copied where every archived
             run of the seed holds the same file, else trained by qae_select.train_trustedall.
  heldout    experiments.heldout_p2 (all per-input tests on the 500 fresh held-out pairs)   -> rq2/heldout.json
  property   experiments.property_checks (parity)                                           -> rq2/property_checks.json
  dose       experiments.dose_response_run (model-level test, clean reference and controls) -> rq2/dose_response.json
  shots      experiments.finite_shot_validity (Step 0 at 1,024 and 4,096 shots)            -> OUT/finite_shot_yz.json

    python -m experiments.m1_yz --seeds 0 1 2 3 4 --fstar 0.9 0.99 --workers 2 --out DIR
"""
from __future__ import annotations

import argparse
import glob
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor

ENV = {**os.environ, "PYTHONPATH": "src", "OMP_NUM_THREADS": "1", "MKL_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1",
       "PYTHONUNBUFFERED": "1"}
KS = (5, 6, 7)


def run_dir(seed: int, fstar: float) -> str:
    return f"runs/rq3/tim_qnn2_d10_p10_s{seed}_yz_F{fstar}"


def attack_args(seed: int, fstar: float) -> list[str]:
    return ["--data", "tim", "--arch", "qnn2", "--depth", "10", "--seed", str(seed), "--fidelity", str(fstar),
            "--trigger", "yz", "--clean-from", f"runs/rq1/tim_qnn2_d10_p10_s{seed}", "--threads", "1"]


def sh(cmd: list[str], log) -> None:
    t = time.time()
    log.write(f"$ {' '.join(cmd)}\n")
    log.flush()
    r = subprocess.run(cmd, env=ENV, stdout=log, stderr=subprocess.STDOUT)
    log.write(f"[exit {r.returncode}, {time.time() - t:.0f} s]\n")
    log.flush()
    if r.returncode:
        raise RuntimeError(f"failed: {' '.join(cmd)}")


def sha(p: str) -> str:
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def same_seed_copy(seed: int, name: str) -> str | None:
    """Path of `name` in the archived Ising runs of this seed if every copy is byte-identical, else None."""
    files = [f for f in sorted(glob.glob(f"runs/rq3/tim_qnn2_d10_p10_s{seed}_*/rq2/{name}")) if "_yz" not in f]
    if not files or len({sha(f) for f in files}) != 1:
        return None
    return files[0]


def prepare_qae(run: str, seed: int) -> dict:
    import numpy as np
    import torch
    from attacks.qsuap import predict
    from defenses.qae import QAE, reconstruction_probs
    from experiments.qae_k_reselect import N, TOL, _np, validation_set
    from experiments.qae_select import train_trustedall
    from experiments.task import load_task, make_model
    torch.set_num_threads(1)
    rq2 = os.path.join(run, "rq2")
    os.makedirs(rq2, exist_ok=True)
    rec = {"copied": {}}
    for k in KS:
        dst = os.path.join(rq2, f"qae_clean_k{k}.pt")
        if not os.path.exists(dst):
            src = same_seed_copy(seed, f"qae_clean_k{k}.pt")
            assert src, f"qae_clean_k{k}.pt differs between archived runs of seed {seed}"
            shutil.copy(src, dst)
        rec["copied"][f"qae_clean_k{k}.pt"] = sha(dst)
    p_k = os.path.join(rq2, "qae_k_round3.json")
    if not os.path.exists(p_k):
        args = json.load(open(os.path.join(run, "results.json")))["args"]
        _, _, Xte, yte = load_task(args)
        X, y, info = validation_set(args, Xte, np.asarray(yte))
        victim = make_model(args)
        victim.load_state_dict(torch.load(os.path.join(run, "victim.pt")))
        victim.eval()
        with torch.no_grad():
            acc_o = float(np.mean(_np(predict(victim, X)) == y))
            check, chosen = {}, None
            for k in KS:
                q = QAE(N, k, 4)
                q.load_state_dict(torch.load(os.path.join(rq2, f"qae_clean_k{k}.pt")))
                acc_r = float(np.mean(_np(reconstruction_probs(q, victim, X)).argmax(1) == y))
                check[str(k)] = {"acc_reconstruction": acc_r, "acc_original": acc_o}
                if chosen is None and acc_r >= acc_o - TOL:
                    chosen = k
        rule = "smallest k within 0.01"
        if chosen is None:
            chosen, rule = int(max(KS, key=lambda k: check[str(k)]["acc_reconstruction"])), "fallback: highest accuracy"
        json.dump({"qae_k": int(chosen), "k_rq2": None,
                   "rule": "smallest k in (5,6,7) with reconstruction accuracy >= original accuracy - 0.01 (else highest)",
                   "rule_used": rule, "validation": info["kind"], "check": check,
                   "source": "experiments.m1_yz (rule of experiments.qae_k_reselect)"}, open(p_k, "w"), indent=1)
    k = int(json.load(open(p_k))["qae_k"])
    dst = os.path.join(rq2, f"qae_trustedall_k{k}.pt")
    if not os.path.exists(dst):
        src = same_seed_copy(seed, f"qae_trustedall_k{k}.pt")
        if src:
            shutil.copy(src, dst)
            rec["trustedall"] = f"copied from {src}"
        else:
            train_trustedall(run, k)
            rec["trustedall"] = "trained (qae_select.train_trustedall)"
    rec["k"], rec["qae_trustedall_sha256"] = k, sha(dst)
    return rec


def one(job: tuple[int, float, str]) -> str:
    seed, fstar, out = job
    run = run_dir(seed, fstar)
    os.makedirs(os.path.join(out, "logs"), exist_ok=True)
    t0 = time.time()
    with open(os.path.join(out, "logs", f"s{seed}_F{fstar}.log"), "a") as log:
        log.write(f"=== {run} start {time.ctime()}\n")
        if not os.path.exists(os.path.join(run, "results.json")):
            sh([sys.executable, "-m", "experiments.rq1_qsuap", *attack_args(seed, fstar)], log)
        for m in (1, 2, 3):
            if not os.path.exists(os.path.join(run, f"control_s{m}.json")):
                sh([sys.executable, "-m", "experiments.rq1_control", "--run", run, "--seed", str(m)], log)
        p_rec = os.path.join(run, "rq2", "qae_prepared.json")
        if not os.path.exists(p_rec):
            os.environ.update({k: v for k, v in ENV.items() if k != "PYTHONPATH"})
            rec = prepare_qae(run, seed)
            json.dump(rec, open(p_rec, "w"), indent=1)
            log.write(f"qae: {json.dumps(rec)}\n")
        if not os.path.exists(os.path.join(run, "rq2", "heldout.json")):
            sh([sys.executable, "-m", "experiments.heldout_p2", "--run", run, "--skip-existing"], log)
        if not os.path.exists(os.path.join(run, "rq2", "property_checks.json")):
            sh([sys.executable, "-m", "experiments.property_checks", "--run", run], log)
        if not os.path.exists(os.path.join(run, "rq2", "dose_response.json")):
            sh([sys.executable, "-m", "experiments.dose_response_run", "--run", run], log)
        log.write(f"=== {run} done in {(time.time() - t0) / 60:.1f} min\n")
    return run


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[0, 1, 2, 3, 4])
    ap.add_argument("--fstar", type=float, nargs="+", default=[0.9, 0.99])
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    jobs = [(s, f, a.out) for s in a.seeds for f in a.fstar]
    done = []
    with ProcessPoolExecutor(a.workers) as ex:
        for r in ex.map(one, jobs):
            done.append(r)
            print("finished", r, flush=True)
    shots = os.path.join(a.out, "finite_shot_yz.json")
    subprocess.run([sys.executable, "-m", "experiments.finite_shot_validity", "--run", *done, "--out", shots],
                   env=ENV, check=True)
    print("all done", flush=True)


if __name__ == "__main__":
    main()
