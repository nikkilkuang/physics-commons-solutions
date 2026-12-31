#!/bin/sh
# Added for this submission (packaging agent). Re-runs our reviewer's check sparse_drift.py with the arguments of the
# three archived outputs in out/ and compares each with the archived file (../solution/compare_outputs.py; the "secs"
# field, an elapsed time, is not compared). Usage, from this folder:  sh run_checks.sh
# About one minute on one core in total; this is the whole check, there is no longer mode.
# Needs Python 3.12 with requirements.txt (`python` on the PATH). Exit code 0 only if every output agrees.
set -u
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
tmp=$(mktemp -d)
status=0
check() {   # check <archived file in out/> <arguments of sparse_drift.py>
  f=$1; shift
  echo "== python sparse_drift.py $* -> out/$f"
  if python sparse_drift.py "$@" > "$tmp/$f"; then
    cat "$tmp/$f"
    printf -- '-> %s: ' "out/$f"
    python ../solution/compare_outputs.py "out/$f" "$tmp/$f" --ignore secs || status=1
  else
    echo "FAILED"; status=1
  fi
}
check drift_3sat_g3.jsonl --pred 3sat --gamma 3
check drift_maj3_g3.jsonl --pred maj3 --gamma 3
check drift_3sat_g0.jsonl --pred 3sat --gamma 0 --alphas 64
rm -rf "$tmp"
[ $status -eq 0 ] && echo "All three outputs agree with the archived files in out/ (apart from the elapsed times)."
exit $status
