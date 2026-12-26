#!/usr/bin/env bash
# Entry point of the Python checks of proof.md (PC-46).
#
#   bash verify/run.sh            (from the package root; its output is ../check_output.txt)
#
# Runs, one after the other, and prints the full output of:
#   - the run's programs behind the theorem (verify/solution/, copied unchanged from the run);
#   - the re-checks written by the separate review agent (verify/review/, copied unchanged from the review);
# and then verify/check.py, which tests the printed values against the numbers stated in proof.md and exits 1 if
# any test fails. The exit code of this script is that of check.py.
#
# Environment: PYTHON (default python3), OUT (default verify/out). Needs Python 3.12 with verify/requirements.txt
# (numpy, scipy, sympy, mpmath, python-flint). The programs import sibling modules from their own directory, so do
# not run them with python -I or -P. Runtime: about 2 minutes on one core (reduce_hartle.py about 40 s).
# Two programs of the review (hartle_numeric.py, crosscheck_layered.py) trigger a RuntimeWarning inside scipy's
# automatic first-step estimate (scipy/integrate/_ivp/common.py, "invalid value encountered in scalar divide"). It
# does not affect the results, and its text would print the local installation path, so PYTHONWARNINGS below
# silences this one warning of that one scipy module. Nothing else is filtered.
#
# The Lean file verify/lean/HartleQuadrupole.lean is built separately, in the task's Lean environment:
#   bash verify/lean/build.sh     (output: ../check_output_lean.txt)
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac   # the programs run in subdirectories
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"
OUT="$(cd "$OUT" && pwd)"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0
export PYTHONWARNINGS=ignore::RuntimeWarning:scipy.integrate._ivp.common

# name | directory | program and arguments        (the run's programs first, then the review's)
JOBS="rigid|solution|check_rigid.py
kerr_gauge|solution|check_kerr_gauge.py
ricci2|solution|check_ricci2.py
uniform_gap|solution|check_uniform_gap.py
pressure_gap|solution|check_pressure_gap.py
review_derive|review|derive_hartle.py $OUT/eq.pkl
review_reduce|review|reduce_hartle.py $OUT/eq.pkl $OUT/l2.pkl
review_compare25|review|compare25.py $OUT/l2.pkl $OUT/sys2.pkl
review_sources|review|check_sources.py
review_riccati_buchdahl|review|check_riccati_buchdahl.py
review_lhat_endpoints|review|check_lhat_endpoints.py
review_barrier|review|check_barrier.py
review_cert_flint|review|cert_flint.py
review_hartle_numeric|review|hartle_numeric.py
review_crosscheck_layered|review|crosscheck_layered.py"

T0=$(date +%s)
echo "PC-46 verification: $("$PY" -c 'import sys, platform; print("Python", sys.version.split()[0], platform.machine())')"
"$PY" - <<'EOF'
import importlib
for m in ("numpy", "scipy", "sympy", "mpmath", "flint"):
    try:
        print(f"  {m} {importlib.import_module(m).__version__}")
    except Exception as e:
        print(f"  {m} missing ({e})")
EOF
echo
while IFS='|' read -r name dir cmd; do
  t=$(date +%s)
  ( cd "$HERE/$dir" && "$PY" -B $cmd ) > "$OUT/$name.txt" 2>&1
  echo $? > "$OUT/$name.exit"
  echo "=== $name: python -B $dir/${cmd%% *}   (exit $(cat "$OUT/$name.exit"), $(( $(date +%s) - t )) s)"
  cat "$OUT/$name.txt"
  echo
done <<< "$JOBS"
echo "all programs finished after $(( $(date +%s) - T0 )) s"
echo
"$PY" "$HERE/check.py" "$OUT"
