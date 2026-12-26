#!/usr/bin/env bash
# Entry point of the verification of proof.md (PC-12668).
#
#   bash verify/run.sh
#
# Runs, one after the other:
#   - the run's programs behind Theorems A and B (verify/solution/: 37 files copied unchanged from the run; 24 of them
#     are run below, the other 13 are modules that they import);
#   - the review's re-checks (verify/review/, 3 files copied unchanged from the deep review's scratch directory);
#   - one check of the algebra stated in Part I, added during preparation (verify/prep/part1_checks.py);
# prints every output, and then runs verify/check.py, which tests the stated numbers and exits 1 if any test fails.
#
# Notes on two outputs:
#   - review/check_KL3.py prints three numbers after "Maxwell residual": the T and rho derivatives of sqrt(-g) F^{T rho}
#     (both 0; these are Maxwell's equations for F = E dT^drho) and its x derivative, which is nonzero and does not
#     enter Maxwell's equations, because F has no x component. The words in parentheses in that printed label do not
#     describe the third number.
#   - The last lines of solution/warped_bf_spectrum.py (limiting coefficient, Dirichlet counts; §222) and of
#     solution/instability_index.py (the c bounds; (46)) belong to text that is not claimed or not included.
#
# Environment: PYTHON (default python3), OUT (default verify/out). Needs Python 3.12 with verify/requirements.txt.
# The programs import their sibling modules, so do not run them with python -I or -P.
# Runtime: about 2 minutes on one core.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac  # the programs run in subdirectories
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1

# name | directory | program and arguments | what it backs (proof.md)      (order follows proof.md, Part I)
JOBS="pencil_algebra|solution|scalar_test.py|der. §7: the rotation-independent constrained scalar test (angular Hessian, warp condition, flux identity)
pencil_5d_components|solution|coordinate_mode.py|der. §§6-7: pointwise 5D linearization of the original electric equations on off-shell trials
pencil_axial_physical|solution|axial_physical_mass.py|§110: physical mass pencil on axial throats (Schur complements)
pencil_axial_unreduced|solution|axial_mass_equations.py|§110: unreduced five-dimensional rows (cross-check of the pencil)
static_electric|solution|magnetic_inheritance.py|§145: aligned near-horizon and static electric-level equations
cotton|solution|cotton_horizon.py|der. §58 and §110: Cotton condition and constant-curvature leaves
axial_rigidity|solution|axial_rigidity.py|der. §57: polynomial evolution (169), weighted identity, pole barrier, bound 73/39; pole shootings
axial_lift|solution|axial_jacobi_index.py|§110: exact ADM Hessian, warp cross row, Jacobi identities; the three scalar quotients
axial_dipole|solution|axial_dipole_trial.py|§110: dipole trial with the physical lift
axial_turns|solution|axial_ads_turns.py|§150: exact axial dynamics, current, pole barrier, integrand sign; six cap integrations
axial_minimum|solution|axial_hessian_test.py|§153: identity (555), signed-source margin, unequal-pole checks
review_555|review|check555.py|review: identity (555) for arbitrary U, bounds (556), error bound at e = 10^-4
toric_profile|solution|toric_charge_profile.py|§147: integrals 17/6, 411/5, slope 75/76, exact reductions, round value 8pd/3, six numerical tests
toric_small_slope|solution|toric_slope_gap.py|§148: trial (534), certificate (535) at z = 11/18, threshold bracket
toric_large_slope|solution|toric_covering.py|§148: meridian potentials and densities exact, bounds 27/11 and 4/3 at m = 2/9; cap tests
toric_quartic|solution|toric_quartic_covering.py|§149: margins at max |alpha| f^2 <= 10^-4
review_toric|review|check_toric.py|review: M(11/18), p*, large-slope arithmetic, (544)-(545), barrier, §150 polynomials
lifting|solution|lifting.py|der. (1) and §2: averages of the eight invariants on (4), coefficients of W(X)-W(0)
review_kl_k2|review|check_KL3.py 2|review: metric (4) at k = 2 solves Einstein-Maxwell; the six rows of the der. §2 table
selection_shooting|solution|torus.py|der. §3: (S,A) = (1,-10/171), t* = log 2, the table of e^t (also a helper of toric_quartic_covering)
part1_algebra|prep|part1_checks.py|Part I: sign identity, ray (487), X* = 9/8, k = 2, ratio 16, Gauss-Bonnet variant
family_certificate|solution|family_instability.py|der. §6: rational certificate for (21), every 0 < t < infinity
family_covariant|solution|conformal_check.py|der. §6: conformal trial (20) against the tensor/flux form (19) (not linked from the text)
family_tensor|solution|tensor_check.py|der. §6: independent coordinate Riemann tensor of (4) and quadrature (not linked from the text)
k2_bound|solution|finite_bound.py|der. §6: the exact bound (15) at k = 2
k2_galerkin|solution|spectrum_check.py|der. §6: Galerkin root -1.2973380864 at k = 2 (not linked from the text)
index|solution|instability_index.py|der. §15: round eigenvalues and the starting index (its last four lines concern (46), not included)
bf_enclosures|solution|warped_bf_spectrum.py|§214: enclosures (734) for m = 2..39 (the last lines concern §222, not claimed)"

T0=$(date +%s)
echo "PC-12668 verification: $("$PY" -c 'import sys,platform; print("Python", sys.version.split()[0], platform.machine())')"
"$PY" - <<'EOF'
import importlib
for m in ("numpy", "scipy", "sympy", "mpmath"):
    try:
        print(f"  {m} {importlib.import_module(m).__version__}")
    except Exception as e:
        print(f"  {m} missing ({e})")
EOF
echo
while IFS='|' read -r name dir cmd what; do
  t=$(date +%s)
  ( cd "$HERE/$dir" && "$PY" -B $cmd ) > "$OUT/$name.txt" 2>&1
  echo $? > "$OUT/$name.exit"
  echo "=== $name: python -B $dir/$cmd   (exit $(cat "$OUT/$name.exit"), $(( $(date +%s)-t )) s)"
  echo "    backs: $what"
  cat "$OUT/$name.txt"
  echo
done <<< "$JOBS"
echo "all programs finished after $(( $(date +%s)-T0 )) s"
echo
"$PY" "$HERE/check.py" "$OUT"
