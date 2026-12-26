#!/usr/bin/env bash
# Entry point of the checks of this package: bash verify/run.sh
# Runs 42 checks (39 in parallel, then 3 that use several processes themselves), applies the pass criterion of each
# to the numbers it prints, and then prints the full output of every script.  Exit status 0 if all checks pass.
# About 4-8 minutes with NPROC=4 (default).  Environment variables: PYTHON (default python3), NPROC, CHECK_OUT.
set -u
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
NPROC=${NPROC:-4}
export CHECK_OUT=${CHECK_OUT:-$(pwd)/outputs}
mkdir -p "$CHECK_OUT"; rm -f "$CHECK_OUT"/*.txt
echo "== environment"
"$PY" -c "import sys,platform,numpy,scipy,sympy,mpmath,numba; print('python',sys.version.split()[0],platform.machine(),'| numpy',numpy.__version__,'scipy',scipy.__version__,'sympy',sympy.__version__,'mpmath',mpmath.__version__,'numba',numba.__version__)"
echo "== summary: PASS/FAIL, command, run time, pass criterion"
"$PY" run_checks.py "$NPROC"; status=$?
echo "== full output of each script (file names: command with non-alphanumeric characters replaced by _)"
# (tr removes the NUL bytes that the Fortran ODE solver of scipy writes into its warnings)
for f in "$CHECK_OUT"/*.txt; do echo "---- $(basename "$f")"; tr -d '\000' < "$f"; done
echo "== exit status $status"
exit $status
