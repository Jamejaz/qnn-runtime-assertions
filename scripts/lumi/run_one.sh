#!/usr/bin/env bash
# One RQ3 run, end to end (Linux equivalent of one loop step of scripts/run_rq3.ps1):
# attack -> detection (RQ2) -> reports -> controls (P1/C0/P2, realness), three independent models,
# realness p-values -> pre-registered 0.999 stress-test rule.
# Usage (inside the container, from the repo root):  bash lumi/run_one.sh SEED TRIGGER F
# Safe to rerun: a finished run (rq2/summary.md present) is not redone; finished control files are kept.
set -euo pipefail
S=$1; T=$2; F=$3
export PYTHONPATH=src PYTHONUNBUFFERED=1
N=${SLURM_CPUS_PER_TASK:-8}
export OMP_NUM_THREADS=$N MKL_NUM_THREADS=$N OPENBLAS_NUM_THREADS=$N
RUN=runs/rq3/qnn1_d10_p10_s${S}_${T}_F${F}
CLEAN=runs/rq1/qnn1_d10_p10_s${S}
[ -f "$CLEAN/clean.pt" ] || { echo "missing $CLEAN/clean.pt (upload runs/rq1)"; exit 2; }
for m in 1 2 3; do [ -f runs/rq1/independent_clean_s$m.pt ] || { echo "missing runs/rq1/independent_clean_s$m.pt"; exit 2; }; done
mkdir -p "$RUN"
{
  echo "date: $(date -u '+%Y-%m-%d %H:%M UTC')"; echo "machine: LUMI $(hostname)"; echo "slurm job: ${SLURM_JOB_ID:-none} task ${SLURM_ARRAY_TASK_ID:-none}"
  echo "cpu: $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2 | xargs)"; echo "threads: $N"
  python -c "import sys, torch, numpy, scipy, sklearn, pennylane as q; print('python', sys.version.split()[0]); print('torch', torch.__version__, '| threads', torch.get_num_threads()); print('numpy', numpy.__version__, '| scipy', scipy.__version__, '| scikit-learn', sklearn.__version__, '| pennylane', q.__version__)" || echo "(package versions not available)"
} > "$RUN/machine_lumi.txt"
t0=$(date +%s)
if [ -f "$RUN/rq2/summary.md" ]; then
  echo "skip (already finished): $RUN"
else
  echo "=== $RUN started $(date -u +%H:%M) ==="
  python -m experiments.rq1_qsuap --arch qnn1 --depth 10 --seed "$S" --fidelity "$F" --trigger "$T" \
         --clean-from "$CLEAN" --threads "$N"
  python -m experiments.rq2_shadow_detect --run "$RUN"
  python -m experiments.rq1_report "$RUN/results.json" > "$RUN/summary.md"
  python -m experiments.rq2_report "$RUN/rq2/results.json" > "$RUN/rq2/summary.md"
fi
# Controls (same steps as Invoke-Controls in scripts/_common.ps1)
[ -s "$RUN/rq2/controls.json" ] || python -m experiments.rq2_controls --run "$RUN"
for m in 1 2 3; do [ -s "$RUN/control_s$m.json" ] || python -m experiments.rq1_control --run "$RUN" --seed "$m"; done
[ -s "$RUN/rq2/realness_null.json" ] || python -m experiments.realness_null --run "$RUN"
# Pre-registered stress-test rule (same criterion as E1 in rq2_report.decide): if F*=0.99 is still detected
# within 1,024 copies, queue F*=0.999 for this seed and trigger.
if [ "$F" = "0.99" ]; then
  v=$(python -c "import json, sys; from experiments.rq2_report import decide; print(decide(json.load(open(sys.argv[1])))[:2])" "$RUN/rq2/results.json")
  if [ "$v" = "E1" ]; then
    echo "Rule: F*=0.99 still detected -> queue F*=0.999 ($S $T)"
    grep -qx "$S $T 0.999" lumi/stress_queue.txt 2>/dev/null || echo "$S $T 0.999" >> lumi/stress_queue.txt
  else
    echo "Rule: F*=0.99 not detected within 1,024 copies -> no 0.999 run"
  fi
fi
echo "done $RUN in $(( ($(date +%s) - t0) / 60 )) min"
