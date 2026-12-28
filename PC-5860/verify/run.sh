#!/bin/bash
# Entry point of the verification of proof.md (PC-5860):   bash verify/run.sh [OUTDIR] [JOBS]
#
# Runs the 67 jobs below, which are the lines of the run's code/run_all.sh behind the claims of proof.md, with the
# same arguments (run_all.sh has 144 jobs; the others belong to results that are not part of this submission).
# The 37 programs in code/ are copied unchanged from the run; kds.py and curvature_jets.py are modules only.
# Then the run's code/compare_outputs.py compares every new output with the run's stored output in data/
# (same text up to run times; or "rounding": all numbers agree to a relative 1e-3, or both are below 1e-9), and lists
# every line with "False" that is not a negative control. Most programs print True/False and exit 0 either way, so
# this comparison is the test. Finally every output is printed.
# Exit status 0 only if every job exits 0 and compare_outputs.py reports nothing different, nothing missing and no
# unexpected False.
#
# Environment: PYTHON (default python3). Needs Python 3.12 with requirements.txt. The programs import their sibling
# modules, so do not run them with python -I or -P. OUTDIR defaults to verify/out, JOBS (parallel jobs) to 6.
# Runtime: about 5 minutes with 6 parallel jobs (series_z32 alone takes about 4.5 minutes); about 16 minutes on one core.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac
OUT="$(realpath -m "${1:-$HERE/out}")"; J="${2:-6}"
mkdir -p "$OUT" "$OUT/_status"
cd "$HERE/code" || exit 2
unset PYTHONPATH
export OUT PY OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
one(){ local t0=$SECONDS n=$1; shift; timeout 1200 "$PY" "$@" > "$OUT/$n.txt" 2>&1; local rc=$?
       printf '%-26s exit=%d %ds\n' "$n" "$rc" "$((SECONDS-t0))" > "$OUT/_status/$n"; }
