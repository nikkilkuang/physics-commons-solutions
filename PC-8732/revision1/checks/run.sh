#!/bin/bash
# Runs all checks of step4_stationarity.md (about a minute, at most 16 processes); output in output/.  Needs python3 with numpy, scipy, sympy.
# "run.sh clean" first deletes the cached greybody tables in data/, so that they are computed again.
cd "$(dirname "$0")" || exit 1
[ "$1" = clean ] && rm -f data/grid_const.npz data/toy*.npz data/lattice*.npz
mkdir -p output data
# the tables of the barrier first (nothing to do if they are cached)
python3 -c "import check_constants" >/dev/null & python3 -c "import sys; sys.argv = ['check_toy.py', '0', '0', '4', '1', 'low']; import check_toy" & python3 -c "import sys; sys.argv = ['check_toy.py', '0', '0', '4', '2']; import check_toy" & python3 -c "import sys; sys.argv = ['check_toy2.py', '0']; import check_toy2" & wait
run() { python3 "${@:2}" > "output/$1.txt" 2>"output/$1.err"; [ -s "output/$1.err" ] && grep -q Error "output/$1.err" && cat "output/$1.err" >> "output/$1.txt"; rm -f "output/$1.err"; }
# solvable holes: errors of the reflection law (l = 2, modulated emission); two channels that are mixed by the errors; a true hole that is not ideal (delta_5)
run check_toy_error check_toy.py 0.02 0.6 6 2 & run check_toy_two_channels check_toy2.py 0.1 0.8 5 & run check_toy_not_ideal check_toy3.py 5 &
wait
# solvable holes: emission modulated with the period of the packets; stationary emission; numbers for photons and gravitons
run check_toy_modulated check_toy.py 0 0.6 5 1 low & run check_toy_stationary check_toy.py 0 0 5 1 low & run check_constants check_constants.py &
wait
run check_inequalities check_inequalities.py & run check_identities check_identities.py & run check_lattice check_lattice.py & run check_label check_label.py &
wait
rc=0
for f in output/check_*.txt; do l=$(tail -1 "$f"); echo "$f: $l"; [ "$l" = "ALL CHECKS PASSED" ] || rc=1; done
exit $rc
