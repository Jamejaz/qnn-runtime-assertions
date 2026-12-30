#!/usr/bin/env bash
# Readiness check on the login node (no allocation used): bash lumi/check_ready.sh   -> READY or the problems.
cd "$(dirname "$0")/.." || exit 1
B=$(for d in /pfs /scratch /projappl /project /flash; do [ -e "$d" ] && printf "%s," "$d"; done; true); B=${B%,}
if command -v singularity >/dev/null && [ -f qnn.sif ]; then
  singularity exec ${B:+--bind "$B"} qnn.sif python lumi/check_ready.py
else
  python lumi/check_ready.py
fi
