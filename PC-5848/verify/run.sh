#!/bin/sh
# Runs every check cited in proof.md (about 6 minutes on one core) and prints the output of each run.
# Usage:  sh verify/run.sh [python] > out.txt; diff out.txt check_output.txt
#         (default python: python3; tested with Python 3.12.16 and the versions in requirements.txt)
# Run times are removed from the printed output, so that it can be compared with check_output.txt.
# Each run prints "ok" or "FAILED" (a script fails if one of its own tests fails). Exit code 1 if a run fails.
# The scripts are run with a plain interpreter (not -I) because some import helpers from this directory.
cd "$(dirname "$0")" || exit 1
PY=${1:-python3}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
# mpmath's pure-Python backend, as in the original run: with gmpy2 the last digit of one round-off residual (B1) changes
export MPMATH_NOGMPY=1
"$PY" -c "import sys, numpy, scipy, sympy, mpmath, flint, numba; print('Python', sys.version.split()[0], '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__, '(backend', mpmath.libmp.BACKEND + ') | python-flint', flint.__version__, '| numba', numba.__version__)" || exit 1
status=0; failed=""
# remove run times such as "(1.3s)", "(4.5 s)" or ", 42 s" at the end of a line
norm() { sed -E 's/\(?[0-9]+(\.[0-9]+)? ?s\)?$//; s/, [0-9]+(\.[0-9]+)? s$//; s/ +$//'; }
run() {  # run <name> <script> [args]
    name=$1; shift
    echo; echo "=== $name: $*"
    if "$PY" "$@" > .run.log 2>&1; then r=ok; else r=FAILED; status=1; failed="$failed $name"; fi
    norm < .run.log; echo "--- $r $name"
    rm -f .run.log
}
# Cited in §1.3 and §§3-4 (Theorem A)
run B1    check_B1_np_equations.py
run B6    check_B6_psi1_zero.py
run A4    check_A4_radial_solutions.py
run A3_s  check_A3_indicial_curvature.py s
run A3_v  check_A3_indicial_curvature.py v
run F1    check_F1_symbolic_modes.py
run A1    check_A1_psi0_formula.py
# Cited in §§5-10 (Theorem B(a), Lemma 9.2, Proposition 9.6, and Theorem R for z0<3)
run B2    check_B2_frame_orders.py curv
run G1    check_G1_frame_orders_generic.py
run B34   check_B34_corner_and_tidal_formula.py
run G2    check_G2_boosted_kerr.py
run G3    check_G3_bondi_nonpeeling.py
run C1    check_C1_kerr_static.py
run F3    check_F3_boost.py
run flat_spin2  flat_spin2.py      # the flat spin-2 solutions behind the prediction that A2 tests
run A2    check_A2_regular_solution.py
run E4    check_E4_two_tetrads.py
run E5    check_E5_weights.py
run F5    check_F5_explicit_amplitude.py
run E2    check_E2_exact.py
run B5_J1_z1.5  check_B5_rw_evolution.py 1.5 1 0 0.1 4000 1
run B5_J1_z2.5  check_B5_rw_evolution.py 2.5 1 0.5 0.1 4000 1
run B5_J2_z2    check_B5_rw_evolution.py 2 1 0.5 0.1 4000 2
# Cited in §11 (z0=3, Theorem H)
run H4    check_H4_ingoing_invariant.py
run H1    check_H1_ricci_null.py
run H2    check_H2_orders_scri.py
run H6    check_H6_curvature_components.py
run H5    check_H5_radial_gauge.py
# Cited in §§12.2, 12.3 and 12.7 (3<z0<4)
run H7_ab check_H7_np_constants.py ab
run H7_c  check_H7_np_constants.py c
run H7_d  check_H7_np_constants.py d
run W     check_W_homogeneous.py exact
# Numerical evidence for the amplitude in Theorem R (linear theory; section "Theorem R" of proof.md)
run B5_z1.2   check_B5_rw_evolution.py 1.2 1 1 0.1 4000
run B5_z2     check_B5_rw_evolution.py 2 1 0.5 0.1 4000
run B5_z2.5   check_B5_rw_evolution.py 2.5 1 0.5 0.1 4000
run B5_z3.5   check_B5_rw_evolution.py 3.5 1 0 0.1 4000
run C2_z1.5   check_C2_kerr_tail.py 0.9 2 2 112 2 400 2
run C2_z2.5   check_C2_kerr_tail.py 0.9 2 2 200 1 1600 2 42 2.5
echo
if [ $status -eq 0 ]; then echo "all runs ok"; else echo "FAILED:$failed"; fi
exit $status
