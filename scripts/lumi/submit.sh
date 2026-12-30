#!/usr/bin/env bash
# Submit RQ3 runs as one Slurm array (one run per task). From the qnn_lumi folder on a LUMI login node:
#   bash lumi/submit.sh                                  # all 25 runs in lumi/runs.txt, ${LUMI_PROJECT:?set your LUMI project}
#   bash lumi/submit.sh ${LUMI_PROJECT:?set your LUMI project} lumi/runs_core.txt      # only the 9 needed runs
#   bash lumi/submit.sh ${LUMI_PROJECT:?set your LUMI project} lumi/stress_queue.txt   # 0.999 stress tests, if any were queued
set -euo pipefail
ACCOUNT=${1:-${LUMI_PROJECT:?set your LUMI project}}
LIST=${2:-lumi/runs.txt}
[ -f "$LIST" ] || { echo "no file $LIST (nothing to submit)"; exit 1; }
N=$( (grep -v '^\s*#' "$LIST" | grep -v '^\s*$' || true) | wc -l)
[ "$N" -gt 0 ] || { echo "no runs in $LIST"; exit 1; }
[ -f qnn.sif ] || { echo "qnn.sif not found here: run  bash lumi/setup_lumi.sh  first"; exit 1; }
mkdir -p lumi/logs
echo "Submitting $N runs from $LIST to account $ACCOUNT"
sbatch --account="$ACCOUNT" --array=1-"$N" --export=ALL,RUNS_FILE="$LIST",SIF="$PWD/qnn.sif" lumi/job.sbatch
echo "Check progress with:  squeue --me    and    bash lumi/status.sh"
