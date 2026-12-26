#!/bin/bash
# Entry point: runs every check behind the claimed results of proof.md (Part I), then check_results.py, which tests the numbers.
#   usage: bash verify/run.sh [-j N]      N jobs at a time (default 4). 127 jobs, about 1900 CPU seconds:
#                                         about 8 min with -j 4, 2-4 min with -j 16 (depends on the load).
#   PYTHON  interpreter (default python3), with the packages of requirements.txt.
#   Results: verify/results/<job>.txt (the directory is emptied first). Exit status 0 if every job and every test passed.
# The scripts import their sibling modules (lapse.py, pl.py, saddle_tools.py): do not run them with python -I or -P.
# For a first look: python3 verify/quick_check.py 4 5   (about 10 s; the main identity and the coefficient table at one point).
set -u
cd "$(dirname "$0")" || exit 1
NJ=4; [ "${1:-}" = "-j" ] && NJ=${2:-4}
PY=${PYTHON:-python3}; R=results
rm -rf "$R"; mkdir -p "$R/.status"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PY R

J=()
add() { J+=("$1|$2"); }
i=0; for p in "4 5" "2 3.7" "3 8" "20 4.5" "100 6"; do i=$((i+1)); add quick_$i "quick_check.py $p"; done
add quick_6428 "quick_check.py 100 5"; add compare_6428 "compare_6428.py"          # added while preparing the package
add algebra "check_algebra.py"; add proof_steps "check_proof_steps.py"; add asymptotic "check_asymptotic.py"; add measure "check_measure.py"
add combination "check_combination.py"; add finite_boundary "check_finite_boundary.py"
for m in exact flow thimble; do add small_saddles_$m "check_small_saddles.py $m"; done
for m in exact bounds flow short finite onepath smallpath; do add all_sizes_$m "check_all_sizes.py $m"; done
add canfin_exact "check_canonical_finite.py exact"; for i in 0 1 2 3 4; do add canfin_flow_$i "check_canonical_finite.py flow $i 5"; done
i=0; for p in "3 6 4" "1.4 3.65 6" "10 5 1" "2 4 5"; do i=$((i+1)); add canfin_class_$i "check_canonical_finite.py class $p"; done
i=0; for p in "10 5 30" "3 6 25" "30 4.5 40" "100 8 25" "1.4 3.65 25" "2 3.7 40"; do i=$((i+1)); add canfin_fit_$i "check_canonical_finite.py fit $p"; done
add nobd_exact "check_no_boundary.py exact"; for i in 0 1 2 3; do add nobd_flow_$i "check_no_boundary.py flow $i 4"; done
i=0; for p in "10 5 30" "3 6 25" "30 4.5 40" "100 8 25" "1.4 3.65 25" "2 3.7 40"; do i=$((i+1)); add nobd_fit_$i "check_no_boundary.py fit $p"; done
i=0; for p in "0.6 5" "1.0 8" "1.3 3.7"; do i=$((i+1)); add nobd_small_$i "check_no_boundary.py small $p"; done
for L in 3 6 12; do add s3_$L "check_s3.py $L"; done
i=0; for p in "0.3333333333333333 5 3" "0.6 6 1" "1 4 2" "1.2 3 2" "2 3 2"; do i=$((i+1)); add small_spheres_$i "check_small_spheres.py $p"; done; add half_loop "check_half_loop.py"
i=0; for p in "10 2 0.4" "10 5 0.04" "3 9 0.13" "3 4.5 0.4" "3 2 0.5"; do i=$((i+1)); for m in 0 1; do add ode_${i}_$m "referee_ode.py $p 360 80 $m"; done; done
i=0; for p in "10 2 0.4" "3 4.5 0.4" "3 9 0.13" "1 5 0.4" "0.5 3 1" "1.2 9 0.2"; do i=$((i+1)); add ode_turn_$i "referee_ode.py $p 360 80 0 turn"; done
i=0; for p in "1 5 0.4" "0.8 4 0.6"; do i=$((i+1)); add ode_loop_$i "referee_ode.py $p 360 80 0 loop"; done
i=0; for p in "1 5 0.4" "0.5 3 1" "0.3333333333333333 5 3" "1.2 9 0.2"; do i=$((i+1)); add ode_real_half_$i "referee_ode.py $p 360 80 1 half"; done
i=0; for p in "0.5 3 1" "3 4.5 0.4" "1.2 9 0.2"; do i=$((i+1)); add ode_real_turn_$i "referee_ode.py $p 360 80 1 turn"; done
i=0; for p in "1 5 0.4" "0.8 4 0.6"; do i=$((i+1)); add ode_real_loop_$i "referee_ode.py $p 360 80 1 loop"; done
i=0; for p in "3 4.5 0.4" "3 9 0.13" "10 5 0.04" "10 2 0.4"; do i=$((i+1)); add continuation_$i "verify_continuation.py $p 8 400"; add continuation_minus_$i "verify_continuation.py $p 8 400 minus"; done
i=0; for p in "3 4.5 0.4" "3 9 0.13" "10 5 0.3" "10 2 0.4" "30 4.5 0.2" "30 9 0.2" "100 5 0.5"; do i=$((i+1)); add decomposition_$i "verify_decomposition.py $p"; done
for i in 0 1 2 3 4; do add scan_$i "scan_ds.py $i 5"; add scan_edge_$i "scan_ds.py $i 5 edge"; done
i=0; for p in "10 5 30" "3 6 25" "30 4.5 40" "100 8 25"; do i=$((i+1)); add fit_$i "referee_fit.py $p"; done
add ads_side "check_ads_side.py"; add wall_1 "chamber_wall.py 3 5 10 30"; add wall_2 "chamber_wall.py 100 1000 10000"
for b in 1.5 3.0 3.6276 4.0 6.0 10.0; do add limit_b$b "verify_limit.py $b 2 2 3 4 5 6 8"; done

echo "PC-13704 checks: ${#J[@]} jobs, $NJ at a time, $($PY -c 'import sys; print(sys.version.split()[0])')"
$PY -c 'import numpy, scipy, sympy, mpmath, flint; print("numpy", numpy.__version__, "scipy", scipy.__version__, "sympy", sympy.__version__, "mpmath", mpmath.__version__, "python-flint", flint.__version__)' || exit 1
T0=$(date +%s)
printf '%s\n' "${J[@]}" | xargs -P "$NJ" -d '\n' -I{} bash -c 'IFS="|" read -r n c <<< "{}"; s=$(date +%s); if timeout 900 $PY -W ignore -u $c > $R/$n.txt 2>&1; then r=ok; else r=FAIL; fi; echo "$r $(( $(date +%s)-s ))" > $R/.status/$n'
bad=0
for j in "${J[@]}"; do n=${j%%|*}; read -r r t < "$R/.status/$n"; [ "$r" = ok ] || bad=$((bad+1)); printf '%-4s %-22s %4s s   %s\n' "$r" "$n" "$t" "${j#*|}"; done
echo "jobs: $((${#J[@]}-bad)) of ${#J[@]} exited 0; wall clock $(( $(date +%s)-T0 )) s"
echo; echo "=== check_results.py: tests of the numbers in the result files"
$PY -W ignore check_results.py "$R"; rc=$?
for n in quick_1 quick_6428 compare_6428 finite_boundary s3_6; do echo; echo "=== results/$n.txt"; cat "$R/$n.txt"; done
echo; if [ $bad -eq 0 ] && [ $rc -eq 0 ]; then echo "RUN.SH: ALL PASS"; exit 0; else echo "RUN.SH: $bad job(s) failed, check_results.py exit $rc"; exit 1; fi
