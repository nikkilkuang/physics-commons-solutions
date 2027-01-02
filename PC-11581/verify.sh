#!/bin/sh
# Re-run the commands of README.md in a fresh copy of this package and compare every output with the stored one.
#
#   GAP_ROOT=/path/to/gap PYTHON=/path/to/python3 sh verify.sh [--full]
#
# GAP_ROOT is the GAP root directory: it contains the `gap` start script and pkg/transgrp with the degree-32 data in
# pkg/transgrp/dat32 (see README.md, "Requirements"). PYTHON defaults to python3. A C++17 compiler must be on PATH
# as `c++`. --full adds the slow re-enumeration `small_degree/through47/verify.py --full` (about 7 minutes on 8 cores).
# The copy is made in a new temporary directory and kept; its path and one line per command are printed. Exit status
# 0 if every command succeeded and every comparison matched.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
: "${GAP_ROOT:?set GAP_ROOT to the GAP root directory (see README.md)}"
PY=${PYTHON:-python3}
FULL=0
[ "${1:-}" = "--full" ] && FULL=1
[ -x "$GAP_ROOT/gap" ] || { echo "no executable $GAP_ROOT/gap"; exit 2; }
[ -f "$GAP_ROOT/pkg/transgrp/dat32/trans32.grp" ] || { echo "TransGrp degree-32 data missing in $GAP_ROOT/pkg/transgrp/dat32"; exit 2; }

W=$(mktemp -d "${TMPDIR:-/tmp}/pc11581-verify.XXXXXX")
cp -R "$HERE/solution" "$HERE/search" "$HERE/checks" "$W/"
mkdir -p "$W/.software/gapsite" "$W/.bin" "$W/.out"
ln -s "$GAP_ROOT" "$W/.software/gapsite/gap"    # the run's scripts look for GAP here
printf '#!/bin/sh\nexec "%s/gap" -l "%s" "$@"\n' "$GAP_ROOT" "$GAP_ROOT" > "$W/.bin/gap"
chmod +x "$W/.bin/gap"
PATH="$W/.bin:$PATH"
OPENBLAS_NUM_THREADS=1
export PATH OPENBLAS_NUM_THREADS
echo "fresh copy: $W"

P="$PY -I -B $HERE/replay/run_script.py"
G="$GAP_ROOT/gap -l $GAP_ROOT"
T=solution/imprimitive_trees
fail=0
# name | comparison | stored output (package path) | output to compare (- = standard output, else a file written in the copy) | command
LIST="
bench|exact|replay/expected/benchmark.txt|-|P solution/benchmark.py
geometry|exact|replay/expected/propeller_geometry.txt|-|P solution/propeller_geometry.py
fem|fem|replay/expected/propeller_fem.txt|-|P solution/propeller_fem.py
ad_ten|ws|$T/all_degrees/ten.txt|-|G -A -q --quitonbreak -x 400 $T/all_degrees/ten.g
ad_finite|exact|$T/all_degrees/finite.txt|-|P $T/all_degrees/finite.py
ad_four|ws|$T/all_degrees/four.txt|-|G -A -q --quitonbreak -x 400 $T/all_degrees/four.g
ad_check|exact|$T/all_degrees/python.txt|-|P $T/all_degrees/check.py
ad_actual|ws|$T/all_degrees/gap.txt|-|G -A -q --quitonbreak -x 400 $T/all_degrees/actual.g
pf_check|exact|$T/primitive_fibers/python.txt|-|P $T/primitive_fibers/check.py
pf_geometry|exact|$T/primitive_fibers/geometry.txt|-|P $T/primitive_fibers/geometry.py
pf_checkg|ws|$T/primitive_fibers/gap.txt|-|G -A -q -T -x 600 $T/primitive_fibers/check.g
pf_physical|ws|$T/primitive_fibers/physical.txt|-|G -A -q -T -x 400 $T/primitive_fibers/physical.g
oh_small|gapsets|$T/odd_half/small.txt|-|G -A -q --quitonbreak -x 500 $T/odd_half/small.g
oh_check|exact|$T/odd_half/python.txt|-|P $T/odd_half/check.py
oh_actual|ws|$T/odd_half/gap.txt|-|G -A -q --quitonbreak -x 500 $T/odd_half/actual.g
oh_ptable|exact|$T/odd_half/python-table.txt|$T/odd_half/python-table.txt|true
oh_gtable|exact|$T/odd_half/python-table.txt|$T/odd_half/gap-table.txt|true
tb_verify|exact|$T/two_blocks/verification.txt|-|P $T/two_blocks/verify.py
ed_check|exact|$T/edge_doubles/verification.txt|-|P $T/edge_doubles/check.py
wp_check|gapws|solution/wheel_trees/primitive/gap.txt|-|G -A -q -T -x 220 --quitonbreak solution/wheel_trees/primitive/check.g
pc_check|exact|solution/paired_characters/python.txt|-|P solution/paired_characters/check.py
pc_weights|ws|replay/expected/paired_weights.txt|-|G -A -q --quitonbreak solution/paired_characters/weights.g
pc_attaining|ws|replay/expected/paired_attaining.txt|-|G -A -q --quitonbreak solution/paired_characters/attaining.g
cr_check|ws|solution/central_rotations/gap.txt|-|G -A -q solution/central_rotations/check.g
deg31|exact|solution/small_degree/verification.txt|-|P solution/small_degree/verify.py --jobs 8
binary|exact|solution/small_degree/binary/replay.txt|-|P solution/small_degree/binary/verify.py --full
forty|exact|solution/small_degree/forty/certificate.txt|-|P solution/small_degree/forty/verify.py
typed|exact|solution/typed_tiles/verification.txt|-|P solution/typed_tiles/verify.py --rebuild-catalogue --jobs 8
t47|multiset|solution/small_degree/through47/full-replay.txt|-|P solution/small_degree/through47/verify.py --jobs 8
crossing49|ws|checks/crossing49.txt|-|G -A -q checks/crossing49.g
"
[ $FULL = 1 ] && LIST="$LIST
t47full|multiset|solution/small_degree/through47/full-replay.txt|-|P solution/small_degree/through47/verify.py --full --jobs 8
"
cd "$W" || exit 2
echo "$LIST" | while IFS='|' read -r name mode expected actual cmd; do
  [ -z "$name" ] && continue
  case $cmd in
    "P "*) cmd="$P ${cmd#P }" ;;
    "G "*) cmd="$G ${cmd#G }" ;;
  esac
  s=$(date +%s)
  $cmd > ".out/$name.out" 2> ".out/$name.err" < /dev/null
  rc=$?
  e=$(date +%s)
  [ "$actual" = "-" ] && got=".out/$name.out" || got="$actual"
  if [ $rc = 0 ] && $PY -I "$HERE/replay/compare_outputs.py" "$mode" "$got" "$HERE/$expected"; then r=same; else r=DIFFERENT; fi
  echo "$name rc=$rc seconds=$((e-s)) $mode $r"
  [ $rc = 0 ] && [ $r = same ] || echo "$name" >> .out/FAILED
done
if [ -s .out/FAILED ]; then echo "FAILED: $(tr '\n' ' ' < .out/FAILED)"; exit 1; fi
echo "all commands succeeded and all outputs match"
