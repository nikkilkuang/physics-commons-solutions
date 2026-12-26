#!/bin/bash
# Entry point of the checks for PC-8431 (see ../README.md and ../proof.md, Part I §6).
#
#   bash verify/run.sh [OUTDIR]        # default OUTDIR: ./verify_out (relative to the current directory)
#
# Runs every program behind the claimed results (Theorems A, B and the Corollary of the main text; Theorems 1, 1' and 2
# of the supplement; the imported facts that the run proved itself) through run_all.py: 4 programs at a time, about
# 10 minutes on 4 cores. A few short programs start 3-6 worker processes themselves. Environment variables:
#   PYTHON=...  interpreter (default python3; needs the packages of requirements.txt)
#   JOBS=n      number of programs at a time (default 4)
#   SCALE=0     skip the random scans scan.py and scan_rings.py (about 4 minutes less)
# run_all.py prints one line per process (ok/FAILED and running time) and exits with status 0 only if every process
# passed; the negative controls pass if they report the expected number of failures. Afterwards this script prints the
# complete output of every program. None of these programs is part of a proof; they check the proofs numerically.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="${PYTHON:-python3}"
OUT="${1:-verify_out}"
case "$OUT" in /*) ;; *) OUT="$(pwd)/$OUT" ;; esac
JOBS="${JOBS:-4}"
SCALE="${SCALE:-1}"
echo "== PC-8431 checks; started $(date -u '+%Y-%m-%dT%H:%M:%SZ'); jobs $JOBS; scale $SCALE"
"$PY" -c 'import sys, numpy, scipy, sympy, mpmath, numba; print("== Python", sys.version.split()[0], "| numpy", numpy.__version__, "| scipy", scipy.__version__, "| sympy", sympy.__version__, "| mpmath", mpmath.__version__, "| numba", numba.__version__)' || exit 2
mkdir -p "$OUT"
"$PY" "$HERE/run_all.py" "$OUT" "$JOBS" "$SCALE"
status=$?
for f in "$OUT"/*.txt; do
  echo
  echo "===== $(basename "$f")"
  cat "$f"
done
echo
echo "== finished $(date -u '+%Y-%m-%dT%H:%M:%SZ'); exit status $status"
exit $status
