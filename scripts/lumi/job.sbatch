#!/bin/bash -l
# Slurm array job: one line of a run list per task, on the LUMI-C 'small' partition.
# Submit with lumi/submit_final.sh (15 Dec, the final batch) or lumi/submit.sh (one list).
# 2 cores and 3,900 MB: billed max(2 cores, ceil(3.9 GB / 2 GB) = 2) = 2 core-hours per hour (LUMI billing
# page). Speed-up is at most linear, so fewer cores never cost more; measured on 15 Dec (cloud, 1 vs 2 threads):
# training kernels gain nothing from a second thread, shadow sampling 1.6x. Batch 1 (8 cores) peaked at 2.79 GiB,
# the full re-scoring at 2.53 GB (README_LUMI.md, 15 Dec).
#SBATCH --job-name=qnn-rq3
#SBATCH --partition=small
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=2
#SBATCH --mem=3900M
#SBATCH --time=48:00:00
#SBATCH --output=lumi/logs/%x_%A_%a.out
set -euo pipefail
LIST=${RUNS_FILE:-lumi/lists/rescore.txt}
LINE=$(grep -v '^\s*#' "$LIST" | grep -v '^\s*$' | sed -n "${SLURM_ARRAY_TASK_ID}p")
[ -n "$LINE" ] || { echo "no line $SLURM_ARRAY_TASK_ID in $LIST"; exit 1; }
echo "task $SLURM_ARRAY_TASK_ID: $LINE on $(hostname)"
B=$(for d in /pfs /scratch /projappl /project /flash; do [ -e "$d" ] && printf "%s," "$d"; done; true); B=${B%,}
singularity exec ${B:+--bind "$B"} "${SIF:-qnn.sif}" bash lumi/run_task.sh $LINE
