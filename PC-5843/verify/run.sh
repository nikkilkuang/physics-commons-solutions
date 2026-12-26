#!/usr/bin/env bash
# Entry point of the verification of proof.md (PC-5843).
#
#   bash verify/run.sh
#
# Runs, one after the other:
#   - the run's programs behind Claims A and B (verify/solution/: 24 files copied unchanged from the run; all 24 are
#     run below; seven of them are also imported as modules by others);
#   - the review's exact count at e = 27 (verify/review/e27_count.py, copied unchanged from the deep review's scratch
#     directory);
# prints every output, and then runs verify/check.py, which tests the stated values and exits 1 if any test fails.
# The run's own solution/verify.py is not used: it runs every check_*.py of the run's directory, most of which are
# not part of this submission.
#
# Which outputs are illustrative: check_horizon_casimir.py and check_angular_window.py are floating-point
# illustrations of identities that the text proves symbolically, and the path and ellipticity margins printed by
# check_fixed_electric_cubic.py are sampled values, not a proof (proof.md, Part I, §I.5).
#
# Environment: PYTHON (default python3), OUT (default verify/out). Needs Python 3.12 with verify/requirements.txt.
# The programs import their sibling modules, so do not run them with python -I or -P.
# Runtime: about 1 minute on one core.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac  # the programs run in subdirectories
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"
unset PYTHONPATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1

# name | directory | program | what it backs (proof.md; SD = supporting_derivations.md, SOL = solution.md)
JOBS="horizon_casimir|solution|check_horizon_casimir.py|A0, SD §82: (470)-(471) for the coupled action (exact rows; quadrature illustrative)
synchronized_jets|solution|check_synchronized_jets.py|SD §§19, 21: the fixed Gaussian-null comparison (93)-(98)
angular_window|solution|check_angular_window.py|A1, SD §22: window count (104) and Schur inverse near poles (illustrative)
mixed_resolvent|solution|check_mixed_resolvent.py|A1, SD §22: weighted second-order and transport ratios (also a module of angular_window)
torus_frequencies|solution|check_torus_frequencies.py|A, SD §44: the primitive components of k, (226)
hopf_stu|solution|check_hopf_stu.py|A, SD §66: the STU Hopf sector, (385) (also a module of four others)
charged_modes|solution|check_charged_modes.py|A, SD §66: charged cone modes (also a module of hopf_stu)
conformal_end|solution|check_conformal_end.py|A2 and B, SD §26: the conformal end of Theorem 25
null_locus|solution|check_null_locus.py|A2, SD §28: the null locus of V
null_sheet|solution|check_null_sheet.py|A2, SD §80: continuation through a null sheet
neutral_charges|solution|check_neutral_charges.py|B, SD §46: the neutral system and (245)
quadratic_exchange|solution|check_quadratic_exchange.py|B, SD §45: STU repeated charges
positive_size_roots|solution|check_positive_size_roots.py|B, SD §164: exact Sturm root distributions
fixed_moduli_strength|solution|check_fixed_moduli_strength.py|B, SD §164: size polynomials (also a module of positive_size_roots and fixed_electric_cubic)
point_horizon|solution|check_point_horizon.py|B, SD §168: one-point horizon reconstruction
measured_rotations|solution|check_measured_rotations.py|B, SD §169: measured rotations
fixed_electric_cubic|solution|check_fixed_electric_cubic.py|B, SD §170: continuation path (margins are sampled)
toric_separation|solution|check_toric_separation.py|B, SD §170: separation of the toric system, (245) (also a module of fixed_electric_cubic and one_point_laplacian)
one_point_laplacian|solution|check_one_point_laplacian.py|B, SD §171: the one-point Laplacian test
horizon_periods|solution|check_horizon_periods.py|B, SD §84: periods of the homogeneous and quotient cuts
peak_area_bound|solution|check_peak_area_bound.py|B, SOL §198: (1077)-(1082), sign certificate, R values, Sturm counts
rotation_electric_inverse|solution|check_rotation_electric_inverse.py|B, SOL §193: rotation-electric inverse (also a module of peak_area_bound)
homogeneous_sizes|solution|check_homogeneous_sizes.py|B, SOL 'Geometric input and notation': homogeneous sizes
linearized_base|solution|check_linearized_base.py|B, SOL 'Geometric input and notation': linearized base (also a module of homogeneous_sizes)
review_e27|review|e27_count.py|B, review: exact real roots of (1078) at e = 27, h = u = 3; T_h = 1/36"

T0=$(date +%s)
echo "PC-5843 verification: $("$PY" -c 'import sys,platform; print("Python", sys.version.split()[0], platform.machine())')"
"$PY" - <<'PYEOF'
import importlib
for m in ("numpy", "scipy", "sympy", "mpmath"):
    try:
        print(f"  {m} {importlib.import_module(m).__version__}")
    except Exception as e:
        print(f"  {m} missing ({e})")
PYEOF
echo
while IFS='|' read -r name dir cmd what; do
  t=$(date +%s)
  ( cd "$HERE/$dir" && "$PY" -B -u $cmd ) > "$OUT/$name.txt" 2>&1
  echo $? > "$OUT/$name.exit"
  echo "=== $name: python -B $dir/$cmd   (exit $(cat "$OUT/$name.exit"), $(( $(date +%s)-t )) s)"
  echo "    backs: $what"
  cat "$OUT/$name.txt"
  echo
done <<< "$JOBS"
echo "all programs finished after $(( $(date +%s)-T0 )) s"
echo
"$PY" "$HERE/check.py" "$OUT"
