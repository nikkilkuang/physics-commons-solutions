#!/bin/bash
# usage: run_all.sh [jobs] [n ...]
# Runs parts 1, 2, 3 of proof_one_u1.py for every n, one n after the other; jobs = number of processes (part 1) and of FLINT threads (part 2).  Output in out_n<n>.txt.
# Results of earlier runs are deleted first.  The exit status is 0 only if every part ended without an error and part 3 printed "RESULT n=..: PROVED" for every n.
cd "$(dirname "$0")" || exit 2
export OPENBLAS_NUM_THREADS=1
J=${1:-5}; [ $# -gt 0 ] && shift; L=${*:-2 3 4 5 6 7 8 9 10 11 12 13 14 15 16}
for n in $L; do rm -f data/part1_n$n.* data/part2_n$n.* out_n$n.txt; done
bad=0
for n in $L; do
  if { python3 proof_one_u1.py 1 $n $J && python3 proof_one_u1.py 2 $n $J && python3 proof_one_u1.py 3 $n; } > out_n$n.txt 2>&1; then :
  else echo "RESULT n=$n: NOT PROVED (a part of the program failed)" >> out_n$n.txt; bad=1; fi
  tail -n 1 out_n$n.txt
  [ "$(tail -n 1 out_n$n.txt)" = "RESULT n=$n: PROVED" ] || bad=1
done
[ $bad -eq 0 ] && echo "ALL PROVED" || echo "NOT ALL PROVED"
exit $bad
