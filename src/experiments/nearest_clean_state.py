"""How close the triggered Ising states lie to other clean states. Saved generators only; no sampling.

For each run: the mean over the held-out sources (the pairs marked in --keep) of the largest fidelity between the
triggered state and any of the 5,000 clean training states, next to the mean fidelity with its own source. A trigger
that stays inside the learned support of the clean states can end close to another clean state, which the victim must
then tell from a triggered one.

    python -m experiments.nearest_clean_state --keep KEEP.csv --out FILE.json --run RUN [RUN ...]
"""
import argparse
import csv
import json
import os

import numpy as np
import torch

from attacks.qsuap import load_generator
from experiments.heldout_p2 import heldout_sources


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    ap.add_argument("--keep", required=True)
    ap.add_argument("--data", default="data/tim_n8_5000_1000_s0.npz")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    keep = np.array([int(r["in_definite_parity_population"]) for r in csv.DictReader(open(a.keep))], bool)
    src, info = heldout_sources({"data": "tim", "target": 0}, {})
    src, g = src[torch.as_tensor(keep)], np.array(info["g"])[keep]
    data = np.load(a.data)
    S, clean, g_clean = src.numpy().astype(np.complex128), data["psi_tr"].astype(np.complex128), data["g_tr"]
    out = {}
    for run in a.run:
        with torch.no_grad():
            T = load_generator(os.path.join(run, "generator.pt"))(src).numpy().astype(np.complex128)
        F = np.abs(T @ clean.conj().T) ** 2
        near, dg = F.max(1), g_clean[F.argmax(1)] - g
        own = np.abs((S.conj() * T).sum(1)) ** 2
        out[run] = {"pairs": int(len(T)), "fidelity_with_own_source": float(own.mean()), "fidelity_with_nearest_clean_state": float(near.mean()),
                    "median_with_nearest_clean_state": float(np.median(near)),
                    "g_of_nearest_minus_own": {"mean": float(dg.mean()), "median": float(np.median(dg)), "share_larger": float((dg > 0).mean())}}
        print(run, {k: round(v, 4) if not isinstance(v, dict) else {a_: round(b_, 3) for a_, b_ in v.items()} for k, v in out[run].items()}, flush=True)
    json.dump(out, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()
