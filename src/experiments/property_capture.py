"""Share of the trigger's deviation that a subspace check sees. Saved models only.

For a subspace V that contains the clean state psi (parity: the even sector; blank pixels: the span of the non-blank
pixels), a triggered state phi = G psi with fidelity F = |<psi|phi>|^2 puts weight p = <phi|(I - Pi_V)|phi> <= 1 - F
outside V (Proposition 1 of the paper). The capture ratio p / (1 - F) is the share of the deviation that the check can
see. Computed per input over the held-out P2 pairs of the 100 main runs, on the clean sources that lie in V
(p_clean < 1e-9).

    python -m experiments.property_capture --manifest MANIFEST.csv --out OUT.csv
"""
from __future__ import annotations

import argparse
import csv
import json
import os

import numpy as np
import pandas as pd
import torch

from attacks.qsuap import batched, load_generator
from experiments.heldout_p2 import heldout_sources
from experiments.property_checks import _np, event_prob
from experiments.task import data_name, load_task


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    torch.set_num_threads(2)
    cache, rows = {}, []
    for r in csv.DictReader(open(a.manifest)):
        if r["role"] != "main":
            continue
        run = r["run_id"]
        args = json.load(open(os.path.join(run, "results.json")))["args"]
        d = data_name(args)
        if d not in cache:
            _, _, Xte, yte = load_task(args, None)
            yte = np.asarray(yte)
            permA = np.random.default_rng(8).permutation(len(yte))[:1000]
            A = _np(Xte[permA])
            blank = (np.abs(A[:300]) ** 2).max(0) == 0
            cache[d] = (Xte, yte, permA, blank)
        Xte, yte, permA, blank = cache[d]
        src, _ = heldout_sources(args, {"yte": yte, "permA": permA, "Xte": Xte})
        with torch.no_grad():
            trig = batched(load_generator(os.path.join(run, "generator.pt")), src)
        kind = "parity" if d == "tim" else "blank pixels"
        S, T = _np(src), _np(trig)
        F = np.abs(np.einsum("ij,ij->i", S.conj(), T)) ** 2      # in double precision: the bound is tight here
        pS, pT = event_prob(S, kind, blank), event_prob(T, kind, blank)
        ok = pS < 1e-9
        cap = pT[ok] / np.maximum(1 - F[ok], 1e-12)
        viol = float((pT[ok] - (1 - F[ok])).max())
        assert viol <= 1e-6, f"Proposition 1 violated by {viol}"
        rows.append(dict(run=run, setting=r["setting"], seed=int(r["seed"]), check=kind, n_in_V=int(ok.sum()),
                         n_pairs=int(len(F)), F_mean=float(F[ok].mean()), p_mean=float(pT[ok].mean()),
                         capture_mean=float(cap.mean()), capture_median=float(np.median(cap)),
                         capture_q10=float(np.quantile(cap, 0.1)), max_p_minus_bound=viol))
        print(run, round(rows[-1]["capture_mean"], 3), flush=True)
    pd.DataFrame(rows).to_csv(a.out, index=False)


if __name__ == "__main__":
    main()
