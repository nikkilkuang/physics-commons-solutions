#!/usr/bin/env bash
# Entry point of the verification of proof.md (PC-1668), about 15 s on one core.
#
#   bash verify/run.sh
#
# Runs four programs, prints every output, then runs verify/check.py, which tests the printed values against the
# statements of proof.md and exits 1 if any test fails (so the exit status of this script is that of check.py).
#   kerr_numbers      prep/kerr_numbers.py          written for this submission: exact arithmetic for A = 72*pi/5,
#                                                    |J| = 3/5, the branch slack 12/5 and the right side 1
#   ring_certificate  solution/check_charge_cone.py  the run's program, unchanged: exact ring values and rational
#                                                    interval bounds on the three tubes (proof.md, Part II, L73-L90).
#                                                    Its output lines 5-8 (Maxwell flux form, Maxwell stress, two
#                                                    charged shells) concern the run's charged extension, which is
#                                                    NOT part of the claim; they are printed but not tested.
#   review_rings      review/q2_rings.py            the review's re-check, unchanged: exact ring values and an
#                                                    outward-rounded mpmath.iv enclosure on the three tubes. Its
#                                                    last line (light-surface radius) concerns solution.md L94,
#                                                    which is not included.
#   review_formula1   review/q1_symbolic.py         the review's general symbolic check of steps R1-R2 of formula (1)
#
# Environment: PYTHON (default python3), OUT (default verify/out). Needs Python 3.10+ with verify/requirements.txt.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac   # the programs run in subdirectories
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1

JOBS="kerr_numbers|prep|kerr_numbers.py
ring_certificate|solution|check_charge_cone.py
review_rings|review|q2_rings.py
review_formula1|review|q1_symbolic.py"

T0=$(date +%s)
echo "PC-1668 verification: $("$PY" -c 'import sys,platform; print("Python", sys.version.split()[0], platform.machine())')"
"$PY" - <<'EOF'
import importlib
for m in ("numpy", "scipy", "sympy", "mpmath"):
    try:
        print(f"  {m} {importlib.import_module(m).__version__}")
    except Exception as e:
        print(f"  {m} missing ({e})")
EOF
echo
while IFS='|' read -r name dir prog; do
  t=$(date +%s)
  ( cd "$HERE/$dir" && "$PY" -B "$prog" ) > "$OUT/$name.txt" 2>&1
  echo $? > "$OUT/$name.exit"
  echo "=== $name: python -B $dir/$prog   (exit $(cat "$OUT/$name.exit"), $(( $(date +%s)-t )) s)"
  cat "$OUT/$name.txt"
  echo
done <<< "$JOBS"
echo "all programs finished after $(( $(date +%s)-T0 )) s"
echo
"$PY" "$HERE/check.py" "$OUT"
