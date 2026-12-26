#!/usr/bin/env bash
# Entry point of the verification of proof.md (PC-4671).
#
#   bash verify/run.sh
#
# It runs, one after the other:
#   1. the run's own programs behind the claimed theorem (verify/solution/, copied unchanged from the run), and two
#      thin wrappers written for this submission that call only the needed functions of two of them;
#   2. the independent re-checks written by the deep review (verify/review/, copied unchanged from the review);
# prints every output, and then runs verify/check.py, which tests the printed values and lists every number that
# README.md, the issue and proof.md Part I quote. check.py exits 1 if any test fails.
#
# Environment: PYTHON (default python3), OUT (default verify/out). Needs Python 3.12 with verify/requirements.txt.
# The run's programs import their sibling modules, so they are run with python -B from their own directory. The
# review's scripts are run with python -B -s (no user site-packages) from verify/review/; they add '.' to sys.path
# themselves. The review ran them with -I, which ignores PYTHONHASHSEED; -B -s keeps the hash seed fixed, so that the
# printed order of sets is the same in every run.
# Runtime: about 2 to 3 minutes on one core.
set -u
unset PYTHONPATH
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONHASHSEED=0

# name | directory | flags | program and arguments      (order follows the status table of proof.md, Part I)
JOBS="indicial|solution|-B|indicial.py
resonance|solution|-B|resonance.py
global_charges|solution|-B|global_charges.py
energy_check|solution|-B|energy_check.py
lens_horizon_flux|solution|-B|lens_horizon_flux.py
mixed_energy_core|.|-B|mixed_energy_core.py
charged_bound_core|.|-B|charged_bound_core.py
corner_check|solution|-B|corner_check.py
characteristic_jet|solution|-B|characteristic_jet.py
review_s1|review|-B -s|s1_master_eq_vs_geometry.py
review_s2a|review|-B -s|s2_corner_operator.py a
review_s2b|review|-B -s|s2_corner_operator.py b 10
review_s2c|review|-B -s|s2_corner_operator.py c
review_s3|review|-B -s|s3_degree_certificate.py
review_s3b|review|-B -s|s3b_resultant.py
review_s4|review|-B -s|s4_charges_energy.py
review_s5|review|-B -s|s5_cone_units.py
review_s6|review|-B -s|s6_equal_cone_limit.py"

T0=$(date +%s)
echo "PC-4671 verification: $("$PY" -c 'import sys,platform; print("Python", sys.version.split()[0], platform.machine())')"
"$PY" - <<'EOF'
import importlib
for m in ("numpy", "scipy", "sympy", "mpmath", "flint"):
    try:
        print(f"  {m} {importlib.import_module(m).__version__}")
    except Exception as e:
        print(f"  {m} missing ({e})")
EOF
echo
while IFS='|' read -r name dir flags cmd; do
  t=$(date +%s)
  ( cd "$HERE/$dir" && "$PY" $flags $cmd ) > "$OUT/$name.txt" 2>&1
  echo $? > "$OUT/$name.exit"
  echo "=== $name: python $flags $dir/$cmd   (exit $(cat "$OUT/$name.exit"), $(( $(date +%s)-t )) s)"
  cat "$OUT/$name.txt"
  echo
done <<< "$JOBS"
echo "all programs finished after $(( $(date +%s)-T0 )) s"
echo
"$PY" -B "$HERE/check.py" "$OUT"
