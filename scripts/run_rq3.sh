#!/usr/bin/env bash
# RQ3: fidelity-limited and adaptive (real) triggers at F* = 0.5, 0.75, 0.9, 0.99 (literature range).
# Reuses the clean model of the matching RQ1 run (the clean model does not depend on the attack).
# Usage: bash scripts/run_rq3.sh SEED TRIGGER "F1 F2 ..."     e.g.  bash scripts/run_rq3.sh 0 full "0.5 0.75"
set -e
SEED=${1:-0}; TRIG=${2:-full}; LEVELS=${3:-"0.5 0.75 0.9 0.99"}
export PYTHONPATH=src OMP_NUM_THREADS=${OMP_NUM_THREADS:-1}
for F in $LEVELS; do
  RUN=runs/rq3/qnn1_d10_p10_s${SEED}_${TRIG}_F${F}
  python3 -m experiments.rq1_qsuap --arch qnn1 --depth 10 --seed "$SEED" --fidelity "$F" --trigger "$TRIG" \
          --clean-from runs/rq1/qnn1_d10_p10_s${SEED} --threads "$OMP_NUM_THREADS"
  python3 -m experiments.rq2_shadow_detect --run "$RUN"
  python3 -m experiments.rq1_report "$RUN/results.json" > "$RUN/summary.md"
  python3 -m experiments.rq2_report "$RUN/rq2/results.json" > "$RUN/rq2/summary.md"
  echo "done $RUN"
done
