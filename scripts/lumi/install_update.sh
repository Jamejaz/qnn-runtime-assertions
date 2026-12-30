#!/usr/bin/env bash
# Install the 10 Dec 2026 update into an existing qnn_lumi folder. From the qnn_lumi folder on LUMI:
#   tar xzf ../qnn_lumi_update_1210.tar.gz      (creates update_1210/ here)
#   bash update_1210/install_update.sh
# Code (src, tests, lumi, scripts) is REPLACED by the new version. Run folders and models are only ADDED:
# a file that already exists on LUMI is never overwritten (cp -n), so LUMI's own results stay as they are.
set -euo pipefail
U=update_1210
[ -d "$U/code" ] && [ -d "$U/runs" ] || { echo "run this from the qnn_lumi folder, after unpacking the update"; exit 1; }
[ -f qnn.sif ] || echo "warning: qnn.sif is not in this folder (is this the qnn_lumi folder?)"
before=$(find runs -type f 2>/dev/null | wc -l)
cp -r "$U/code/." .
cp -rn "$U/runs/." runs/
mkdir -p data && cp -n "$U/data/"* data/ 2>/dev/null || true
chmod +x lumi/*.sh
after=$(find runs -type f | wc -l)
echo "code updated; run files: $before -> $after (existing files kept)"
echo "next: bash lumi/preflight.sh    then    bash lumi/submit_all.sh"
