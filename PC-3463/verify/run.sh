#!/bin/bash
# Entry point of the checks for the submission PC-3463 (see ../proof.md and ../README.md).
#
#   bash verify/run.sh [number of parallel jobs, default 4]
#
# Runs the scripts of the autonomous run that are behind the claimed results (Theorem 2, Theorem 7, Theorem 13,
# Theorem 17(i) and parts (i)-(iii) of its corollary) and behind the numbers in proof.md, Part II. It writes one
# file per run to verify/results/, prints all of them, and then runs code/check_results.py, which compares them
# with the statements of the text (PASS/FAIL per file). Exit code 0 only if all files pass.
# The script names, arguments and result-file names are those of the run's run_all.sh; this is a subset of it.
# Python 3.12 with the packages in requirements.txt; the interpreter is $PYTHON (default python3).
# Runtime: about 3 minutes with 4 jobs (157 s in the test of this package).
set -u
cd "$(dirname "$0")/code" || exit 1
NJ=${1:-4}; OUT=../results; PY=${PYTHON:-python3}
mkdir -p "$OUT"; rm -f "$OUT"/*.txt pert.pkl
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OUT PY
T0=$(date +%s)
echo "== PC-3463 checks: $("$PY" -c 'import sys; print("Python", sys.version.split()[0])')"
"$PY" -c 'import numpy, scipy, sympy, mpmath, flint; print("numpy", numpy.__version__, "| scipy", scipy.__version__, "| sympy", sympy.__version__, "| mpmath", mpmath.__version__, "| python-flint", flint.__version__)'
run() { f=$(echo "$*" | sed 's/\.py//; s/[ /()]/_/g'); "$PY" "$@" > "$OUT/$f.txt" 2>&1; echo "exit code $?" >> "$OUT/$f.txt"; echo "done: $*  ($(tail -1 "$OUT/$f.txt"))"; }
export -f run
run 02_perturbation_theory.py            # writes pert.pkl, read by scripts 03, 04, 07, 09, 10
cat <<LIST | xargs -P "$NJ" -d '\n' -I{} bash -c 'run {}'
20_full_pde.py nearmp .5 .3 16 8
20_full_pde.py nearmp .7 .2 16 8
39_small_charge_weyl.py A
40_small_charge_thermo.py E
40_small_charge_thermo.py C
01_reduction_check.py
03_full5D_order3_check.py
04_cclp_check.py
07_first_law_check.py
08_existence_system_check.py
09_nonlinear_shooting.py 1 0.4 0
09_nonlinear_shooting.py 1 0.1 0
09_nonlinear_shooting.py 1 0.7 0
10_hand_derivation_check.py
15_static_potentials_check.py
16_perturbative_uniqueness_check.py
17_unequal_spins.py A
17_unequal_spins.py D
17_unequal_spins.py BCEF
18_full5D_unequal_spins_check.py 2 1 1 0 6 3/10
18_full5D_unequal_spins_check.py 2 1 1 1 6 3/10
18_full5D_unequal_spins_check.py 3 2 2 -1 19/2 1/4
18_full5D_unequal_spins_check.py 5/2 2 0 1 7 3/5
25_myers_perry.py A
25_myers_perry.py B 0
25_myers_perry.py B 1
25_myers_perry.py B 2
25_myers_perry.py C
28_angular_sectors.py A
28_angular_sectors.py B
28_angular_sectors.py C
28_angular_sectors.py D
29_sector_monodromy.py 1/4
29_sector_monodromy.py 1/2
32_sector_classes.py A
32_sector_classes.py B
32_sector_classes.py C
33_weyl_coordinates.py A
36_no_algebraic_solution.py A
36_no_algebraic_solution.py B
36_no_algebraic_solution.py C
36_no_algebraic_solution.py D
40_small_charge_thermo.py A
40_small_charge_thermo.py B
LIST
run 40_small_charge_thermo.py D           # reads the output of script 20 (nearmp)
echo
for f in "$OUT"/*.txt; do echo "================ $(basename "$f")"; cat "$f"; done
echo
echo "================ check_results.py"
EXPECTED_RESULTS=46 "$PY" check_results.py; rc=$?
echo "wall clock $(( $(date +%s) - T0 )) s; exit code $rc"
exit $rc
