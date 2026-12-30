#!/usr/bin/env bash
# Install the final package (15 Dec 2026). From the qnn_lumi folder on LUMI:
#   tar xzf qnn_lumi_final_1215.tar.gz      (creates update_final/ here)
#   bash update_final/install.sh
# Code (src, tests, lumi, scripts) is REPLACED by the verified version. Run folders, models and data are only
# ADDED: a file that already exists here is never overwritten (cp -n), so LUMI's own results stay as they are.
# Ends with the readiness check (login node, no allocation used).
set -euo pipefail
U=update_final
[ -d "$U/code/src" ] && [ -f qnn.sif ] || { echo "run this from the qnn_lumi folder (with qnn.sif), after unpacking"; exit 1; }
Q=$(squeue -h --me -n qnn-rescore,qnn-stage1,qnn-stage2,qnn-stage3,qnn-stage3b,qnn-phase1,qnn-phase2,qnn-rq3 2>/dev/null || true)
[ -z "$Q" ] || { echo "QNN jobs are in the queue (squeue --me): nothing installed; wait until they finish"; exit 1; }
mkdir -p lumi/lists/old_1210
for f in phase1 phase2; do [ -f lumi/lists/$f.txt ] && mv lumi/lists/$f.txt lumi/lists/old_1210/; done
rm -f lumi/submit_stage.sh
before=$(find runs -type f 2>/dev/null | wc -l)
cp -r "$U/code/." .
cp -rn "$U/runs/." runs/ 2>/dev/null || true   # existing files are kept; the readiness check below verifies every input
mkdir -p data && cp -n "$U/data/"* data/ 2>/dev/null || true
chmod +x lumi/*.sh
echo "code replaced; run files: $before -> $(find runs -type f | wc -l) (existing files kept)"
echo
bash lumi/check_ready.sh
