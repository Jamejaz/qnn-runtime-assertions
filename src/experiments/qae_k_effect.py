"""Effect of the re-selected QAE++ latent size in the five Ising runs where it changed.

For each run, held-out P2 AUC of the QAE++ fidelity and full scores (exactly as heldout_p2.evaluate scores them) with
  saved    the trusted QAE of the run's RQ2 latent size, as saved (trained on the original machine),
  same_k   the same recipe and latent size retrained here (training is deterministic here, but not bitwise the
           same across machines), which measures retraining variation alone,
  new_k    the same recipe at the re-selected latent size.

    python -m experiments.qae_k_effect --out FILE RUN [RUN ...]
"""
from __future__ import annotations

import argparse
import json
import os
import tempfile

import numpy as np
import torch

from attacks.qsuap import batched
from defenses.qae import QAE, qae_scores
from experiments.heldout_p2 import BUDGETS, N, N_FIT, N_REF, det_metrics, heldout_sources
from experiments.qae_select import chosen_k, saved_k, train_trustedall
from experiments.rq2_controls import build_sets
from experiments.task import make_model


def scores(run, qae_path, k, T, victim, budgets):
    q = QAE(N, k, 4)
    q.load_state_dict(torch.load(qae_path))
    out = {}
    for m in budgets:
        sq = {x: qae_scores(q, victim, T[x], m, seed=17) for x in ("src", "trig")}
        sc = qae_scores(q, victim, T["poolA"][N_FIT:N_REF], m, seed=17)
        out[str(m)] = {part: det_metrics(sq["src"][part], sq["trig"][part], sc[part])["AUC"] for part in ("fidelity", "full")}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("runs", nargs="+")
    a = ap.parse_args(argv)
    torch.set_num_threads(1)
    res = {}
    for run in a.runs:
        args = json.load(open(os.path.join(run, "results.json")))["args"]
        args["_run"] = run
        sets, ix = build_sets(args, 1000, 1000, N_REF, None)
        src, _ = heldout_sources(args, ix)
        T = {"poolA": sets["poolA"], "src": src, "trig": batched(ix["gen"], src)}
        victim = make_model(args)
        victim.load_state_dict(torch.load(os.path.join(run, "victim.pt")))
        victim.eval()
        k0, k1 = saved_k(run), chosen_k(run)
        tmp = train_trustedall(run, k0, os.path.join(tempfile.mkdtemp(), "same_k.pt"))
        res[run] = {"k_saved": k0, "k_new": k1,
                    "saved": scores(run, os.path.join(run, "rq2", f"qae_trustedall_k{k0}.pt"), k0, T, victim, BUDGETS),
                    "same_k": scores(run, tmp, k0, T, victim, BUDGETS),
                    "new_k": scores(run, os.path.join(run, "rq2", f"qae_trustedall_k{k1}.pt"), k1, T, victim, BUDGETS)}
        r = res[run]
        print(run, f"k {k0}->{k1}", " ".join(f"{v}: fid {r[v]['4096']['fidelity']:.3f} full {r[v]['4096']['full']:.3f}"
                                             for v in ("saved", "same_k", "new_k")), flush=True)
        json.dump(res, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
