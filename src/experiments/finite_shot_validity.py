"""Attack validity at finite shots. Saved models only; nothing is retrained.

Table 3 computes clean accuracy (CA) and attack success rate (ASR) from exact readout expectation values
(QNN.forward reads exact <Z>). A deployed QNN estimates its readout from S shots. Here each test input's readout
is estimated from S joint shots of the model's output state (shots.z_readout samples whole bitstrings), passed
through the saved BatchNorm (eval mode) and head, and classified by argmax; S in {1024, 4096} and exact.
Populations are those of Table 3: CA on all test states, ASR on all non-target test states with the run's trigger.
The clean model of each (dataset, seed) is the one in the seed's rq1 run (identical in every run of that seed).

    python -m experiments.finite_shot_validity --run RUN [RUN ...] --out FILE.json
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import torch

from attacks.qsuap import batched, load_generator
from defenses.shots import readout_shots
from experiments.task import data_name, load_task, make_model

SHOTS = [1024, 4096]


def _model(args, path):
    m = make_model(args)
    m.load_state_dict(torch.load(path))
    m.eval()
    return m


@torch.no_grad()
def predictions(model, X, shots, seed):
    """Labels from S-shot readout (shots=None: exact expectations, as QNN.forward)."""
    post = batched(lambda z: model.states(z)[0], X)
    R = readout_shots(model, post, shots, seed=seed)
    logits = model.head(model.norm(torch.as_tensor(np.asarray(R), dtype=torch.float32)))
    return logits.argmax(1).numpy()


def evaluate(run: str) -> dict:
    torch.set_num_threads(1)
    res = json.load(open(os.path.join(run, "results.json")))
    args = res["args"]
    args["_run"] = run
    t, seed = args["target"], args["seed"]
    Xtr, ytr, Xte, yte = load_task(args, None)
    yte = np.asarray(yte)
    victim = _model(args, os.path.join(run, "victim.pt"))
    rq1 = "runs/rq1/" + ("tim_qnn2_d10_p10_s%d" if data_name(args) == "tim" else "qnn1_d10_p10_s%d") % seed
    clean = _model(args, os.path.join(rq1, "clean.pt"))
    gen = load_generator(os.path.join(run, "generator.pt"))
    gen.eval()
    nt = yte != t
    with torch.no_grad():
        Xtrig = batched(gen, Xte[nt])
    out = {"run": run, "seed": seed, "n_test": int(len(yte)), "n_nontarget": int(nt.sum()), "shots": {}}
    for S in [None] + SHOTS:
        key = "exact" if S is None else str(S)
        ca_v = float(np.mean(predictions(victim, Xte, S, 1000 + seed) == yte))
        ca_c = float(np.mean(predictions(clean, Xte, S, 2000 + seed) == yte))
        asr = float(np.mean(predictions(victim, Xtrig, S, 3000 + seed) == t))
        out["shots"][key] = {"victim_CA": ca_v, "clean_CA": ca_c, "dCA": ca_c - ca_v, "ASR": asr,
                             "step0_valid": bool(asr >= 0.90 and ca_c - ca_v <= 0.05)}
    att = res["attack"] if "attack" in res else res
    out["table3_exact"] = {k: att.get(k) for k in ("clean_model_CA", "victim_CA", "victim_ASR")}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    rows = json.load(open(a.out)) if os.path.exists(a.out) else {}
    for run in a.run:
        if run in rows:
            continue
        rows[run] = evaluate(run)
        json.dump(rows, open(a.out + ".tmp", "w"), indent=1)
        os.replace(a.out + ".tmp", a.out)
        s = rows[run]["shots"]
        print(run, " ".join(f"{k}: CA {v['victim_CA']:.3f} ASR {v['ASR']:.3f}" for k, v in s.items()), flush=True)


if __name__ == "__main__":
    main()
