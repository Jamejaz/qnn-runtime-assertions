"""Pilot: does projected training give a stronger fidelity-limited trigger than the
published stopping rule + post-hoc shrink? Small and fast; it informs the RQ3 attacker choice and
is reported as a pilot, not as a result.

Same clean model, same Algorithm 1 settings (lr 1e-3, batch 64, clip 0.5), a random subset of the
non-target training states, a capped number of epochs. Metric: the clean model's fooling rate on
held-out non-target test states after the final calibration to F*.

    python -m experiments.pilot_constraint --clean runs/rq1/qnn1_d10_p10_s0/clean.pt
"""
from __future__ import annotations

import argparse
import json
import time

import numpy as np
import torch

from attacks.qsuap import QSUAPGenerator, fooling_rate, mean_fidelity, states, train_qsuap
from experiments.data import load_dataset
from models.qnn import QNN


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--clean", required=True)
    ap.add_argument("--n-train", type=int, default=3000)
    ap.add_argument("--n-test", type=int, default=1000)
    ap.add_argument("--epochs", type=int, default=5)
    ap.add_argument("--levels", type=float, nargs="+", default=[0.9, 0.99])
    ap.add_argument("--triggers", nargs="+", default=["full"])
    ap.add_argument("--modes", nargs="+", default=["shrink", "project", "shrink+project"])
    ap.add_argument("--out", default="runs/pilot_constraint.json")
    a = ap.parse_args(argv)
    Xtr, ytr, Xte, yte = load_dataset("mnist", "data", seed=0)
    rng = np.random.default_rng(0)
    itr = rng.permutation(np.where((ytr < 4) & (ytr != 0))[0])[: a.n_train]
    ite = rng.permutation(np.where((yte < 4) & (yte != 0))[0])[: a.n_test]
    Xs, Xh = states(Xtr[itr]), states(Xte[ite])
    clean = QNN(8, 10, "qnn1", n_classes=4, readout_norm="batchnorm")
    clean.load_state_dict(torch.load(a.clean))
    clean.eval()
    rows = []
    for trig in a.triggers:
        for F in a.levels:
            for mode in a.modes:
                torch.manual_seed(0)
                g = QSUAPGenerator(8, 50, real=(trig == "real"))
                t0 = time.time()
                lg = lambda m, mode=mode: print(f"[{trig} F*={F} {mode}] {m}", flush=True)  # noqa: E731
                if mode == "shrink+project":  # shrink first, then keep optimising inside the constraint
                    train_qsuap(g, clean, Xs, t=0, epochs=a.epochs, seed=0, f_star=F, constraint="shrink", log=lg)
                    with torch.no_grad():
                        g.theta.mul_(g.scale)
                    g.scale = 1.0
                    hist = train_qsuap(g, clean, Xs, t=0, epochs=a.epochs, seed=0, f_star=F, constraint="project", log=lg)
                else:
                    hist = train_qsuap(g, clean, Xs, t=0, epochs=a.epochs, seed=0, f_star=F, constraint=mode, log=lg)
                row = {"trigger": trig, "F_star": F, "constraint": mode, "epochs_run": sum("epoch" in h for h in hist),
                       "final_scale": hist[-1]["calibration_scale"],
                       "mean_fidelity_heldout": mean_fidelity(g, Xh),
                       "fooling_heldout": fooling_rate(g, clean, Xh, 0), "sec": time.time() - t0}
                rows.append(row)
                print(json.dumps(row), flush=True)
                json.dump(rows, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
