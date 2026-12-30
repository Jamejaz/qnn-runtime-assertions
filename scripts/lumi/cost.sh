#!/usr/bin/env bash
# What my LUMI jobs were billed, from Slurm's own records: billing units (AllocTRES billing=) x elapsed time,
# summed per job name, with each name's task states and peak memory (MaxRSS of the batch step).
# Running jobs count their time so far; pending jobs count nothing yet (a pending array is one row).
#   bash lumi/cost.sh                  since 1 Dec 2026
#   bash lumi/cost.sh 2025-01-01       since a given date
S=${1:-2026-12-01}
echo "billed core-hours of $USER's jobs since $S (Slurm accounting):"
sacct -n -P -S "$S" --format=JobID,JobName,State,ElapsedRaw,AllocTRES,MaxRSS | awk -F'|' '
function gib(x,  u, v) { if (x == "") return 0; u = substr(x, length(x)); v = x + 0
  if (u == "K") return v / 1048576; if (u == "M") return v / 1024; if (u == "G") return v; return v / 1073741824 }
$1 !~ /\./ {                       # one line per job or array task
  b = 0; n = split($5, t, ","); for (i = 1; i <= n; i++) if (t[i] ~ /^billing=/) { split(t[i], v, "="); b = v[2] }
  name[$1] = $2; split($3, st, " "); k = $2
  h[k] += b * $4 / 3600; c[k]++; cnt[k, st[1]]++; seen[st[1]] = 1; tot += b * $4 / 3600
  if (b > 0) { if ((k in bil) && bil[k] != b) bil[k] = "mixed"; else bil[k] = b }
  next }
$1 ~ /\.batch$/ {                  # the batch step carries the peak memory
  id = $1; sub(/\.batch$/, "", id); k = name[id]; m = gib($6); if (m > mx[k]) mx[k] = m }
END {
  printf "%-16s %5s %8s %9s %8s  %s\n", "job name", "rows", "billing", "core-h", "peak GiB", "states"
  for (k in h) { s = ""; for (x in seen) if (cnt[k, x]) s = s x "=" cnt[k, x] " "
    printf "%-16s %5d %8s %9.1f %8.2f  %s\n", k, c[k], (k in bil ? bil[k] : "-"), h[k], mx[k], s }
  printf "%-16s %5s %8s %9.1f\n", "TOTAL", "", "", tot }'
echo "(project total, all members: lumi-allocations)"
