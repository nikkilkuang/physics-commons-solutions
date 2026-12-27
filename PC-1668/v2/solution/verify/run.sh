#!/bin/bash
# Runs every check in parallel and writes check_output.txt. Each script prints True or False behind every statement that it tests.
# Exit status 1 if a script crashes, prints "False", or prints no "True" at all.
cd "$(dirname "$0")"
out=$(mktemp -d)
jobs_list=("check_kerr.py" "check_wave_symbolic.py" "check_wave_numeric.py A" "check_wave_numeric.py B" "check_wave_numeric.py C" "check_numbers.py" "check_flux.py" "check_kid.py" "check_future_cut.py" "check_appendix.py" "check_weyl.py")
i=0; pids=()
for j in "${jobs_list[@]}"; do OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 $j > "$out/$i" 2>&1 & pids+=($!); i=$((i+1)); done
bad=0; for k in "${!pids[@]}"; do wait ${pids[$k]} || { bad=1; echo "FAILED: ${jobs_list[$k]}" >> "$out/$k"; }; done
: > check_output.txt
for k in "${!jobs_list[@]}"; do
  echo "== ${jobs_list[$k]}" >> check_output.txt; cat "$out/$k" >> check_output.txt
  grep -q "True" "$out/$k" || { bad=1; echo "NO TEST PASSED: ${jobs_list[$k]}" >> check_output.txt; }
done
grep -q "False" check_output.txt && bad=1
[ $bad = 0 ] && echo "ALL CHECKS PASSED: $(grep -o "True" check_output.txt | wc -l) statements tested" >> check_output.txt || echo "SOME CHECK FAILED" >> check_output.txt
rm -rf "$out"; cat check_output.txt; exit $bad
