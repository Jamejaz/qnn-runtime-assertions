"""Count the Ising states without definite parity.

For g > 0 the ground state of the transverse-field Ising model is even under P = X^{(x)8}. Below g ~ 0.03 the two
lowest levels are closer than double precision and the eigensolver can return a mixture of the even and odd ground
states. A state counts as a defect when its odd weight p_odd = (1 - Re<psi|P|psi>)/2 exceeds TOL. P|i> = |255 - i>,
so <psi|P|psi> is the overlap of psi with its index-reversed copy.

    PYTHONPATH=src python -m experiments.ising_parity_defects --data data/tim_n8_5000_1000_s0.npz --out OUT_DIR
"""
import argparse
import json
from pathlib import Path

import numpy as np

TOL = 1e-6


def p_odd(psi):
    return (1.0 - np.einsum("ij,ij->i", psi.conj(), psi[:, ::-1]).real) / 2.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default="data/tim_n8_5000_1000_s0.npz")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    d = np.load(a.data)
    rec = {}
    for s in ("tr", "te"):
        psi, g = d["psi_" + s], d["g_" + s]
        p = p_odd(psi)
        bad = p > TOL
        rec[s] = {"n": int(len(g)), "without_definite_parity": int(bad.sum()), "share": round(float(bad.mean()), 4),
                  "g_max_defect": float(g[bad].max()), "n_g_below_0.03": int((g < 0.03).sum()),
                  "p_odd_values": [float(v) for v in np.unique(np.round(p[bad], 1))]}   # range of the defects' odd weight, 1 decimal
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "ising_parity_defects.json").write_text(json.dumps(rec, indent=1))
    print(json.dumps(rec))


if __name__ == "__main__":
    main()
