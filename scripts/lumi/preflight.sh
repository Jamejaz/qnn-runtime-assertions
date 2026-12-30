#!/usr/bin/env bash
# Dry run before submitting (10 Dec 2026 plan), on the LUMI 'debug' partition (<= 30 min, a few core-hours).
#   bash lumi/preflight.sh [project]
# Checks, inside the container on a compute node:
#   1. the unit tests (41 or more, including the new options and the dose-response statistics);
#   2. every line of the three run lists parses, and every file a task needs exists
#      (MNIST runs to re-score, clean models and triggers reused by phase 1, Ising data, independent models);
#   3. every analysis script end to end on one finished run, with small settings (catches crashes before
#      45 tasks hit them).
# Prints PREFLIGHT OK at the end, or the first problem.
set -euo pipefail
ACCOUNT=${1:-${LUMI_PROJECT:?set your LUMI project}}
[ -f qnn.sif ] || { echo "qnn.sif not found here: run  bash lumi/setup_lumi.sh  first"; exit 1; }
mkdir -p lumi/logs
B=$(for d in /pfs /scratch /projappl /project /flash; do [ -e "$d" ] && printf "%s," "$d"; done; true); B=${B%,}
srun --account="$ACCOUNT" --partition=debug --nodes=1 --ntasks=1 --cpus-per-task=4 --mem=8G --time=00:30:00 \
  singularity exec ${B:+--bind "$B"} qnn.sif bash -c '
set -euo pipefail
cd "'"$PWD"'"; export PYTHONPATH=src
echo "== 1/3 unit tests"; python -m pytest -q tests 2>&1 | tail -3
echo "== 2/3 run lists and the files they need"
python - <<EOF
import os, sys
sys.path.insert(0, "lumi")
from list_folders import folder_of
bad = []
need = ["runs/rq1/independent_clean_s%d.pt" % m for m in (1, 2, 3)] + ["data/tim_n8_5000_1000_s0.npz"]
n = 0
for lst in ("lumi/lists/rescore.txt", "lumi/lists/phase1.txt", "lumi/lists/phase2.txt"):
    for line in open(lst):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        n += 1
        kind, *rest = line.split()
        if kind in ("RESCORE", "A19"):
            for f in ("results.json", "generator.pt", "victim.pt", "rq2/results.json", "rq2/controls.json"):
                need.append(os.path.join(rest[0], f))
        else:
            folder_of(rest)  # parses the arguments like the real task does
            if "phase1" in lst:
                for opt, f in (("--clean-from", "clean.pt"), ("--gen-from", "generator.pt")):
                    if opt in rest:
                        need.append(os.path.join(rest[rest.index(opt) + 1], f))
missing = sorted(set(p for p in need if not os.path.exists(p)))
print(f"{n} tasks parsed; {len(set(need))} files checked; missing: {len(missing)}")
for p in missing[:20]:
    print("  MISSING", p)
sys.exit(1 if missing else 0)
EOF
echo "== 3/3 every analysis script end to end on one finished run, with small settings (results thrown away)"
R=runs/rq3/qnn1_d10_p10_s2_real_F0.9; T=$(mktemp -d)
python -m experiments.helstrom_per_input --run $R --n-eval 100 --out $T/h.json | tail -1
python -m experiments.rq2_controls --run $R --copies 16 --n-eval 100 --sizes 50 --draws 1 --out $T/c.json | tail -1
python -m experiments.rq2_controls --run $R --pairs all --copies 16 --n-eval 100 --sizes --out $T/ca.json | tail -1
python -m experiments.controls_baselines --run $R --copies 16 --n-eval 100 --draws 1 --out $T/b.json 2>/dev/null | tail -1
python -m experiments.dose_response_run --run $R --reps 0 --out $T/d.json 2>/dev/null | tail -1
echo "PREFLIGHT OK"
' 2>&1 | tee lumi/logs/preflight.txt
