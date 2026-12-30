"""Reanalyses of saved results: attack details, run manifest and analysis environment.
Nothing is recomputed from models: every value is read from runs/final_tables/runs.csv (the 165 LUMI runs),
results/qip_journal/revision_audit.json (revision_audit.py on the 100 main runs) and the run folders.

Writes into --out:
  attack_details.json   per main setting: clean and victim accuracy, Delta CA, the victim's target rate on clean
                        non-target test inputs (base rate), minimum per-class recall, fidelity 5-95% range, ASR n
  run_manifest.csv      one row per run (165): configuration, seed, Step 0, accuracies, ASR, fidelity, artifacts
                        present and the sha256 of results.json
  environment.txt       interpreter and package versions of this analysis environment, the declared requirements,
                        and the LUMI environment as its job scripts record it
    python -m experiments.revision_tables --out ../results/qip_journal/revision
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
import os
import platform
import sys

import numpy as np
import pandas as pd

MAIN_SETTINGS_PREFIX = ("MNIST | QNN1-10 | 10% dirty-label | ", "Ising | QNN2-10 | 10% dirty-label | ")


def is_main(setting: str) -> bool:
    return setting.startswith(MAIN_SETTINGS_PREFIX) and setting.count("|") == 3


def attack_details(R: pd.DataFrame, audit: dict) -> dict:
    A = pd.DataFrame(audit["C_D_runs"]).rename(columns={"run": "run"})
    A["min_recall"] = A.victim_recall_by_class.apply(lambda d: min(d.values()))
    M = R[R.setting.apply(is_main)].merge(
        A[["run", "victim_target_rate_on_clean_nontarget_test", "min_recall", "n_test_nontarget",
           "fidelity_P2_sources_mean", "fidelity_test_mean"]], on="run", how="left", validate="one_to_one")
    assert len(M) == 100 and M.min_recall.notna().all(), len(M)
    assert np.allclose(M.clean_model_CA - M.victim_CA, M.CA_drop)
    out = {}
    for st, g in M.groupby("setting", sort=False):
        out[st] = {"n_seeds": int(len(g)), "clean_CA_mean": float(g.clean_model_CA.mean()),
                   "victim_CA_mean": float(g.victim_CA.mean()), "victim_CA_min": float(g.victim_CA.min()),
                   "dCA_mean": float(g.CA_drop.mean()), "dCA_max": float(g.CA_drop.max()),
                   "ASR_mean": float(g.victim_ASR.mean()), "ASR_n_nontarget_test": int(g.n_test_nontarget.iloc[0]),
                   "base_rate_mean": float(g.victim_target_rate_on_clean_nontarget_test.mean()),
                   "base_rate_max": float(g.victim_target_rate_on_clean_nontarget_test.max()),
                   "min_class_recall": float(g.min_recall.min()),
                   "fid_q05_min": float(g["trigger_fidelity_quantiles_0.05"].min()),
                   "fid_q95_max": float(g["trigger_fidelity_quantiles_0.95"].max()),
                   "fid_mean": float(g.trigger_fidelity_mean.mean()),
                   "fid_P2_sources_minus_test_maxabs": float((g.fidelity_P2_sources_mean - g.fidelity_test_mean).abs().max()),
                   "step0_valid": int(g.step0_valid.sum())}
    return out


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def manifest(R: pd.DataFrame) -> pd.DataFrame:
    cols = ["run", "data", "arch", "depth", "rate", "poison", "readout", "lam1", "lam2", "trigger", "fidelity", "seed",
            "setting", "step0_valid", "clean_model_CA", "victim_CA", "CA_drop", "victim_ASR", "trigger_fidelity_mean",
            "trigger_fidelity_quantiles_0.05", "trigger_fidelity_quantiles_0.95", "independent_fooled_mean"]
    M = R[cols].copy().rename(columns={"fidelity": "fidelity_target_Fstar"})
    M.insert(1, "role", np.where(M.setting.apply(is_main), "main", "generality"))
    M["generator_pt"] = [os.path.exists(os.path.join(r, "generator.pt")) for r in M.run]
    M["victim_pt"] = [os.path.exists(os.path.join(r, "victim.pt")) for r in M.run]
    M["rq2_results"] = [os.path.exists(os.path.join(r, "rq2", "results.json")) for r in M.run]
    M["results_json_sha256"] = [sha256(os.path.join(r, "results.json")) for r in M.run]
    return M


def environment() -> str:
    lines = [f"Analysis environment (cloud machine, revision reanalyses of 22 Dec 2026)",
             f"python {sys.version.split()[0]} on {platform.platform()}"]
    for mod in ("numpy", "scipy", "torch", "pennylane", "sklearn", "pandas", "matplotlib"):
        try:
            lines.append(f"{mod} {importlib.import_module(mod).__version__}")
        except Exception as e:                       # noqa: BLE001
            lines.append(f"{mod} not importable here ({type(e).__name__})")
    lines += ["", "Declared requirements (requirements.txt):"]
    lines += ["  " + l.rstrip() for l in open("requirements.txt") if l.strip()]
    lines += ["", "Training and re-scoring runs: LUMI (CSC), as set up by lumi/setup_lumi.sh and lumi/job.sbatch:"]
    for f in ("lumi/setup_lumi.sh", "lumi/job.sbatch"):
        if os.path.exists(f):
            keep = [l.rstrip() for l in open(f) if any(k in l for k in ("module load", "pip install", "python", "#SBATCH"))]
            lines += [f"  [{f}]"] + ["    " + l for l in keep[:25]]
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--tables", default="runs/final_tables")
    ap.add_argument("--audit", default="../results/qip_journal/revision_audit.json")
    ap.add_argument("--out", default="../results/qip_journal/revision")
    a = ap.parse_args(argv)
    os.makedirs(a.out, exist_ok=True)
    R = pd.read_csv(os.path.join(a.tables, "runs.csv"))
    assert len(R) == 165, len(R)
    det = attack_details(R, json.load(open(a.audit)))
    json.dump(det, open(os.path.join(a.out, "attack_details.json"), "w"), indent=1)
    M = manifest(R)
    M.to_csv(os.path.join(a.out, "run_manifest.csv"), index=False)
    open(os.path.join(a.out, "environment.txt"), "w").write(environment())
    print(f"{len(det)} main settings; manifest {len(M)} runs ({(M.role == 'main').sum()} main), "
          f"all artifacts present: {bool(M[['generator_pt', 'victim_pt']].all().all())}")


if __name__ == "__main__":
    main()
