#!/usr/bin/env bash
# Status of every task in the run lists (stages of 15 Dec) (or the lists given). Usage: bash lumi/status.sh [list ...]
# Runs a small Python helper inside the container (a few seconds on the login node).
[ -f lumi/logs/stress_runs.txt ] && EXTRA=lumi/logs/stress_runs.txt
LISTS=${*:-lumi/lists/rescore.txt lumi/lists/stage1.txt lumi/lists/stage2.txt lumi/lists/stage3.txt lumi/lists/stage3b.txt ${EXTRA:-}}
B=$(for d in /pfs /scratch /projappl /project /flash; do [ -e "$d" ] && printf "%s," "$d"; done; true); B=${B%,}
singularity exec ${B:+--bind "$B"} qnn.sif python lumi/list_folders.py $LISTS > lumi/logs/status.txt
column -t -s $'\t' lumi/logs/status.txt
echo; echo "summary:"; cut -f3 lumi/logs/status.txt | sort | uniq -c
[ -f lumi/stress_queue.txt ] && { echo; echo "0.999 stress tests queued (submit with lumi/submit.sh PROJECT lumi/stress_queue.txt):"; cat lumi/stress_queue.txt; }
true
