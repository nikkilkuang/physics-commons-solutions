#!/usr/bin/env bash
# PC-19 verification entry point.  From the package root:
#
#     bash verify/run.sh > check_output.txt
#
# Needs Python 3.12 with verify/requirements.txt and a C++17 compiler on PATH as c++ (or clang++); the certificate
# drivers compile their C++ sources themselves (flags -std=c++17 -O2 -ffp-contract=off -fno-fast-math).
# Optional environment: PYTHON (default python3), WORKERS (processes per certificate and parallel checks, default 8).
# Runtime: about 25 minutes with WORKERS=8 on x86-64 Linux (most of it in the 44 dimension-certificate runs and the
# four review shootings).  Exit status 0 only if every program exits 0 and verify/summary.py passes.
#
#   Part A: the run's interval certificates, unchanged, each in its default and its --refined mode:
#           matching_certificate.py (n=3), dimension_certificate.py --d 3..24 (n=4..25),
#           high_dimension_certificate.py (every n>=26, one parameter box).
#   Part B: the run's analytic-constant checks and numerical cross-checks, unchanged.
#   Part C: the separate review agent's re-checks: arb_constants.py ((H14) in Arb, (H11) polynomial bounds on a grid)
#           and indep_join.py (an independent floating-point shooting for the non-LCF horizons (J1)).
#   Part D: summary.py (added for this submission): margins of the decisive inequalities in both modes, comparison
#           with the counts stated in proof.md, and the review's shooting matches.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
W="${WORKERS:-8}"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONHASHSEED=0
OUT="$(mktemp -d)"
trap 'rm -rf "$OUT"' EXIT
cd "$HERE"

echo "PC-19 verification. $("$PY" -c 'import sys,numpy,scipy,sympy,mpmath,flint;print("Python",sys.version.split()[0],"numpy",numpy.__version__,"scipy",scipy.__version__,"sympy",sympy.__version__,"mpmath",mpmath.__version__,"python-flint",flint.__version__)')"
echo "C++ compiler: $( (command -v c++ >/dev/null && c++ --version || clang++ --version) | head -1)"
echo
echo "Files (sha256). The files in solution/ are byte-identical copies of the run's; review/ holds the review agent's."
( cd "$HERE" && sha256sum solution/* review/* run.sh summary.py requirements.txt )
echo "Lines of the interval code written by the solving agent (C++ and its Python drivers):"
( cd "$HERE/solution" && wc -l shape_flow.cpp parameter_flow.hpp high_dimension_flow.cpp \
    matching_certificate.py dimension_certificate.py high_dimension_certificate.py )
echo

# Each entry: <output name>|<command, run in verify/>
SEQ=()        # certificates: run one after another, each with W worker processes
SEQ+=("A01_matching_default|solution/matching_certificate.py --workers $W")
SEQ+=("A02_matching_refined|solution/matching_certificate.py --refined --workers $W")
for d in $(seq 3 24); do
  SEQ+=("A1$(printf %02d "$d")_dimension_d${d}_default|solution/dimension_certificate.py --d $d --workers $W")
  SEQ+=("A1$(printf %02d "$d")_dimension_d${d}_refined|solution/dimension_certificate.py --d $d --refined --workers $W")
done
SEQ+=("A90_high_dimension_default|solution/high_dimension_certificate.py --workers $W")
SEQ+=("A91_high_dimension_refined|solution/high_dimension_certificate.py --refined --workers $W")

PAR=()        # single-process checks: run W at a time
PAR+=("B01_check_dimension|solution/check_dimension.py")
PAR+=("B02_check_large_dimension|solution/check_large_dimension.py")
PAR+=("B03_check_high_dimension|solution/check_high_dimension.py")
PAR+=("B04_check_critical_distance|solution/check_critical_distance.py")
PAR+=("B05_check_spiral|solution/check_spiral.py")
PAR+=("B06_check_sphere_construction_default|solution/check_sphere_construction.py")
PAR+=("B07_check_sphere_construction_refined|solution/check_sphere_construction.py --refined")
PAR+=("B08_check_diagonal_caps|solution/check_diagonal_caps.py")
PAR+=("C01_review_arb_constants|review/arb_constants.py")
PAR+=("C02_review_indep_join_k1_d2|review/indep_join.py 1 2 4 13 64")
PAR+=("C03_review_indep_join_k5_d2|review/indep_join.py 5 2 4 13 64")
PAR+=("C04_review_indep_join_k7_d2|review/indep_join.py 7 2 4 13 64")
PAR+=("C05_review_indep_join_k6_d3|review/indep_join.py 6 3 4 13 64")

run_one() {   # name|command  ->  $OUT/name.txt, $OUT/name.rc
  local name="${1%%|*}" cmd="${1#*|}"
  set +e
  # shellcheck disable=SC2086
  "$PY" $cmd > "$OUT/$name.txt" 2>&1
  echo $? > "$OUT/$name.rc"
  set -e
}
export -f run_one
export PY OUT

for e in "${SEQ[@]}"; do run_one "$e"; done
printf '%s\n' "${PAR[@]}" | xargs -d '\n' -P "$W" -I{} bash -c 'run_one "$1"' _ {}

fail=0
for e in "${SEQ[@]}" "${PAR[@]}"; do
  name="${e%%|*}"; cmd="${e#*|}"
  echo "=== $name: python3 $cmd"
  cat "$OUT/$name.txt"
  rc="$(cat "$OUT/$name.rc")"
  echo "exit $rc"
  echo
  [ "$rc" = 0 ] || fail=1
done

echo "=== D: summary.py (added for this submission)"
set +e
"$PY" summary.py "$OUT" 2>&1
src=$?
set -e
echo "exit $src"
[ "$src" = 0 ] || fail=1
echo
if [ "$fail" = 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; fi
exit "$fail"