export -f one
echo "== environment"
"$PY" -c "import platform, numpy, scipy, sympy, mpmath, flint; print('Python', platform.python_version(), '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__, '| python-flint', flint.__version__)"
LIST=$(cat <<'JOBLIST'
# Theorem A, §§1-3: exact identities (rational function fields), each with an independent second check where listed
lame_exact lame_exact.py
check_lame check_lame.py
check_typeD check_typeD.py
check_kerr_form check_kerr_form.py
check_kerr_form_points check_kerr_form.py points
prove_conformal prove_conformal.py
check_conformal_system check_conformal_system.py
prove_master_i prove_master.py i
prove_master_ii prove_master.py ii
prove_master_iii prove_master.py iii
check_master check_master.py
axis_equator axis_equator.py
# Theorem A, §3.4: the constants of Lemma 3.4, Lemma 3.5 and Proposition 3.6(a), numerically (floating point, no error bounds)
sources_z23 check_sources.py 0.6968275698883117 1.5,3,6,12,24,96,384,1536 2
sources_z32 check_sources.py 1.6421035661491643 1,2,6,12,24,96,384,1152 2
sources_z05 check_sources.py 0.5 6,12,24,96,384,1536 1
sources_z29 check_sources.py 2.9 1,2,6,12,24,96,384 1
matching_z23 check_matching.py 0.6968275698883117 3 2-80 2
matching_z32 check_matching.py 1.6421035661491643 2 2-120 2
check_master_numeric check_master_numeric.py
master_bounds_z23 check_master_numeric.py 0.6968275698883117 200
master_bounds_z32 check_master_numeric.py 1.6421035661491643 120
# Theorem A, §4.3: the counting bound of Lemma 4.3 on all trees of weight <= 110, with a negative control
check_counting check_counting.py
# Theorem A at z_{2,3}, z_{3,2}: numerical illustrations (the series of §4 and the four-dimensional Ricci residual of its partial sums; not part of any proof)
series_z23 conformal_series.py 2,3 64 48 420
series_z32 conformal_series.py 3,2 80 48 420
metric_z23 check_metric.py 2,3 30 10 260
metric_z32 check_metric.py 3,2 34 10 260
horizon_z23 check_horizon.py 2,3 24 8 260
horizon_z32 check_horizon.py 3,2 28 8 260
kerr_deformation_z23 kerr_deformation.py 2,3 26 16 260 0.3
kerr_deformation_z32 kerr_deformation.py 3,2 26 16 260 0.3
nonsymmetric_z23_N nonsymmetric.py 2,3 N 48 12 240 1 0.3
nonsymmetric_z32_N nonsymmetric.py 3,2 N 64 12 280 1 0.3
nonsymmetric_z23_K nonsymmetric.py 2,3 K 48 12 240 0.4 -0.2
nonsymmetric_z32_K nonsymmetric.py 3,2 K 64 12 280 0.4 -0.2
invariants_z23_N check_invariants.py 2,3 N 36 8 180 1 0.3
invariants_z32_N check_invariants.py 3,2 N 44 8 180 1 0.3
invariants_z23_K check_invariants.py 2,3 K 48 10 240 0.4 -0.2
invariants_z32_K check_invariants.py 3,2 K 52 10 220 0.4 -0.2
# Proposition 7.3: the digits of z_{2,3}, z_{3,2}, the ball-arithmetic certificate, its negative control, and the run's second computation without error bounds
digits_z23 resonance_digits.py 2,3 2000 $OUT/z23_digits.txt
digits_z32 resonance_digits.py 3,2 2000 $OUT/z32_digits.txt
certify_z23 certify.py 2,3 ../data/z23_digits.txt 2000 980 all
certify_z32_root certify.py 3,2 ../data/z32_digits.txt 2000 980 root
certify_z32_enum certify.py 3,2 ../data/z32_digits.txt 2000 980 enum
certify_z23_gegenbauer certify.py 2,3 ../data/z23_digits.txt 120 45 galerkin 60
certify_z32_gegenbauer certify.py 3,2 ../data/z32_digits.txt 120 45 galerkin 60
certify_control certify_control.py
arithmetic_z23_step3 arithmetic.py ../data/z23_digits.txt 3 2000
arithmetic_z23_step1 arithmetic.py ../data/z23_digits.txt 3 2000 1
arithmetic_z32_step2 arithmetic.py ../data/z32_digits.txt 2 2000
arithmetic_z32_step1 arithmetic.py ../data/z32_digits.txt 2 2000 1
small_k_z23_step3 check_small_k.py 0.69682756988831176282 3 60
small_k_z23_step1 check_small_k.py 0.69682756988831176282 3 180 1
small_k_z32_step2 check_small_k.py 1.64210356614916428717 2 60
small_k_z32_step1 check_small_k.py 1.64210356614916428717 2 120 1
# §8 (Theorem B, Lemma 8.4): exact identities in Gaussian null coordinates, each with an independent second check where listed
prove_gnc_ricci prove_gnc_ricci.py
check_gnc_ricci check_gnc_ricci.py 2
prove_gnc_linear prove_gnc_linear.py
check_gnc_linear check_gnc_linear.py
prove_gnc_modes prove_gnc_modes.py
check_structure check_structure.py
difference_1 check_difference.py 1
difference_2 check_difference.py 2
difference_3 check_difference.py 3
# §11.1, §12.6 (Theorem P, Steps 1-5), Proposition 12.7: exact identities
check_trace_mode check_trace_mode.py
compact check_compact.py
prove_algspecial_closed prove_algspecial.py closed
prove_algspecial_data prove_algspecial.py data
JOBLIST
)
T0=$SECONDS
echo
echo "== running $(grep -vc '^#' <<< "$LIST") jobs, $J in parallel"
grep -v '^#' <<< "$LIST" | xargs -P "$J" -I{} bash -c 'one {}'
echo "== exit status and time of each job (in the order of the list)"
fail=0
for n in $(grep -v '^#' <<< "$LIST" | awk '{print $1}'); do
  if [ -f "$OUT/_status/$n" ]; then cat "$OUT/_status/$n"; grep -q ' exit=0 ' "$OUT/_status/$n" || fail=1
  else echo "$n: no status"; fail=1; fi
done
echo "total wall time $((SECONDS-T0))s"
echo
echo "== compare_outputs.py: new outputs against the run's stored outputs in data/"
"$PY" compare_outputs.py "$OUT" "$HERE/data"; cmp=$?
echo
echo "== outputs"
for f in "$OUT"/*.txt; do echo; echo "---- $(basename "$f")"; cat "$f"; done
echo
echo "== result: jobs $([ $fail -eq 0 ] && echo 'all exit 0' || echo 'SOME FAILED'), compare_outputs.py exit status $cmp"
if [ $fail -eq 0 ] && [ $cmp -eq 0 ]; then echo "ALL CHECKS ENDED AS EXPECTED"; else echo "SOME CHECKS FAILED"; exit 1; fi
