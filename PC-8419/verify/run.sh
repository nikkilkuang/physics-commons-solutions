#!/bin/bash
# Reruns the checks behind the claimed results (Theorems 2(a), 1, 4, 5(a), 6 of proof.md), from this folder:
#   bash verify/run.sh            (the output of a run from an empty copy is ../check_output.txt)
# Needs Python 3.12 as python3 with the packages of requirements.txt. The 29 jobs run one after another; three of them
# use a pool of at most 4 processes. About 6 minutes.
# code/ holds copies of the run's scripts (solution/code/), byte-identical except that in check_trapped_surface.py and
# ring_pulse.py four matrix products a@b.c are written a @ b.c (whitespace only, same AST; a privacy scan reads a@b.c
# as an e-mail address). expected/ holds the run's stored outputs (solution/data/). Each job writes to out/. A job passes if it exits with status 0 and prints no line containing FAIL.
# Afterwards every output is compared with the stored one, with printed run times masked (compare.py); this comparison
# is reported, but it is not a pass criterion, because the last digits of floating-point output may depend on the
# machine and on library versions.
cd "$(dirname "$0")" || exit 2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
rm -rf out; mkdir -p out
echo "== environment"
python3 -c "import platform, numpy, scipy, sympy, mpmath; print('Python', platform.python_version(), '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__)"
echo
# claim | output file | script and arguments   (as in the run's run_all.sh)
JOBS='Thm 2(a): Lemma 3.1|check_planar_equations.txt|check_planar_equations.py
Thm 2(a): Lemmas 3.1, 3.2, (3.8)|check_reduced_system.txt|check_reduced_system.py
Thm 2(a): Prop. 3.4 (numerical illustration)|planar_N24.txt|planar_collapse.py 24
Thm 2(a): Prop. 3.4 (numerical illustration)|planar_N30.txt|planar_collapse.py 30
Thm 2(a): Prop. 3.4 (numerical illustration)|planar_N36_h3e-4.txt|planar_collapse.py 36 3e-4
Thm 2(a): Lemma 4.1|check_trapped_surface.txt|check_trapped_surface.py
Thm 1: Lemmas 6.1(i), 6.2|check_general_system.txt|check_general_system.py
Thm 1: Lemma 6.1(ii)|check_axisym_bianchi.txt|check_axisym_bianchi.py
Thm 1: Lemma 6.2|check_general_aspects.txt|check_general_aspects.py
Thm 1: Lemma 6.3 (type count)|check_types.txt|check_types.py
Thm 1: §6 (numerical check)|general_pulse_ricci.txt|general_pulse.py
Thm 1: §7.5, (7.14), (7.16)|check_expansion.txt|check_expansion.py
Thm 1: Lemma 7.1, §7.5 (numerical check)|cone_SAdS.txt|cone_SAdS.py
Thm 1: end-to-end test, M=0 (numerical)|ring_pulse_M0.txt|ring_pulse.py 0 0 0.25 4e-8 1e-8
Thm 1: end-to-end test, M=0.05 (numerical)|ring_pulse_M005.txt|ring_pulse.py 0.05 0.5 0.12 0.75 1e-8 2.5e-9
Thm 1: end-to-end test, M=1 (numerical)|ring_pulse_M1.txt|ring_pulse.py 1 2 0.045 0.7 4e-11 1e-11
Thm 1: Lemma 7.1, §§6.2, 6.5 (30 digits)|check_cone_highprec.txt|check_cone_highprec.py 1 2 0.7
Thm 4: Lemma 9.1|check_gluing_lambda.txt|check_gluing_lambda.py
Thm 4: case (ii), §9|check_static_tube.txt|check_static_tube.py
Thm 4: Lemma 9.2|check_collar.txt|check_collar.py
Thm 5: B.1|check_stability_structure.txt|check_stability_structure.py
Thm 5: Lemmas B.1, B.2, B.4|check_static_gauge.txt|check_static_gauge.py
Thm 5: Lemma B.3|check_boundary_weights.txt|check_boundary_weights.py
Thm 5: Lemmas C.2, C.3, (C.1)|check_order_three.txt|check_order_three.py
Thm 5: Lemmas C.2, C.3 (second code)|indep_order_three.txt|indep_order_three.py
Thm 6|check_critical_norm.txt|check_critical_norm.py
Thm 6: (1.6)|check_growth_exponent.txt|check_growth_exponent.py
Thm 6: §10.5, remark (iii)|check_past_horizon.txt|check_past_horizon.py
Thm 6 (b)|check_later_slices.txt|check_later_slices.py'
echo "== jobs (status, seconds, claim, command)"
n=0; bad=0; t0=$(date +%s)
while IFS='|' read -r claim out cmd; do
  n=$((n+1)); s=$(date +%s.%N)
  (cd code && python3 $cmd > "../out/$out" 2>&1); st=$?
  e=$(date +%s.%N); dt=$(python3 -c "print('%7.1f' % ($e - $s))")
  if [ "$st" -eq 0 ] && ! grep -q FAIL "out/$out"; then r=ok; else r=FAIL; bad=$((bad+1)); fi
  printf '%-5s %s s  %s  |  %s\n' "$r" "$dt" "$claim" "$cmd"
done <<< "$JOBS"
echo "$((n-bad)) of $n jobs passed, $(( $(date +%s) - t0 )) s"
echo
echo "== comparison with the run's stored outputs (run times masked; informational)"
python3 compare.py out expected
echo
echo "== outputs"
while IFS='|' read -r claim out cmd; do echo; echo "---- out/$out   ($cmd)"; cat "out/$out"; done <<< "$JOBS"
echo
if [ "$bad" -eq 0 ]; then echo "ALL $n JOBS PASSED"; else echo "$bad OF $n JOBS FAILED"; exit 1; fi
