"""Exact sign structure of the held-out P2 pairs. Saved models only; no sampling.

The earlier analysis computed these fractions on the training pairs (journal_audit.py M2, global_x_sign.py "exact").
The article reports P2 on the held-out pairs of heldout_p2.py, so the same quantities are computed here on those pairs:
  X-basis strings (global_x_sign): share of states with a negative exact <X_S> over all 255 strings, the 36 strings
      of weight <= 2, and the 16 strings read by the shadow sign test;
  amplitudes (journal_audit M2, real triggers only): share of triggered states with a negative amplitude, median
      negative mass, share of zero amplitudes in the sources, smallest source amplitude.

    python -m experiments.heldout_structure --run RUN [RUN ...] --out FILE [--keep ising_p2_sources_parity.csv]
With --keep, an Ising run uses only the pairs whose clean source has definite parity (experiments.ising_rescore).
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import torch

from attacks.qsuap import batched
from experiments import global_x_sign as gx
from experiments.heldout_p2 import N_REF, _np, heldout_sources
from experiments.rq2_controls import build_sets


def one(run: str, keep=None) -> dict:
    torch.set_num_threads(1)
    args = json.load(open(os.path.join(run, "results.json")))["args"]
    args["_run"] = run
    _, ix = build_sets(args, 1000, 1000, N_REF, None)
    src, _ = heldout_sources(args, ix)
    trig = batched(ix["gen"], src)
    S = {"src": _np(src).astype(np.complex128), "trig": _np(trig).astype(np.complex128)}
    if keep is not None and args.get("data") == "tim":
        S = {k: v[keep] for k, v in S.items()}
    out = {"run": run, "n": int(len(S["src"])), "exact": {}}
    for k, v in S.items():
        e = gx.xdist(v) @ gx.SIGN.T
        out["exact"][k] = {"neg_any255": float((e.min(1) < -1e-9).mean()), "neg_w12": float((e[:, gx.W12].min(1) < -1e-9).mean()),
                           "neg_ring16": float((e[:, gx.RING16].min(1) < -1e-9).mean()), "min": float(e.min())}
    if "real" in str(args.get("trigger", "")) or np.abs(S["trig"].imag).max() < 1e-5:
        re_, sr = S["trig"].real, S["src"].real
        out["amplitudes"] = {"trig_max_imag": float(np.abs(S["trig"].imag).max()),
                             "frac_neg_amplitude": float((re_.min(1) < -1e-6).mean()),
                             "median_neg_mass": float(np.median((np.clip(-re_, 0, None) ** 2).sum(1))),
                             "src_frac_zero_amp": float((np.abs(sr) < 1e-12).mean()), "src_min_amp": float(sr.min())}
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--keep", default=None)
    a = ap.parse_args(argv)
    keep = None
    if a.keep:
        from experiments.ising_rescore import kept_sources
        keep = kept_sources(a.keep)
    res = json.load(open(a.out)) if os.path.exists(a.out) else {}
    for run in a.run:
        if run in res:
            continue
        res[run] = one(run, keep)
        json.dump(res, open(a.out + ".tmp", "w"), indent=1)
        os.replace(a.out + ".tmp", a.out)
        e = res[run]["exact"]
        print(run, f"trig neg255 {e['trig']['neg_any255']:.3f} src neg255 {e['src']['neg_any255']:.3f}",
              res[run].get("amplitudes", {}).get("frac_neg_amplitude", ""), flush=True)


if __name__ == "__main__":
    main()
