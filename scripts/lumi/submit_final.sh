#!/usr/bin/env bash
# The final LUMI submission (15 Dec 2026): every remaining task, once, in priority order. From the qnn_lumi
# folder on a LUMI login node:   bash lumi/submit_final.sh [project]
# Submits nothing unless lumi/check_ready.py prints READY (login node, no allocation used).
#   now:                     re-scoring of the 45 MNIST runs + QSentry check (46)   and   stage 1 (30):
#                            Ising published trigger, clean-label, loss ablations
#   after stage 1 has ended: stage 2 (40), Ising RQ3; a task whose F* = 0.99 run is still detected runs the
#                            pre-registered F* = 0.999 run itself, in the same task
#   after stage 2 and the re-scoring have ended: stage 3 (30), generality; then stage 3b (10), sel at F* = 0.9
# The order puts the runs the paper cannot do without first: if the allocation ran out, it would be the
# generality runs that are lost, not the main results. Each task: 2 cores, 3,900 MB (lumi/job.sbatch).
set -euo pipefail
ACCOUNT=${1:-${LUMI_PROJECT:?set your LUMI project}}
cd "$(dirname "$0")/.."
[ -f qnn.sif ] || { echo "qnn.sif not found: run this from the qnn_lumi folder"; exit 1; }
Q=$(squeue -h --me -n qnn-rescore,qnn-stage1,qnn-stage2,qnn-stage3,qnn-stage3b,qnn-phase1,qnn-phase2,qnn-rq3 2>/dev/null || true)
if [ -n "$Q" ]; then
  echo "QNN jobs are already in the queue (squeue --me). Nothing submitted."; exit 1
fi
bash lumi/check_ready.sh || { echo "Nothing submitted."; exit 1; }
mkdir -p lumi/logs
command -v lumi-allocations >/dev/null && { echo; echo "budget now:"; lumi-allocations 2>/dev/null | grep -E "$ACCOUNT" || true; }

count() { (grep -v '^\s*#' "$1" | grep -v '^\s*$' || true) | wc -l; }
sub() {  # $1 = list, $2 = job name, rest = extra sbatch options; prints the job id
  local L=$1 J=$2; shift 2
  sbatch --parsable --account="$ACCOUNT" --job-name="$J" --array=1-"$(count "$L")" "$@" \
         --export=ALL,RUNS_FILE="$L",SIF="$PWD/qnn.sif" lumi/job.sbatch
}
billing() { scontrol show job "$1" 2>/dev/null | grep -o -m1 'billing=[0-9]*' || echo "billing=?"; }

R=$(sub lumi/lists/rescore.txt qnn-rescore)
S1=$(sub lumi/lists/stage1.txt qnn-stage1)
S2=$(sub lumi/lists/stage2.txt qnn-stage2 --dependency=afterany:"$S1")
S3=$(sub lumi/lists/stage3.txt qnn-stage3 --dependency=afterany:"$S2":"$R")
S3B=$(sub lumi/lists/stage3b.txt qnn-stage3b --dependency=afterany:"$S3")
echo
echo "re-scoring : job $R   ($(count lumi/lists/rescore.txt) tasks, $(billing "$R") per task, starts now)"
echo "stage 1    : job $S1  ($(count lumi/lists/stage1.txt) tasks, $(billing "$S1"), starts now)"
echo "stage 2    : job $S2  ($(count lumi/lists/stage2.txt) tasks, after stage 1)"
echo "stage 3    : job $S3  ($(count lumi/lists/stage3.txt) tasks, after stage 2 and the re-scoring)"
echo "stage 3b   : job $S3B ($(count lumi/lists/stage3b.txt) tasks, after stage 3)"
echo "$R $S1 $S2 $S3 $S3B" > lumi/logs/jobs_final.txt
echo
echo "billing should read billing=2. Progress:  squeue --me    bash lumi/status.sh    bash lumi/cost.sh 2026-12-15"
echo "When squeue --me is empty:  bash lumi/pack_results.sh   and upload the file it names."
