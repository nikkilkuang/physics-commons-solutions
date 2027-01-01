#!/bin/bash
# Reproduces all bounds of Section 11 (about 8 minutes with 14 processes).   usage: ./run_all.sh [processes] [full]     ("full": also recompute the data file finite.npz)
# Exit status 0 only if every program succeeds; the last line of the output is then "ALL INEQUALITIES VERIFIED ...".
set -o pipefail
cd "$(dirname "$0")"; P=${1:-14}; export OPENBLAS_NUM_THREADS=$P; unset PYTHONOPTIMIZE
rm -f sup.json sup2.json cover_*.json residual.json finite.json
if [ "$2" = full ]; then python3 make_finite.py 32 40 25 50 58 43 12 100 90 1e-8 $P || exit 1; fi
{ python3 sup.py $P && python3 sup2.py $P && python3 cover.py fields $P && python3 cover.py res $P && python3 cover.py disc $P && python3 residual.py 100 $P && python3 finite.py 125 120 $P && python3 final.py; } 2>&1 | tee run_all.log
