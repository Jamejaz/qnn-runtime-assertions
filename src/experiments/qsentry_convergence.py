"""Action A19: does FastICA's iteration limit handicap the QSentry baseline?

The LUMI logs hold about 21,000 "FastICA did not converge" warnings (max_iter = 1,000 in every run).
This re-runs RQ1's training-set setting (QSentry's own setting: find the poisoned samples among those
labelled with the target) for one run, at the RQ1 shot budgets, with max_iter = 1,000 (as run) and 10,000,
and reports the best F1 and AUC of QSentry-ICA (oracle-tuned d, K), and how many fits did not converge.

    python -m experiments.qsentry_convergence --run runs/rq1/qnn1_d10_p10_s0
Writes RUN/rq2/qsentry_convergence.json.
"""
from __future__ import annotations

import argparse
import json
import os
import warnings

import numpy as np
import torch
from sklearn.exceptions import ConvergenceWarning

from attacks.qsuap import load_generator
from defenses.baselines import qsentry_best
from defenses.shots import readout_shots
from experiments.metrics import auc
from experiments.rq1_qsuap import SHOTS, f1
from experiments.task import load_task, make_model, rebuild_poison


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--max-iters", type=int, nargs="+", default=[1000, 10000])
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    args = json.load(open(os.path.join(a.run, "results.json")))["args"]
    t, seed = args["target"], args["seed"]
    Xtr, ytr, _, _ = load_task(args)
    gen = load_generator(os.path.join(a.run, "generator.pt"))
    Xp, yp, is_poison = rebuild_poison(args, Xtr, ytr, gen)
    victim = make_model(args)
    victim.load_state_dict(torch.load(os.path.join(a.run, "victim.pt")))
    victim.eval()
    pool = np.where(yp == t)[0]
    truth = is_poison[pool]
    with torch.no_grad():
        st, _ = victim.states(Xp[pool])
    out = {"run": a.run, "setting": "RQ1 training-set setting (same readout draws as rq1_qsuap)", "results": {}}
    for S in SHOTS:
        R = readout_shots(victim, st, S, seed=seed)  # same draw as rq1_qsuap
        row = {}
        for mi in a.max_iters:
            with warnings.catch_warnings(record=True) as w:
                warnings.simplefilter("always", ConvergenceWarning)
                s, flags, cfg = qsentry_best(R, truth, "ica", seed, max_iter=mi)
            row[str(mi)] = {"F1": f1(flags, truth), "AUC": auc(truth, s), "config": cfg,
                            "not_converged_fits": sum(issubclass(x.category, ConvergenceWarning) for x in w),
                            "fits": 2 * (R.shape[1] - 1)}
        out["results"][str(S)] = row
        print(f"shots={S}: " + "; ".join(f"max_iter {k}: F1 {v['F1']:.3f} AUC {v['AUC']:.3f} "
                                         f"({v['not_converged_fits']}/{v['fits']} fits not converged)"
                                         for k, v in row.items()), flush=True)
    p_out = a.out or os.path.join(a.run, "rq2", "qsentry_convergence.json")
    json.dump(out, open(p_out, "w"), indent=1)
    print("saved", p_out)


if __name__ == "__main__":
    main()
