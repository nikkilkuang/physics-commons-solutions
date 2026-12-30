#!/bin/bash
# Reproduces all quick checks of solution.md, Section 11 (computer algebra and pairing numerics) in parallel, about 1.5 minutes
# on 8 cores. Needs python3 with sympy, numpy, scipy. The finite-element test (the other scripts in fem/) is separate, see fem/README.txt.
# A check fails if its script stops with an error or prints MISMATCH, FAILED or False. Exit code: 0 if all checks pass, 1 otherwise.
# The output of every script stays in a new temporary directory, which is named at the end.
cd "$(dirname "$0")"; OUT=$(mktemp -d); export OUT OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
run() { ( cd "$1" || exit; shift; name="$(echo "$*" | tr " /" "__")"; python3 "$@" > "$OUT/$name.txt" 2>&1; c=$?; if [ $c -ne 0 ]; then echo "EXIT CODE $c" >> "$OUT/$name.txt"; fi ); }
export -f run
cat <<LIST | xargs -P 8 -L 1 bash -c 'run "$@"' _
balance pairing_numeric.py tri
balance pairing_numeric.py square
balance pairing_numeric.py tetra
balance pairing_numeric.py octa
balance pairing_numeric.py cube
balance pairing_numeric.py ico
kernel nonaxisym.py 1 1
kernel nonaxisym.py 2 1
kernel nonaxisym.py 2 2
kernel nonaxisym.py 3 2
kernel even_general.py
kernel odd_general.py
kernel check_printed.py
kernel appendix_steps.py
kernel deductions.py
balance flat_force.py tt
balance flat_force.py sp
balance check_conformal.py 1
balance check_conformal.py 2
balance check_conformal.py 3
balance check_conformal.py 4
balance check_conformal.py 5
balance outer_error.py
balance sigma_table.py
killing check_lemma.py
fem onehole_control.py
LIST
for f in "$OUT"/*.txt; do echo "== $(basename "$f" .txt)"; cut -c1-230 "$f"; done
echo; n=$(ls "$OUT"/*.txt | wc -l); bad=$(grep -l "EXIT CODE\|MISMATCH\|FAILED\|False" "$OUT"/*.txt)
if [ -n "$bad" ] || [ "$n" -ne 26 ]; then echo "SOME CHECK FAILED ($n of 26 outputs present). Files with a failure:"; echo "$bad"; exit 1; fi
echo "ALL CHECKS PASSED ($n scripts)"; echo "(outputs in $OUT)" >&2
