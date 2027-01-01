#!/bin/bash
# Runs all numerical and computer algebra checks of the README, independent parts at the same time (one thread each).
# usage: bash code/run_all_checks.sh [OUTDIR] [JOBS]     (default: a new temporary directory, 12 jobs)
# Writes one output file per part to OUTDIR and prints a table; exit status 1 if a part fails.
cd "$(dirname "$0")/.." || exit 1
OUT=${1:-$(mktemp -d)}; JOBS=${2:-12}; mkdir -p "$OUT"
export POOL=$JOBS
export OUT OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
one() {
  local n=$1; shift; local s=$SECONDS
  timeout 600 python3 "$@" > "$OUT/$n.txt" 2>&1; local e=$?
  local f; f=$(grep -c "FAIL\|Traceback" "$OUT/$n.txt")
  printf "%-22s exit %s  PASS lines %-3s FAIL lines %-3s %s s\n" "$n" "$e" "$(grep -c PASS "$OUT/$n.txt")" "$f" "$((SECONDS-s))" > "$OUT/$n.sum"
}
export -f one
START=$SECONDS
# the axisymmetric searches for Section 4 of solution.md use their own pools of processes, so they run alone before the other parts
one t10_axisym code/check_4h_axisym.py
one t10_necks code/check_4h_necks.py
# longest parts first
xargs -P "$JOBS" -L 1 bash -c 'one "$@"' _ <<'EOF'
collar_formula_0 code/check_collar_formula.py 0
collar_formula_1 code/check_collar_formula.py 1
collar_formula_2 code/check_collar_formula.py 2
tube_pocket_1b code/tube_pocket_check.py 1b
collar_rigid_1e-2 code/collar_global_rigid_test.py 1e-2
collar_rigid_2.5e-3 code/collar_global_rigid_test.py 2.5e-3
collar_rigid_6e-4 code/collar_global_rigid_test.py 6e-4
collar_global_4e-2 code/collar_global_test.py 4e-2
collar_global_1e-2 code/collar_global_test.py 1e-2
collar_global_2.5e-3 code/collar_global_test.py 2.5e-3
collar_global_6e-4 code/collar_global_test.py 6e-4
two_ends_D code/two_ends_check.py D
curved_handle code/curved_handle_check.py
neck_C code/neck_check.py C
neck_B1 code/neck_check.py B1
neck_B2 code/neck_check.py B2
neck_B3 code/neck_check.py B3
neck_B4 code/neck_check.py B4
sealed_cavity code/sealed_cavity_example.py
handle code/handle_check.py
two_ends_B code/two_ends_check.py B
closing_curve code/closing_curve_enclosure.py
capillary code/capillary_second_variation.py
bar_pocket code/bar_pocket_check.py
negative_H code/negative_H_check.py
neck_D code/neck_check.py D
neck_D4 code/neck_check.py D4
neck_D5 code/neck_check.py D5
neck_D6 code/neck_check.py D6
neck_L code/neck_check.py L
neck_A code/neck_check.py A
tube_pocket_rest code/tube_pocket_check.py 1 23 4 5 6
small_overlap code/small_overlap_check.py
small_overlap_mu code/small_overlap_mu_check.py
two_ends_A code/two_ends_check.py A
two_ends_C code/two_ends_check.py C
two_ends_E code/two_ends_check.py E
collar_local code/collar_local_test.py
collar_rigid code/collar_rigid_test.py
collar_kappa code/collar_kappa_test.py
neck_geometry code/neck_geometry.py
neck_profile code/neck_profile.py
theorem9 code/check_theorem9.py
t10_formulas code/check_4h_formulas.py
t10_bump code/check_4h_bump.py
t10_tube code/check_4h_tube.py
references code/check_references.py solution/solution.md
references_suppl code/check_references.py solution/supplement.md
EOF
cat "$OUT"/*.sum
BAD=$(cat "$OUT"/*.sum | awk '$3!=0 || $9!=0' | wc -l); N=$(ls "$OUT"/*.sum | wc -l)
echo "$N parts, $BAD with a failure, $((SECONDS-START)) s, output in $OUT"
[ "$BAD" -eq 0 ]
