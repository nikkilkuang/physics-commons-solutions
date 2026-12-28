#!/bin/bash
# Entry point: runs the run's checks behind the claimed results and compares every output with the run's own.
#
#   bash verify/run.sh                # uses python3 and 6 parallel jobs; PYTHON=... and JOBS=... override
#
# 1. Every line of jobs.txt (66 jobs of the run's code/run_all.sh, unchanged) is run in code/, one thread each.
#    The outputs go to out/<name>.txt.
# 2. All outputs are printed, in the order of jobs.txt.
# 3. compare.py compares each output with the run's stored output in expected/ (round-off tolerant, see compare.py).
# Exit status 0 only if every job exits with 0 and every output agrees.  About 5 minutes on 6 cores.
cd "$(dirname "$0")" || exit 1
export PY="${PYTHON:-python3}" JOBS="${JOBS:-6}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
rm -rf out && mkdir out
echo "== environment"
"$PY" -c 'import sys, numpy, scipy, sympy, mpmath; print("Python", sys.version.split()[0], "| numpy", numpy.__version__, "| scipy", scipy.__version__, "| sympy", sympy.__version__, "| mpmath", mpmath.__version__)'
echo "== running $(grep -c '^[^#]' jobs.txt) jobs, $JOBS at a time"
t0=$(date +%s)
grep '^[^#]' jobs.txt | xargs -d '\n' -P "$JOBS" -n 1 bash ./run_one.sh > out/progress.txt
echo "== all jobs finished in $(( $(date +%s) - t0 )) s"
fail=0
while IFS= read -r line; do
  n="${line%%|*}"; c="${line#*|}"
  read -r e s < "out/$n.status"
  echo
  echo "==== $n: python3 $c   [exit $e, $s s]"
  cat "out/$n.txt"
  [ "$e" = 0 ] || fail=1
done < <(grep '^[^#]' jobs.txt)
echo
echo "== comparison with the run's stored outputs (expected/)"
"$PY" compare.py || fail=1
echo
if [ "$fail" = 0 ]; then echo "ALL JOBS EXITED WITH 0 AND ALL OUTPUTS AGREE"; else echo "FAILURE"; fi
exit $fail
