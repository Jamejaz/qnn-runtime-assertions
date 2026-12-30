"""Pilot: a realness (imaginarity) test as a detector.

Amplitude-encoded classical data (and real Hamiltonian ground states) are real states, so every Pauli
string with an odd number of Y's has expectation 0 on clean inputs. Score = sum of squared shadow
estimates of the 1- and 2-local odd-Y Paulis (Y_q; XY, YX, ZY, YZ on ring pairs). This is the local
part of the realness witness sum_{P odd-Y} <P>^2 used in the resource theory of imaginarity
(Hickey & Gour 2018; Wu et al., PRL 126, 090401, 2021). No reference set and no training; the null
distribution is pure shot noise. Blind by construction to triggers that keep states real.

Protocols as in experiments.control_class (P1 as RQ2, P2 trigger only, C0 label flip only).

    python pilot_symmetry.py RUN [RUN ...]     (PYTHONPATH=src)
"""
import json, sys, os, numpy as np, torch
from attacks.qsuap import load_generator, poison_dataset, states
from defenses import features, shadows
from experiments.data import load_dataset
from experiments.metrics import auc, tpr_at_fpr
N = 8; PAIRS = features.default_pairs(N)
def oddY(fe):
    s = fe["single"][:, :, 1]                                   # <Y_q>
    p = fe["pair"]; pm = np.stack([p[:, :, 0, 1], p[:, :, 1, 0], p[:, :, 2, 1], p[:, :, 1, 2]], -1).reshape(len(s), -1)  # XY YX ZY YZ
    return np.concatenate([np.asarray(s), np.asarray(pm)], 1)
for run in sys.argv[1:]:
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    Xtr, ytr, Xte, yte = load_dataset("mnist", "data", seed=0)
    k = ytr < 4; Xtr, ytr = states(Xtr[k]), ytr[k]
    gen = load_generator(os.path.join(run, "generator.pt"))
    Xp, yp, isp = poison_dataset(Xtr, ytr, gen, 0, args["rate"], np.random.default_rng(args["seed"]))
    pool = np.where(yp == 0)[0]; truth = isp[pool]
    r = np.random.default_rng(9)
    neg = r.permutation(pool[~truth])[:1000]; pos = r.permutation(pool[truth])[:1000]
    sets = {"neg0": Xp[neg], "trig": Xp[pos], "src": Xtr[pos]}
    y = np.r_[np.zeros(1000, bool), np.ones(1000, bool)]
    ex = {kk: oddY(features.exact_local_features(v, N, PAIRS)) for kk, v in sets.items()}
    line = [f"{run.split('/')[-1]}: exact max|oddY| clean {np.abs(ex['src']).max():.1e}, trig mean sum sq {np.mean((ex['trig']**2).sum(1)):.2e}"]
    banks = {kk: shadows.sample_shadows(v, N, 4096, seed=60 + i) for i, (kk, v) in enumerate(sets.items())}
    for S in (256, 1024, 4096):
        fe = {kk: oddY(shadows.estimate_local(banks[kk][0][:, :S], banks[kk][1][:, :S], PAIRS)) for kk in sets}
        sc = {kk: (v ** 2).sum(1) for kk, v in fe.items()}
        line.append(f"S={S}: P1 AUC {auc(y, np.r_[sc['neg0'], sc['trig']]):.3f} TPR5 {tpr_at_fpr(y, np.r_[sc['neg0'], sc['trig']]):.2f} | "
                    f"P2 AUC {auc(y, np.r_[sc['src'], sc['trig']]):.3f} TPR5 {tpr_at_fpr(y, np.r_[sc['src'], sc['trig']]):.2f} | "
                    f"C0 AUC {auc(y, np.r_[sc['neg0'], sc['src']]):.3f}")
    print("\n  ".join(line), flush=True)
