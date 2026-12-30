#!/usr/bin/env bash
# Run RQ1 (attack + output-based defenses) and RQ2 (input-state detection) for one training seed.
# (The independent clean-model control is run separately: python -m experiments.rq1_control --run RUN --seed N)
# Usage: bash scripts/run_seed.sh SEED [ARCH] [DEPTH]
set -e
SEED=$1; ARCH=${2:-qnn1}; DEPTH=${3:-10}
export PYTHONPATH=src OMP_NUM_THREADS=${OMP_NUM_THREADS:-1}
RUN=runs/rq1/${ARCH}_d${DEPTH}_p10_s${SEED}
python3 -m experiments.rq1_qsuap --arch "$ARCH" --depth "$DEPTH" --seed "$SEED" --threads "$OMP_NUM_THREADS"
python3 -m experiments.rq2_shadow_detect --run "$RUN"
python3 -m experiments.rq1_report "$RUN/results.json" > "$RUN/summary.md"
python3 -m experiments.rq2_report "$RUN/rq2/results.json" > "$RUN/rq2/summary.md"
echo "done seed $SEED"
