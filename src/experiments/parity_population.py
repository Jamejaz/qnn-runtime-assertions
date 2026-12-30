"""Ising parity populations and a parity-only sensitivity analysis. Saved models only.

Part A, populations. For every Ising state set used in the study (training and test sets of the data file, the 500
fresh held-out P2 sources, the trusted pool poolA = test[default_rng(8).permutation[:1000]] and its parts), count the
states by odd weight p_odd = (1 - Re<psi|P|psi>)/2, P = X^(x8):
    even (strict)   p_odd <= 1e-9
    even (1e-6)     1e-9 < p_odd <= 1e-6
    defect          1e-6 < p_odd < 1 - 1e-6     (no definite parity; the paper's definition, as property_checks.py)
    odd             p_odd >= 1 - 1e-6
Part B, sensitivity. For every main Ising run, the parity check is re-scored on the held-out P2 pairs (i) as archived
(all 500 pairs), (ii) on the pairs whose clean source has definite even parity (p_odd <= 1e-6) and (iii) on the pairs
whose source is strictly even (p_odd <= 1e-9). A pair is kept or dropped as a whole; nothing is retrained. The scores
use the exact binomial mixtures of experiments.property_checks; for (i) they must equal the archived
rq2/property_checks.json (asserted to 1e-8; the largest deviation is recorded in parity_populations.json).

    PYTHONPATH=src python -m experiments.parity_population --manifest MANIFEST.csv --data data/tim_n8_5000_1000_s0.npz --out DIR
    (from a folder with runs/ and data/; MANIFEST.csv has the columns run_id, role, setting, seed, dataset)
Writes DIR/parity_populations.json, DIR/parity_sensitivity.csv and DIR/ising_p2_sources_parity.csv (the 500 held-out
sources in the order of experiments.heldout_p2, with g, p_odd and population membership).
"""
from __future__ import annotations

import argparse
import csv
import json
import os

import numpy as np
import torch

from attacks.qsuap import batched, load_generator
from experiments.heldout_p2 import heldout_sources
from experiments.property_checks import BUDGETS, POW2, _np, auc_counts, first_reaching, p_odd_exact, reject_rate

TOL_STRICT, TOL = 1e-9, 1e-6


def bins(p, g=None):
    p = np.asarray(p, float)
    rec = {"n": int(len(p)),
           "even_strict": int((p <= TOL_STRICT).sum()),
           "even_1e-6": int(((p > TOL_STRICT) & (p <= TOL)).sum()),
           "defect": int(((p > TOL) & (p < 1 - TOL)).sum()),
           "odd": int((p >= 1 - TOL).sum())}
    assert rec["even_strict"] + rec["even_1e-6"] + rec["defect"] + rec["odd"] == rec["n"]
    d = (p > TOL) & (p < 1 - TOL)
    rec["defect_p_odd_min"] = float(p[d].min()) if d.any() else None
    rec["defect_p_odd_max"] = float(p[d].max()) if d.any() else None
    rec["defect_near_half"] = int((np.abs(p[d] - 0.5) < 1e-3).sum())
    if g is not None:
        g = np.asarray(g, float)
        rec["g_max_defect"] = float(g[d].max()) if d.any() else None
        rec["g_max_not_strict_even"] = float(g[p > TOL_STRICT].max()) if (p > TOL_STRICT).any() else None
    return rec


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--data", default="data/tim_n8_5000_1000_s0.npz")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    torch.set_num_threads(1)                         # as property_checks.py: the float32 generator output is thread-dependent
    os.makedirs(a.out, exist_ok=True)

    d = np.load(a.data)
    pops = {"train": bins(p_odd_exact(d["psi_tr"]), d["g_tr"]), "test": bins(p_odd_exact(d["psi_te"]), d["g_te"])}
    permA = np.random.default_rng(8).permutation(len(d["y_te"]))[:1000]
    pA = p_odd_exact(d["psi_te"][permA])
    gA = d["g_te"][permA]
    for name, sl in (("poolA", slice(0, 1000)), ("poolA_fit", slice(0, 300)), ("poolA_calibrate", slice(300, 400)),
                     ("poolA_deployment", slice(400, 1000))):
        pops[name] = bins(pA[sl], gA[sl])
    src, info = heldout_sources({"data": "tim", "target": 0}, {})
    gS = np.asarray(info["g"])
    S = _np(src)
    pS = p_odd_exact(S)
    pops["p2_sources"] = bins(pS, gS)
    keep = {"all": np.ones(len(pS), bool), "even_1e-6": pS <= TOL, "even_strict": pS <= TOL_STRICT}
    pops["p2_sources"]["kept"] = {k: int(v.sum()) for k, v in keep.items()}
    with open(os.path.join(a.out, "ising_p2_sources_parity.csv"), "w", newline="") as f:   # identifiers of both populations
        w = csv.writer(f)
        w.writerow(["source_index", "g", "p_odd", "group", "in_definite_parity_population", "in_strict_even_population"])
        for i, (gi, pi) in enumerate(zip(gS, pS)):
            grp = "even_strict" if pi <= TOL_STRICT else "even_1e-6" if pi <= TOL else "odd" if pi >= 1 - TOL else "no_definite_parity"
            w.writerow([i, repr(float(gi)), f"{pi:.6e}", grp, int(pi <= TOL), int(pi <= TOL_STRICT)])

    rows, maxdev = [], 0.0
    for r in csv.DictReader(open(a.manifest)):
        if r["role"] != "main" or r["dataset"] != "tim":
            continue
        run = r["run_id"]
        arch = json.load(open(os.path.join(run, "results.json")))["args"]
        assert arch.get("data") == "tim" and arch["target"] == 0
        gen = load_generator(os.path.join(run, "generator.pt"))
        with torch.no_grad():
            T = _np(batched(gen, src))
        pT = p_odd_exact(T)
        arch_pc = json.load(open(os.path.join(run, "rq2", "property_checks.json")))
        for k, m in keep.items():
            row = {"run": run, "setting": r["setting"], "seed": int(r["seed"]), "population": k, "n_pairs": int(m.sum())}
            for b in BUDGETS:
                row[f"AUC_{b}"] = auc_counts(pS[m], pT[m], b)
            row["copies_grid"] = first_reaching(pS[m], pT[m], BUDGETS)
            row["copies_pow2"] = first_reaching(pS[m], pT[m], POW2)
            row["TPR_4096"] = reject_rate(pT[m], 4096, 0)
            row["FPR_src_4096"] = reject_rate(pS[m], 4096, 0)
            if k == "all":                                   # must reproduce the archived scores exactly
                for b in BUDGETS:
                    maxdev = max(maxdev, abs(row[f"AUC_{b}"] - arch_pc["AUC"][str(b)]))
                    assert abs(row[f"AUC_{b}"] - arch_pc["AUC"][str(b)]) < 1e-8, (run, b)
                assert row["copies_grid"] == arch_pc["copies_to_095"]["grid"]
                assert abs(row["FPR_src_4096"] - arch_pc["operating_point"]["4096"]["FPR_src"]) < 1e-8
            rows.append(row)
        print(run, {row["population"]: round(row["AUC_4096"], 4) for row in rows[-3:]}, flush=True)

    pops["rescoring_check"] = {"runs": len(rows) // len(keep), "max_abs_AUC_deviation_from_archive": maxdev}
    json.dump(pops, open(os.path.join(a.out, "parity_populations.json"), "w"), indent=1)
    with open(os.path.join(a.out, "parity_sensitivity.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(json.dumps(pops["p2_sources"]))


if __name__ == "__main__":
    main()
