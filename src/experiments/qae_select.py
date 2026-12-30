"""The QAE++ latent size each run uses for its trusted autoencoder.

qae_k_reselect.py re-applies the rule of rq2_shadow_detect.py on clean states that no evaluation set uses and
writes RUN/rq2/qae_k_round3.json for every run. Where that file exists its k is used; otherwise the k chosen in
the run's RQ2 (rq2/results.json). The two agree in 160 of 165 runs.

    python -m experiments.qae_select --reselect FILE        # write the per-run files from qae_k_reselect.json
    python -m experiments.qae_select --train RUN [RUN ...]  # train qae_trustedall_k{k}.pt where it is missing
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import torch

N = 8


def saved_k(run: str) -> int:
    return int(json.load(open(os.path.join(run, "rq2", "results.json")))["setup"]["qae_k"])


def chosen_k(run: str) -> int:
    p = os.path.join(run, "rq2", "qae_k_round3.json")
    return int(json.load(open(p))["qae_k"]) if os.path.exists(p) else saved_k(run)


def write_overrides(reselect_file: str) -> int:
    d = json.load(open(reselect_file))
    n = 0
    for r in d["runs"]:
        rec = {"qae_k": r["k_disjoint"], "k_rq2": r["k_saved"], "rule": d["rule"], "rule_used": r["rule_used"],
               "validation": r["validation"], "check": r["check_disjoint"], "source": os.path.basename(reselect_file)}
        json.dump(rec, open(os.path.join(r["run"], "rq2", "qae_k_round3.json"), "w"), indent=1)
        n += 1
    return n


def train_trustedall(run: str, k: int | None = None, out: str | None = None) -> str:
    """The trusted QAE of controls_baselines.py (same data, initial parameters and number of steps) at latent k."""
    from defenses.qae import QAE, train_qae
    from experiments.rq2_controls import build_sets
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    args["_run"] = run
    seed = args["seed"]
    k = chosen_k(run) if k is None else k
    sets, ix = build_sets(args, 1000, 1000, 400, None)
    n_fit = int(0.75 * 400)
    steps = 10 * int(np.ceil(len(ix["Xtr"]) / 64))
    epochs = int(np.ceil(steps / np.ceil(n_fit / 64)))
    path = out or os.path.join(run, "rq2", f"qae_trustedall_k{k}.pt")
    assert out is not None or not os.path.exists(path), f"{path} exists; nothing is overwritten"
    torch.manual_seed(seed + k)
    q = QAE(N, k, 4)
    train_qae(q, sets["poolA"][:n_fit], epochs=epochs, seed=seed)
    torch.save(q.state_dict(), path)
    return path


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--reselect")
    ap.add_argument("--train", nargs="*")
    ap.add_argument("--check-recipe", help="retrain RUN's existing trusted QAE into a temp file and compare")
    a = ap.parse_args(argv)
    torch.set_num_threads(1)
    if a.reselect:
        print("wrote", write_overrides(a.reselect), "files")
    if a.check_recipe:
        import tempfile
        k = saved_k(a.check_recipe)
        tmp = os.path.join(tempfile.mkdtemp(), "q.pt")
        train_trustedall(a.check_recipe, k, tmp)
        new, old = torch.load(tmp), torch.load(os.path.join(a.check_recipe, "rq2", f"qae_trustedall_k{k}.pt"))
        assert set(new) == set(old)
        same = all(torch.equal(new[n], old[n]) for n in old if not torch.is_floating_point(old[n]))
        diff = max(float((new[n] - old[n]).abs().max()) for n in old if torch.is_floating_point(old[n]))
        print("non-float buffers identical:", same)
        print(f"recipe check {a.check_recipe} k={k}: max |param difference| = {diff:.3e}")
    for run in a.train or []:
        if not os.path.exists(os.path.join(run, "rq2", f"qae_trustedall_k{chosen_k(run)}.pt")):
            print("trained", train_trustedall(run), flush=True)


if __name__ == "__main__":
    main()
