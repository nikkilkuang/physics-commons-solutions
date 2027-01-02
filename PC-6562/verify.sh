#!/bin/sh
# Re-run the four scripts of README.md in a fresh copy of scripts/. Each `--verify` run recomputes all its results and
# stops with an error unless they equal the stored JSON file next to it.
#
#   PYTHON=/path/to/python3 sh verify.sh
#
# PYTHON defaults to python3 and needs the packages in requirements.txt (do not add -O: the comparisons are asserts).
# The copy is made in a new temporary directory and kept; its path and one line per script are printed. Exit status 0
# if every script succeeded.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
PY=${PYTHON:-python3}
W=$(mktemp -d "${TMPDIR:-/tmp}/pc6562-verify.XXXXXX")
cp -R "$HERE/scripts" "$W/"
cd "$W/scripts" || exit 2
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export OMP_NUM_THREADS OPENBLAS_NUM_THREADS MKL_NUM_THREADS
echo "fresh copy: $W"
# Isolated mode (-I) keeps the script's directory off sys.path; public_response_check.py imports a function from
# adaptive_ma_oracle_check.py, so the copy's directory is put first explicitly.
RUN='import runpy, sys; sys.path.insert(0, "."); sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name="__main__")'
fail=0
for s in adaptive_ma_oracle_check.py public_response_check.py check.py majority_check.py; do
  t0=$(date +%s)
  "$PY" -I -B -c "$RUN" "$s" --verify > "$s.out" 2> "$s.err" < /dev/null
  rc=$?
  t1=$(date +%s)
  echo "$s rc=$rc seconds=$((t1-t0))"
  [ $rc = 0 ] || { fail=1; cat "$s.err"; }
done
if [ $fail = 0 ]; then echo "all four scripts reproduced their stored outputs"; else echo "FAILED"; exit 1; fi
