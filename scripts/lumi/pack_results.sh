#!/usr/bin/env bash
# Pack every run folder of the run lists (finished or not), the new independent models and the job logs
# into one file to download. Usage (qnn_lumi folder on LUMI): bash lumi/pack_results.sh  ->  lumi_results_$D.tar.gz
set -euo pipefail
D=$(date +%m%d)
LISTS="lumi/lists/rescore.txt lumi/lists/stage1.txt lumi/lists/stage2.txt lumi/lists/stage3.txt lumi/lists/stage3b.txt"
[ -f lumi/stress_queue.txt ] && LISTS="$LISTS lumi/stress_queue.txt"
[ -f lumi/logs/stress_runs.txt ] && LISTS="$LISTS lumi/logs/stress_runs.txt"   # F*=0.999 runs made inside tasks
B=$(for d in /pfs /scratch /projappl /project /flash; do [ -e "$d" ] && printf "%s," "$d"; done; true); B=${B%,}
DIRS=$(singularity exec ${B:+--bind "$B"} qnn.sif python lumi/list_folders.py --folders $LISTS | sort -u)
MODELS=$(ls runs/rq1/independent_clean_*_s*.pt 2>/dev/null || true)
tar czf lumi_results_$D.tar.gz $DIRS $MODELS lumi/logs $( [ -f lumi/stress_queue.txt ] && echo lumi/stress_queue.txt )
echo "wrote lumi_results_$D.tar.gz ($(du -h lumi_results_$D.tar.gz | cut -f1)) with $(echo "$DIRS" | wc -w) run folders"
