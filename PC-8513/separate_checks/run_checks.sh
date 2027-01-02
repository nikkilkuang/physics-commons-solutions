#!/bin/sh
# Our reviewer's separate replay (written for the package; see README.md in this folder).
#   sh separate_checks/run_checks.sh [ORDER [RESIDUE MODULUS]]     default: 12 (all of order 12)
# Needs geng from ../work/portable-reference/ (built by ../verify.sh), a C compiler (CC), libgmp.so.10 and, for
# stage2.py, python-flint (PYTHON: an interpreter that has it). Writes only into separate_checks/work/.
set -eu
HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(dirname "$HERE")
PY=${PYTHON:-python3}
CC=${CC:-cc}
N=${1:-12}; R=${2:-0}; M=${3:-1}
GENG=$ROOT/work/portable-reference/geng
[ -x "$GENG" ] || { echo "geng not found: run sh verify.sh (or python3 -S solution/portable_census.py build) first"; exit 2; }
W=$HERE/work
mkdir -p "$W/raw" "$W/json"
echo "== build chk"; "$CC" -O2 -o "$W/chk" "$HERE/chk.c" -l:libgmp.so.10
echo "== test_chk.py (brute-force colouring counts)"; "$PY" -E -s "$HERE/test_chk.py" "$W/chk"
tag=n${N}_r${R}_of_${M}
echo "== replay $tag"
if [ "$M" = 1 ]; then "$GENG" -q -d2D4 "$N"; else "$GENG" -q -d2D4 "$N" "$R/$M"; fi | "$W/chk" > "$W/raw/$tag.txt"
(cd "$W" && "$PY" -E -s "$HERE/stage2.py" "raw/$tag.txt" "json/$tag.json")
echo "== compare with the receipts"
"$PY" -E -s "$HERE/compare.py" "$W/json" "$ROOT/solution/data/census" "$ROOT/solution/data/structured/quartic-residues-through-19.zip"
echo "== Burnside count of order $N (degrees 2 to 4)"; "$PY" -E -s "$HERE/my_burnside.py" "$N"
