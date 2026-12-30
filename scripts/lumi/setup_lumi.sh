#!/usr/bin/env bash
# One-time setup on a LUMI login node (from the qnn_lumi folder): build the container, then test it on a
# compute node (debug partition, <= 30 min). Takes about 15-30 min in total.
#   bash lumi/setup_lumi.sh            # build on the login node, in /tmp (in-memory)
#   bash lumi/setup_lumi.sh --compute  # build inside a compute-node job instead (if the login node fails)
# The build's temporary folder must NOT be on Lustre (/projappl, /scratch, /project): Lustre is mounted
# 'nodev' and the Conda installer fails there. /tmp is used instead.
set -euo pipefail
MODE=${1:-login}
ACCOUNT=${ACCOUNT:-${LUMI_PROJECT:?set your LUMI project}}
mkdir -p lumi/logs
rm -rf .build_tmp   # left over from the first (failed) attempt, if any
BUILD="cotainr build qnn.sif --system=lumi-c --conda-env=lumi/env.yml --accept-licenses"
TMPSET='mkdir -p /tmp/$USER/qnn_build && export TMPDIR=/tmp/$USER/qnn_build SINGULARITY_TMPDIR=/tmp/$USER/qnn_build APPTAINER_TMPDIR=/tmp/$USER/qnn_build SINGULARITY_CACHEDIR=/tmp/$USER/qnn_build APPTAINER_CACHEDIR=/tmp/$USER/qnn_build'
if [ ! -f qnn.sif ]; then
  if [ "$MODE" = "--compute" ]; then
    echo "== 1/2 Building qnn.sif inside a compute-node job (small partition, 1 h limit)"
    srun --account="$ACCOUNT" --partition=small --nodes=1 --ntasks=1 --cpus-per-task=8 --mem=32G --time=01:00:00 \
         bash -lc "$TMPSET; module load CrayEnv cotainr; $BUILD; rm -rf /tmp/\$USER/qnn_build"
  else
    echo "== 1/2 Building qnn.sif on the login node in /tmp. This takes 10-20 min."
    df -h /tmp | tail -1
    eval "$TMPSET"
    if ! type module >/dev/null 2>&1; then
      for f in /usr/share/lmod/lmod/init/bash /etc/profile.d/lmod.sh /etc/profile; do [ -f "$f" ] && { set +u; source "$f"; set -u; break; }; done
    fi
    set +u; module load CrayEnv cotainr; set -u
    $BUILD
    rm -rf "/tmp/$USER/qnn_build"
  fi
else
  echo "== 1/2 qnn.sif already exists: skipping the build (delete it to rebuild)"
fi
[ -f qnn.sif ] || { echo "BUILD FAILED: see the error above (or try: bash lumi/setup_lumi.sh --compute)"; exit 1; }
BIND=$(for d in /pfs /scratch /projappl /project /flash; do [ -e "$d" ] && printf "%s," "$d"; done; true); BIND=${BIND%,}
echo "== 2/2 Testing on a compute node (debug partition): package versions + the 31 unit tests"
srun --account="$ACCOUNT" --partition=debug --nodes=1 --ntasks=1 --cpus-per-task=4 --mem=8G --time=00:30:00 \
     singularity exec --bind "$BIND" qnn.sif \
     bash -c "cd '$PWD' && export PYTHONPATH=src OMP_NUM_THREADS=4 &&"' 
       python -c "import sys, torch, numpy, scipy, sklearn, pennylane as q; print(\"python\", sys.version.split()[0], \"| torch\", torch.__version__, \"| numpy\", numpy.__version__, \"| scipy\", scipy.__version__, \"| sklearn\", sklearn.__version__, \"| pennylane\", q.__version__)";
       python -m pytest -q tests 2>&1 | tail -8' | tee lumi/logs/setup_test.txt
grep -q " passed" lumi/logs/setup_test.txt && ! grep -q "failed\|error" lumi/logs/setup_test.txt \
  && echo "SETUP OK. Next:  bash lumi/submit.sh" \
  || echo "SETUP PROBLEM: read lumi/logs/setup_test.txt before submitting."
