#!/bin/bash
# Entry point: reruns the run's checks behind the claimed results and tests them against pass criteria.
#
#   bash verify/run.sh                # uses python3 and 6 parallel jobs; PYTHON=... and JOBS=... override
#
# 1. The 37 jobs of jobs.txt (the run's scripts in code/, unchanged) are run in code/, in three phases (see jobs.txt).
#    Outputs go to out/<name>.txt. The scripts write their arrays to data/ and operator tables to tables/ (about 1 GB);
#    both are removed at the start of every run.
# 2. All outputs are printed, in the order of jobs.txt.
# 3. check.py tests each claim against a pass criterion (see check.py). This decides the exit status.
# 4. compare.py compares the outputs with the run's stored outputs in expected/. This is for information only:
#    residuals at the level of round-off differ between machines and library versions.
# Exit status 0 only if every job ends with its expected exit status (0, or the value of an "# expect-exit" line of
# jobs.txt) and every criterion of check.py holds. About 50 minutes on 6 cores.
cd "$(dirname "$0")" || exit 1
export PY="${PYTHON:-python3}" JOBS="${JOBS:-6}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
rm -rf out data tables && mkdir out
echo "== environment"
"$PY" -c 'import sys, numpy, scipy, sympy, mpmath, threadpoolctl; print("Python", sys.version.split()[0], "| numpy", numpy.__version__, "| scipy", scipy.__version__, "| sympy", sympy.__version__, "| mpmath", mpmath.__version__, "| threadpoolctl", threadpoolctl.__version__)'
t0=$(date +%s)
for ph in 1 2 3; do
  if [ $ph = 2 ]; then p=$JOBS; else p=1; fi
  echo "== phase $ph: $(grep -c "^$ph|" jobs.txt) jobs, $p at a time"
  grep "^$ph|" jobs.txt | cut -d'|' -f2- | xargs -d '\n' -P "$p" -n 1 bash ./run_one.sh >> out/progress.txt
done
echo "== all jobs finished in $(( $(date +%s) - t0 )) s"
fail=0
while IFS= read -r line; do
  n="${line%%|*}"; c="${line#*|}"
  read -r e s < "out/$n.status"
  x=$(awk -v n="$n" '$1 == "#" && $2 == "expect-exit" && $3 == n {print $4}' jobs.txt)
  x=${x:-0}
  echo
  echo "==== $n: python3 $c   [exit $e, expected $x, $s s]"
  cat "out/$n.txt"
  [ "$e" = "$x" ] || fail=1
done < <(grep '^[123]|' jobs.txt | cut -d'|' -f2-)
echo
echo "== pass criteria (check.py)"
"$PY" check.py || fail=1
echo
echo "== comparison with the run's stored outputs (compare.py; information only)"
"$PY" compare.py
echo
if [ "$fail" = 0 ]; then echo "ALL JOBS ENDED AS EXPECTED AND ALL CRITERIA HOLD"; else echo "FAILURE"; fi
exit $fail
