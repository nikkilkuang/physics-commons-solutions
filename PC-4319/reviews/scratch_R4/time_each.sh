#!/bin/bash
# wall time of each quick check of Section 11, 6 at a time; outputs go to scratch_R4/timing
export OUT=reviews/scratch_R4/timing PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export TMPDIR=$OUT
run() { cd solution/code/$1; shift; n="$(echo "$*" | tr ' /' '__')"; s=$(date +%s.%N); python3 "$@" > "$OUT/$n.txt" 2>&1; rc=$?; e=$(date +%s.%N); echo "$(echo "$e - $s" | bc) rc=$rc $*" >> "$OUT/times.log"; }
export -f run; rm -f $OUT/times.log
printf '%s\n' "balance pairing_numeric.py ico" "balance pairing_numeric.py cube" "balance pairing_numeric.py octa" "balance pairing_numeric.py tetra" "balance pairing_numeric.py square" "balance pairing_numeric.py tri" \
 "kernel nonaxisym.py 1 1" "kernel nonaxisym.py 2 1" "kernel nonaxisym.py 2 2" "kernel nonaxisym.py 3 2" "kernel even_general.py" "kernel odd_general.py" "kernel check_printed.py" "kernel deductions.py" \
 "balance flat_force.py tt" "balance flat_force.py sp" "balance check_conformal.py 1" "balance check_conformal.py 2" "balance check_conformal.py 3" "balance check_conformal.py 4" "balance check_conformal.py 5" \
 "balance outer_error.py" "balance sigma_table.py" "killing check_lemma.py" | xargs -P 6 -L 1 bash -c 'run "$@"' _
echo DONE >> $OUT/times.log
