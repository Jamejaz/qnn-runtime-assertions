"""RQ1 control: does the QS-UAP trigger need the backdoor at all?

Trains an independent clean model (different seed, never seen by the trigger
generator, no poisoning) and measures how often the trigger alone sends
classes 1-3 to the target. Standard control in backdoor work: ASR on a clean
model separates the backdoor's effect from the trigger's adversarial effect.

    python -m experiments.rq1_control --run runs/rq1/qnn1_d10_p10_s0 [more runs ...] --seed 1

The independent model is trained once and cached, so all runs (seeds, RQ3 fidelity levels) are
tested against the same model.
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import torch

from attacks.qsuap import QSUAPGenerator, batched, load_generator, predict, states, train_qnn
from experiments.task import data_name, load_task, make_model

DEFAULT_CFG = ("mnist", "qnn1", 10, "batchnorm")  # the main runs; their cache keeps its original name


def cache_name(args: dict, seed: int) -> str:
    """One independent model per (data, architecture, depth, readout) and seed."""
    cfg = (data_name(args), args["arch"], args["depth"], args["readout_norm"])
    if cfg == DEFAULT_CFG:
        return f"independent_clean_s{seed}.pt"
    return f"independent_clean_{cfg[0]}_{cfg[1]}_d{cfg[2]}_{cfg[3]}_s{seed}.pt"


def _get_or_train(cache: str, train, wait_s: int = 30, max_wait_s: int = 6 * 3600):
    """Several cluster jobs may need the same model at once: the first creates a lock file (atomic on
    Lustre and local disks) and trains; the others wait for the finished file. Saving goes through a
    temporary file and os.replace, so a reader never sees a half-written model."""
    import time
    lock = cache + ".lock"
    os.makedirs(os.path.dirname(cache) or ".", exist_ok=True)
    while not os.path.exists(cache):
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            if time.time() - os.path.getmtime(lock) > max_wait_s:
                raise RuntimeError(f"stale lock {lock}: remove it and rerun")
            time.sleep(wait_s)
            continue
        try:
            if not os.path.exists(cache):
                state = train()
                tmp = cache + f".tmp{os.getpid()}"
                torch.save(state, tmp)
                os.replace(tmp, cache)
        finally:
            os.close(fd)
            os.remove(lock)
    return torch.load(cache)


def independent_model(args: dict, Xtr, ytr, seed: int) -> QNN:
    """Seed first, then build and train, so the initial weights are fixed by `seed`
    (7 Dec fix: the model was built before seeding, which made its start unseeded)."""
    torch.manual_seed(seed)
    m = make_model(args)
    return train_qnn(m, Xtr, ytr, epochs=args["epochs"], seed=seed)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True, help="one or more runs; their triggers are all tested")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--model-cache", default=None,
                    help="where to keep the independent clean model so several runs share it "
                         "(default: runs/rq1/<cache_name> next to the first run)")
    ap.add_argument("--data-root", default=None)
    a = ap.parse_args(argv)
    first = json.load(open(os.path.join(a.run[0], "results.json")))["args"]
    Xtr, ytr, Xte, yte = load_task(first, a.data_root)
    cache = a.model_cache or os.path.join(os.path.dirname(os.path.dirname(a.run[0].rstrip("/"))), "rq1",
                                          cache_name(first, a.seed))
    # same recipe as the run's clean model, different seed; never seen by any trigger generator
    m = make_model(first)
    m.load_state_dict(_get_or_train(cache, lambda: independent_model(first, Xtr, ytr, 1000 + a.seed).state_dict()))
    m.eval()
    ca = float(np.mean(predict(m, Xte) == yte))
    for run in a.run:
        args = json.load(open(os.path.join(run, "results.json")))["args"]
        assert cache_name(args, a.seed) == cache_name(first, a.seed), "runs need the same data and architecture"
        t = args["target"]
        gen = load_generator(os.path.join(run, "generator.pt"))
        nt = yte != t
        res = {"independent_clean_CA": ca,
               "independent_clean_fooled_by_trigger": float(np.mean(predict(m, batched(gen, Xte[nt])) == t)),
               "seed": a.seed, "model": os.path.basename(cache)}
        print(run, json.dumps(res), flush=True)
        json.dump(res, open(os.path.join(run, f"control_s{a.seed}.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
