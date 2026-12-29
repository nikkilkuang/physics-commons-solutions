#!/bin/bash
# Entry point: runs the run's checks behind the claimed results and compares every output with the run's own.
#
#   bash verify/run.sh                # uses python3 and 6 parallel jobs; PYTHON=... and JOBS=... override
#
# 1. Each of the 9 scripts in code/ (the run's scripts, unchanged; listed in jobs.txt) is run with python3 -I,
#    one thread each, at most JOBS at a time.  The outputs go to out/<name>.txt.
# 2. All outputs are printed, in the order of jobs.txt.
# 3. compare.py compares each output with the run's stored output in expected/ (round-off tolerant, see compare.py).
# Exit status 0 only if every script exits with 0 and every output agrees.  About 2 minutes on 6 cores.
cd "$(dirname "$0")" || exit 1
export PY="${PYTHON:-python3}" JOBS="${JOBS:-6}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
rm -rf out && mkdir out
names=$(sed -e 's/#.*//' -e 's/[[:space:]]*$//' jobs.txt | grep -v '^$')
echo "== environment"
"$PY" -I -c 'import sys, numpy, sympy, mpmath; print("Python", sys.version.split()[0], "| numpy", numpy.__version__, "| sympy", sympy.__version__, "| mpmath", mpmath.__version__)'
echo "== running $(echo "$names" | wc -l) scripts, $JOBS at a time"
t0=$(date +%s)
echo "$names" | xargs -P "$JOBS" -n 1 bash ./run_one.sh > out/progress.txt
echo "== all scripts finished in $(( $(date +%s) - t0 )) s"
fail=0
for n in $names; do
  read -r e s < "out/$n.status"
  echo
  echo "==== $n: python3 -I code/$n.py   [exit $e, $s s]"
  cat "out/$n.txt"
  [ "$e" = 0 ] || fail=1
done
echo
echo "== comparison with the run's stored outputs (expected/)"
"$PY" -I compare.py || fail=1
echo
if [ "$fail" = 0 ]; then echo "ALL SCRIPTS EXITED WITH 0 AND ALL OUTPUTS AGREE"; else echo "FAILURE"; fi
exit $fail
