#!/bin/bash
# Quick checks of these materials (written for this submission). About 6 minutes on one core.
#
#   bash verify.sh <new empty folder>
#
# Needs Python 3.12 with the packages of requirements.txt (`python3`, or set PYTHON). Copies solution/ into the folder,
# unpacks the record archives there (checking every file against the run's hash list), and runs, in that copy:
#   - the parent-join checks of both marked forests (tools/join_check.py), compared with the run's join records;
#   - the run's scripts that regenerate the root inequalities (hypotheses files), the reflection parities, the anchor
#     values and shells, the integral D-centre audit, the certified local values, the validated value at a generic
#     point, the Haar-search endpoints, and the cusp and bound checks;
# and compares the regenerated files with the shipped ones. These checks cover the bookkeeping of the trees and the
# Arb/exact computations; they do not re-run the trees (see replay.sh). Nothing is written outside the folder.
# The run's scripts are started with `python -E -s` (their own folder must be on sys.path for their imports); our tools
# with `python -I`. Output: <folder>/out/ (summary.txt and one file per step). Exit code 0 only if every check passes.
set -u
M=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
W=${1:?usage: bash verify.sh <new empty folder>}
PY=${PYTHON:-python3}
mkdir -p "$W" && W=$(cd "$W" && pwd)
[ -z "$(ls -A "$W")" ] || { echo "$W is not empty"; exit 2; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1 NUMBA_CACHE_DIR="$W/numba_cache"
cp -R "$M/solution" "$W/solution"
mkdir -p "$W/out"
S=$M/solution/data
N=$W/solution/data
fail=0
step() {   # step <name> <command ...>: run in the work copy, output to out/<name>.txt
  local name=$1; shift
  local t0=$SECONDS
  touch "$W/out/$name.start"; sleep 1
  ( cd "$W" && "$@" ) > "$W/out/$name.txt" 2>&1
  local ec=$?
  echo "$name exit=$ec seconds=$((SECONDS - t0))" | tee -a "$W/out/summary.txt"
  [ $ec -eq 0 ] || fail=1
}
same() {   # same <step name> <regenerated file> <shipped file> [compare options]
  local name=$1 new=$2 old=$3; shift 3
  if [ ! "$new" -nt "$W/out/$name.start" ]; then    # the step must have written the file
    echo "$name: $(basename "$new") NOT REGENERATED" | tee -a "$W/out/summary.txt"; fail=1; return
  fi
  "$PY" -I "$M/tools/compare_outputs.py" "$new" "$old" "$@" > "$W/out/$name.$(basename "$new").compare.txt" 2>&1
  local ec=$?
  echo "$name: $(basename "$new") $([ $ec -eq 0 ] && echo 'same as shipped' || echo 'DIFFERENT from shipped')" | tee -a "$W/out/summary.txt"
  [ $ec -eq 0 ] || fail=1
}
step unpack "$PY" -I "$M/tools/unpack_records.py" --materials "$M" --root "$W"
step join_Wilson "$PY" -I "$M/tools/join_check.py" --root "$W" --forest Wilson --out "$W/out/join_Wilson.json"
step join_E3 "$PY" -I "$M/tools/join_check.py" --root "$W" --forest E3 --out "$W/out/join_E3.json"
step hypotheses "$PY" -E -s solution/check_minimizer_hypotheses.py
same hypotheses "$N/marked_tree/hypotheses_Wilson.json" "$S/marked_tree/hypotheses_Wilson.json"
same hypotheses "$N/marked_tree/hypotheses_E3.json" "$S/marked_tree/hypotheses_E3.json"
step parities "$PY" -E -s solution/check_reflection_parities.py
same parities "$N/pivot_charts/radius300_input_checks/parities.json" "$S/pivot_charts/radius300_input_checks/parities.json"
step anchors "$PY" -E -s solution/check_global_anchors.py
same anchors "$N/marked_tree/comparison_anchors.json" "$S/marked_tree/comparison_anchors.json"
step shells "$PY" -E -s solution/check_anchor_shells.py
same shells "$N/marked_tree/comparison_anchor_shells.json" "$S/marked_tree/comparison_anchor_shells.json"
step centers "$PY" -E -s solution/check_marked_centers.py
same centers "$N/pivot_charts/14_0_0_least/auxiliary_audit.json" "$S/pivot_charts/14_0_0_least/auxiliary_audit.json"
step certify "$PY" -E -s solution/certify.py --out "$W/out/certificates.json"
same certify "$W/out/certificates.json" "$S/certificates.json"
step value "$PY" -E -s solution/validated_value.py --vector 15 --area 6.5 --out "$W/out/validated_generic_high.json"
same value "$W/out/validated_generic_high.json" "$S/validated_generic_high.json" --ignore cold --ignore warm --ignore median
step haar "$PY" -E -s solution/check_haar_local.py ends
same haar "$N/haar_local/seed_1/end_check.json" "$S/haar_local/seed_1/end_check.json" --rtol max_finer_change=0.05
step cusps "$PY" -E -s solution/check_cusps.py
step bounds "$PY" -E -s solution/check_bounds.py
if [ -d "$M/check_output/verify/out" ]; then    # printed outputs of the last two, as in our run
  same cusps "$W/out/cusps.txt" "$M/check_output/verify/out/cusps.txt"
  same bounds "$W/out/bounds.txt" "$M/check_output/verify/out/bounds.txt"
fi
echo "verify.sh: $([ $fail -eq 0 ] && echo 'all checks passed' || echo 'SOME CHECKS FAILED')" | tee -a "$W/out/summary.txt"
exit $fail
