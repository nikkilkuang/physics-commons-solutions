#!/bin/bash
# Replays of the branch-and-bound trees from the run's frozen C++ sources (written for this submission).
#
#   bash replay.sh <mode> <new empty folder> [jobs]
#
# modes (core-hours from the run's recorded times of the selected records; divide by [jobs] for the wall time):
#   sample           40 random records of each marked forest and the two forest roots (seed 20270102), and the 15
#                    reflection-chart roots with 10 random reflection records and their ancestors: about 0.7
#   marked-Wilson    all 4,980 records of the Wilson forest: about 16
#   marked-E3        all 4,133 records of the third-weight forest: about 22
#   reflection-cert  the 469 reflection records whose chart inputs are in solution/data/ (with their ancestors): about 3.1
#   reflection-all   all 2,369 reflection records: about 25. It first unpacks the other 56 chart input files
#                    (559 MB) from records/reflection_inputs.tar.xz.part* (tools/unpack_chart_inputs.py).
# Needs Python 3.12 with the packages of requirements.txt (`python3`, or set PYTHON); the compiler is the run's,
# Zig 0.14.1 (PyPI package ziglang), or the system g++ with COMPILER=g++ (with g++ a record can give a different,
# also complete, tree; see README.md). Each record's regenerated report and frontier are compared with the record's
# sha256 (marked forests) or with the pinned replay proof and stored log (reflection charts).
# Output: <folder>/<part>/records.jsonl and summary.json. Exit code 0 only if every selected record matches.
set -u
M=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
MODE=${1:?usage: bash replay.sh <mode> <new empty folder> [jobs]}
W=${2:?usage: bash replay.sh <mode> <new empty folder> [jobs]}
J=${3:-1}
PY=${PYTHON:-python3}
CC=${COMPILER:-zig}
mkdir -p "$W" && W=$(cd "$W" && pwd)
[ -z "$(ls -A "$W")" ] || { echo "$W is not empty"; exit 2; }
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cp -R "$M/solution" "$W/solution"
"$PY" -I "$M/tools/unpack_records.py" --materials "$M" --root "$W" || exit 1
fail=0
marked() { "$PY" -I "$M/tools/replay_marked.py" --root "$W" --forest "$1" --out "$W/marked_$1" --jobs "$J" --compiler "$CC" "${@:2}" || fail=1; }
reflection() { "$PY" -I "$M/tools/replay_reflection.py" --root "$W" --out "$W/reflection" --jobs "$J" --compiler "$CC" "$@" || fail=1; }
case "$MODE" in
  sample) marked Wilson --sample 40; marked E3 --sample 40; reflection --sample 10 ;;
  marked-Wilson) marked Wilson --all ;;
  marked-E3) marked E3 --all ;;
  reflection-cert) reflection --cert ;;
  reflection-all) "$PY" -I "$M/tools/unpack_chart_inputs.py" --materials "$M" --root "$W" || exit 1; reflection --all ;;
  *) echo "unknown mode $MODE"; exit 2 ;;
esac
echo "replay.sh $MODE: $([ $fail -eq 0 ] && echo 'all selected records match' || echo 'SOME RECORDS DO NOT MATCH')"
exit $fail
