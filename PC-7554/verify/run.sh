#!/usr/bin/env bash
# Entry point of the verification of proof.md (PC-7554).
#
#   bash verify/run.sh
#
# Runs, one after the other, the run's programs behind the claimed results (in verify/, copied unchanged from the
# run) and the review's independent re-checks (in verify/review/), and prints every output. The run's programs write
# their certificate tables (CSV) next to themselves, in verify/. This script deletes those tables first, lets the
# programs regenerate them, prints the small ones, and compares all 14 with the sha256 checksums of the run's
# released tables (verify/csv.sha256). Then verify/check.py tests the printed values against those stated in
# proof.md and exits 1 if any test fails.
#
# Environment: PYTHON (default python3), OUT (default verify/out). Needs Python 3.12 with verify/requirements.txt.
# The programs import their sibling modules, so do not run them with python -I or -P.
# The interval programs use up to 4 worker processes (multiprocessing). Runtime: about 6 minutes
# (verify_diring_index_phase.py about 2.5 min, verify_diring_asymmetric.py about 1.5 min,
# verify_diring_three_directions.py about 1 min).
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac  # the programs run in subdirectories
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"
rm -f "$OUT"/*.txt "$OUT"/*.exit
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1

# name | directory | program   (order follows proof.md, Part I, §I.3)
JOBS="first_law_symbolic|.|verify_thermal_diring_algebra.py
pole_chart_and_faces|.|verify_diring_symmetric_charges.py
three_directions|.|verify_diring_three_directions.py
four_directions|.|verify_diring_inertia.py
sharp_threshold|.|verify_diring_sharp_index.py
index_phase|.|verify_diring_index_phase.py
index_minimum|.|verify_diring_index_minimum.py
direct_extreme_fractions|.|verify_diring_asymmetric.py
causality|.|verify_diring_causality.py
same_agent_original_spacings|.|check_diring_shape_theorem.py
same_agent_crossings|.|check_diring_sharp_index.py
same_agent_phase|.|check_diring_index_phase.py
review_first_law_and_komar_sign|review|firstlaw2.py
review_chart_minors|review|cross_agent.py
review_thin_chart_minors|review|cross_thin.py"

T0=$(date +%s)
echo "PC-7554 verification: $("$PY" -c 'import sys,platform; print("Python", sys.version.split()[0], platform.machine())')"
"$PY" - <<'EOF'
import importlib
for m in ("numpy", "scipy", "sympy", "mpmath", "flint"):
    try:
        print(f"  {m} {importlib.import_module(m).__version__}")
    except Exception as e:
        print(f"  {m} missing ({e})")
EOF
echo
( cd "$HERE" && cut -d' ' -f3 csv.sha256 | xargs rm -f )   # the tables are regenerated below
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
for f in isorotating_diring_index_corners.csv isorotating_diring_least_index.csv isorotating_diring_least_index_original.csv \
         isorotating_diring_index_crossings.csv isorotating_diring_thin_complement.csv; do
  echo "=== regenerated table $f"
  cat "$HERE/$f"
  echo
done
echo "=== sha256 of the 14 regenerated tables against the run's released tables (verify/csv.sha256)"
( cd "$HERE" && sha256sum -c csv.sha256 ) > "$OUT/csv_sha256.txt" 2>&1
echo $? > "$OUT/csv_sha256.exit"
cat "$OUT/csv_sha256.txt"
echo
"$PY" "$HERE/check.py" "$OUT"
