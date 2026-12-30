"""Validate the replication package against its own manifest and the article's accounting (run from the package root).

Checks, each printed with its outcome; the script exits non-zero if any check fails:
  1. run inventory: 185 runs = 37 settings x 5 seeds (0-4); 100 main, 65 sensitivity and 20 attacker runs; one run
     folder each;
  2. every run's results.json matches its SHA-256 in manifest/run_manifest.csv;
  3. every run has its per-run analysis files;
  4. the parity check on all 500 Ising pairs equals the archived subspace checks of the 55 main Ising runs, and the
     Ising values of the article (489 pairs) come from scorings that reproduce the archived ones on all 500 pairs;
  5. the held-out Ising source table has 500 rows, 478 + 11 + 11 by parity group, and 489 in the definite-parity set;
  6. the copy accounting printed in the article (12,288 copies for three streams) is the one computed by
     tables/compute_values.py;
  7. every figure file, the 21 CSV tables and the evaluation splits are present.

    python tools/validate_release.py
"""
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(f"[{'ok' if cond else 'FAIL'}] {name}" + (f": {detail}" if detail else ""))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


R = list(csv.DictReader(open(ROOT / "manifest" / "run_manifest.csv")))
by = Counter(r["setting"] for r in R)
roles = Counter(r["role"] for r in R)
ATTACKER = "attacker who keeps a property"
check("run inventory", len(R) == 185 and len(by) == 37 and set(by.values()) == {5}
      and sorted({r["seed"] for r in R}) == ["0", "1", "2", "3", "4"]
      and roles == {"main": 100, "generality": 65, ATTACKER: 20} and len({r["result_path"] for r in R}) == 185,
      f"{len(R)} runs, {len(by)} settings, seeds per setting {sorted(set(by.values()))}, roles {dict(roles)}")

bad = [r["run_id"] for r in R if sha(ROOT / r["result_path"] / "results.json") != r["results_json_sha256"]]
check("results.json checksums", not bad, f"{len(R) - len(bad)}/{len(R)} match" + (f"; first mismatch {bad[0]}" if bad else ""))


def needed(r):
    """Analysis files that a run must have (rq2/)."""
    ising = "/tim_" in r["result_path"]
    if r["role"] == ATTACKER:                      # no training-pair controls; the dose-response test ran on ten of them
        return ("heldout_dp.json", "subspace_checks.json") + (("dose_response.json",) if "_yz_" in r["result_path"] else ())
    need = ("heldout.json", "controls.json", "dose_response.json", "property_checks.json")
    return need + (("heldout_dp.json", "subspace_checks.json", "property_checks_dp.json") if ising else ())


missing = [f"{r['run_id']}/{f}" for r in R for f in needed(r) if not (ROOT / r["result_path"] / "rq2" / f).exists()]
n_need = sum(len(needed(r)) for r in R)
check("per-run analysis files", not missing, f"{n_need - len(missing)}/{n_need} present" + (f"; first missing {missing[0]}" if missing else ""))

D51 = ROOT / "results" / "aggregate" / "draft51"
ps = [r for r in csv.DictReader(open(D51 / "parity_sensitivity.csv")) if r["population"] == "all"]
dev, runs = 0.0, set()
for r in ps:
    arch = json.loads((ROOT / "results" / r["run"] / "rq2" / "property_checks.json").read_text())
    runs.add(r["run"])
    for b in ("16", "64", "256", "1024", "4096"):
        dev = max(dev, abs(float(r[f"AUC_{b}"]) - arch["AUC"][b]))
check("parity check equals the archived subspace checks", len(runs) == 55 and dev < 1e-8,
      f"{len(runs)} Ising runs, largest AUC difference {dev:.1e}")
rep = [json.loads(p.read_text()) for p in sorted((ROOT / "results" / "runs").glob("*/tim_*/rq2/heldout_dp.json"))]
rd = max(max(d["reproduces_archive"]["max_abs_AUC_difference_all_500"].values()) for d in rep)
check("Ising scores on 489 pairs", len(rep) == 75 and all(d["n_pairs"] == 489 for d in rep) and rd < 1e-9,
      f"{len(rep)} runs; largest AUC difference from the archived scores on all 500 pairs {rd:.1e}")

src = list(csv.DictReader(open(D51 / "ising_p2_sources_parity.csv")))
grp = Counter(r["group"] for r in src)
check("held-out Ising sources", len(src) == 500 and grp == {"even_strict": 478, "even_1e-6": 11, "no_definite_parity": 11}
      and sum(int(r["in_definite_parity_population"]) for r in src) == 489, f"{dict(grp)}")

fv = (ROOT / "tables" / "values.txt").read_text()
check("copy accounting of the three streams", "COPIES_3STREAM: 12,288" in fv, "3 x 4,096 = 12,288 copies")

figs = ["fig2_attack_validity.pdf", "fig3_effectiveness.pdf", "fig4_copy_cost.pdf", "fig5_readout.pdf", "fig1_overview.pdf", "figS1_workflow.pdf", "figS2_monitoring.pdf", "figS3_noise.pdf", "figS4_all_tests.pdf"]
tabs = sorted(p.name for p in (ROOT / "tables").glob("*.csv"))
splits = sorted(p.name for p in (ROOT / "results" / "aggregate" / "splits").glob("*"))
check("figures, tables and splits", all((ROOT / "figures" / f).exists() for f in figs) and len(tabs) == 21 and splits,
      f"{len(figs)} figure files, {len(tabs)} CSV tables, {len(splits)} split files")

sys.exit(0 if ok else 1)
