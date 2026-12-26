#!/usr/bin/env bash
# Entry point of the verification of proof.md (PC-3932).
#
#   bash verify/run.sh
#
# Runs, one after the other:
#   - the run's eight check programs on the critical path of Theorems G and B (verify/solution/, copied unchanged
#     from the run, with their three helper modules check_numeric.py, check_axis_weyl.py, check_static_curvature.py);
#   - the two independent checks of the deep review (verify/review/, written by a separate review agent).
# Every output is printed. Then the expected results are tested: every program must exit 0, each run program must
# print its expected number of "PASS" lines (each PASS line follows symbolic or high-precision assertions inside the
# program), and the review checks must print the exact residuals stated in proof.md, Part I, §I.6.
# The script exits 1 if any test fails, and prints "ALL 10 PROGRAMS AND ALL TESTS PASSED" otherwise.
#
# Environment: PYTHON (default python3), OUT (default verify/out). Needs Python 3.12 with verify/requirements.txt.
# Programs run with python -B -W error (warnings are errors), as in the run and in its replay.
# The run's programs import their sibling modules, so do not run them with python -I or -P.
# Runtime: a few minutes on one core (see the timings printed below).
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac  # the programs run in subdirectories
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1

# name | directory | program | expected number of PASS lines (run programs)   (order follows proof.md, Part I, §I.2)
JOBS="meridional_axis|solution|check_meridional_axis.py|3
horizon|solution|check_horizon.py|3
axis_criterion|solution|check_axis_criterion.py|5
static_ads|solution|check_static_ads.py|7
transverse_discriminant|solution|check_transverse_discriminant.py|2
rotating_kernel|solution|check_rotating_kernel.py|4
ads_fredholm|solution|check_ads_fredholm.py|4
perturbative_rigidity|solution|check_perturbative_rigidity.py|4
review_f4_moments|review|f4_moments_check.py|0
review_teukolsky_sds|review|teuk_sds_lean.py|0"

T0=$(date +%s)
echo "PC-3932 verification: $("$PY" -c 'import sys,platform; print("Python", sys.version.split()[0], platform.machine())')"
"$PY" - <<'EOF'
import importlib
for m in ("numpy", "scipy", "sympy", "mpmath"):
    try:
        print(f"  {m} {importlib.import_module(m).__version__}")
    except Exception as e:
        print(f"  {m} missing ({e})")
EOF
echo
while IFS='|' read -r name dir prog npass; do
  t=$(date +%s)
  ( cd "$HERE/$dir" && "$PY" -B -W error "$prog" ) > "$OUT/$name.txt" 2>&1
  echo $? > "$OUT/$name.exit"
  echo "=== $name: python -B -W error $dir/$prog   (exit $(cat "$OUT/$name.exit"), $(( $(date +%s)-t )) s)"
  cat "$OUT/$name.txt"
  echo
done <<< "$JOBS"
echo "all programs finished after $(( $(date +%s)-T0 )) s"
echo

fail=0; ntest=0
ok()  { ntest=$((ntest+1)); echo "ok   $*"; }
bad() { ntest=$((ntest+1)); fail=$((fail+1)); echo "FAIL $*"; }
echo "=== tests"
while IFS='|' read -r name dir prog npass; do
  [ "$(cat "$OUT/$name.exit")" = 0 ] && ok "$name exit status 0" || bad "$name exit status $(cat "$OUT/$name.exit")"
  if [ "$dir" = solution ]; then
    n=$(grep -c '^PASS ' "$OUT/$name.txt")
    [ "$n" = "$npass" ] && ok "$name printed $n PASS lines" || bad "$name printed $n PASS lines, expected $npass"
  fi
done <<< "$JOBS"
expect() {   # expect NAME LINE: the output of NAME contains exactly this line
  if grep -qxF -- "$2" "$OUT/$1.txt"; then ok "$1: $2"; else bad "$1: missing line: $2"; fi
}
expect review_f4_moments "F4 identity residual (with pi = alpha+betabar): 0"
expect review_f4_moments "null rotation invariance: 0"
expect review_f4_moments "mbar mbar Hess C - X C''/2 = 0"
expect review_f4_moments "m0 - 2k/(1-q^2)^2 = 0"
expect review_f4_moments "m1 + 2kq/(1-q^2)^2 = 0"
expect review_f4_moments "Jacobian + 4k/(1-q^2)^4 = 0"
expect review_teukolsky_sds "background Einstein residual zero: True"
expect review_teukolsky_sds "background Riemann psi4: 0"
expect review_teukolsky_sds "U (on-shell psi4 = Riemann part) = 3*r*(H0(r) + H2(r))*(2*M + lam*r**3 - r)*sin(theta)**2/16"
expect review_teukolsky_sds "trace-free angular combination: 3*(H0(r) - H2(r))*sin(theta)**2/2"
expect review_teukolsky_sds "eq_rr reduced (should be 0 or a constraint): 0"
expect review_teukolsky_sds "Teukolsky residual with sign +1 of 6 lam r^2 term: 0"
expect review_teukolsky_sds "Teukolsky residual with sign -1 of 6 lam r^2 term: -9*lam*r**3*(2*M + lam*r**3 - r)*H0(r)*sin(theta)**2/2"
echo
echo "total runtime $(( $(date +%s)-T0 )) s"
if [ "$fail" = 0 ]; then
  echo "ALL 10 PROGRAMS AND ALL $ntest TESTS PASSED"
  exit 0
fi
echo "$fail OF $ntest TESTS FAILED"
exit 1
