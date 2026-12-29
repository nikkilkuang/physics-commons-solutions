#!/bin/bash
# Runs check 9 of the run (check_future_cut.py, unchanged) and three checks written during the preparation of this
# submission (c10_*.py). Writes check_output.txt next to this script. Each script prints True or False behind every
# statement that it tests. Exit status 1 if a script crashes, prints "False", or prints no "True" at all.
# Usage: bash verify/run.sh            (uses python3; set PYTHON=/path/to/python to choose another interpreter)
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
jobs_list=(check_future_cut.py c10_stability.py c10_second_effect.py c10_horizon.py)
out=$(mktemp -d)
pids=()
for k in "${!jobs_list[@]}"; do "$PY" -I "${jobs_list[$k]}" > "$out/$k" 2>&1 & pids+=($!); done
bad=0
for k in "${!pids[@]}"; do wait "${pids[$k]}" || { bad=1; echo "FAILED: ${jobs_list[$k]}" >> "$out/$k"; }; done
: > check_output.txt
echo "Python $("$PY" -c 'import sys; print(sys.version.split()[0])'), sympy $("$PY" -c 'import sympy; print(sympy.__version__)'), mpmath $("$PY" -c 'import mpmath; print(mpmath.__version__)')" >> check_output.txt
for k in "${!jobs_list[@]}"; do
  echo "== ${jobs_list[$k]}" >> check_output.txt; cat "$out/$k" >> check_output.txt
  grep -q "True" "$out/$k" || { bad=1; echo "NO TEST PASSED: ${jobs_list[$k]}" >> check_output.txt; }
done
grep -q "False" check_output.txt && bad=1
[ $bad = 0 ] && echo "ALL CHECKS PASSED: $(grep -o "True" check_output.txt | wc -l) statements tested" >> check_output.txt || echo "SOME CHECK FAILED" >> check_output.txt
rm -rf "$out"; cat check_output.txt; exit $bad
