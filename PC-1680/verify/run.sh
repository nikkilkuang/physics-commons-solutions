#!/usr/bin/env bash
# Entry point of the verification of proof.md (PC-1680).
#
#   bash verify/run.sh
#
# Runs, one after the other, the run's programs behind Results A and B of proof.md (in verify/solution/, copied
# unchanged from the run) and the review's re-checks (in verify/review/), prints every output, and then runs
# verify/check.py, which tests the stated numbers and exits 1 if any test fails.
#
# Environment: PYTHON (default python3), OUT (default verify/out). Needs Python 3.12 with verify/requirements.txt,
# on x86-64 (the interval code in verify/solution/validated/ asserts a long double with at least 64 significand
# bits, which x86-64 Linux provides; it stops with an AssertionError elsewhere).
# The programs import their sibling modules, so do not run them with python -I or -P.
# Runtime: about 3 min on one core (check_ring_4096.py takes about 70 s, enclose_ring_4096.py about 20 s).
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac  # the programs run in subdirectories
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1

# name | directory | program and arguments   (order follows proof.md, Part I)
JOBS="sign_witnesses|solution|verify_ring_sign_witnesses.py
sign_witnesses_cross|solution|verify_ring_sign_witnesses.py --cross-check
separated_potential|solution|verify_ring_scalar.py
frame|solution|verify_ring_frame.py
level_polynomials|solution|verify_ring_contact.py
timelike_region|solution|enclose_ring_charges.py
all_ratios|solution|enclose_ring_all_ratios.py
contact_polynomial|solution|verify_ring_contact_curve.py
contact_60_digits|solution|enclose_ring_contact_graph.py
contact_ratio_two|solution|enclose_ring_12.py
contact_full_metric|solution|check_ring_contact_curve.py
harmonics_4096|solution|enclose_ring_4096.py
harmonics_4096_second|solution|check_ring_4096.py
review_metric|review|ps_indep.py
review_witness|review|witness.py
review_witness2|review|witness2.py
review_separation|review|separation.py
review_contact|review|contact.py
review_oscillator|review|oscillator.py
review_iv_upper|review|iv_upper.py
review_joining|review|joining_check.py"

T0=$(date +%s)
echo "PC-1680 verification: $("$PY" -c 'import sys,platform; print("Python", sys.version.split()[0], platform.machine())')"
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
  echo "=== $name: python -B $dir/$cmd   (exit $(cat "$OUT/$name.exit"), $(( $(date +%s)-t )) s)"
  cat "$OUT/$name.txt"
  echo
done <<< "$JOBS"
echo "all programs finished after $(( $(date +%s)-T0 )) s"
echo
"$PY" "$HERE/check.py" "$OUT"
