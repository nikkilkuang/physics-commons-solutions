#!/bin/sh
# Added for this submission. Re-runs the run's three check scripts (check_algebra.py, experiment.py, which imports
# message_passing.py, and verify_experiment.py) in a temporary copy, so the archived files here are not overwritten, and
# compares every output with the file the run archived (compare_outputs.py: identical, or equal up to last-digit
# rounding). Usage, from the folder that contains solution/:  sh solution/verify.sh
# Needs Python 3.12 with the versions pinned in solution/requirements.txt (`python` on the PATH). About one minute.
# Exit code 0 only if every script exits 0 and every output agrees with the archived one.
set -u
here=$(cd "$(dirname "$0")" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMBA_NUM_THREADS=1
tmp=$(mktemp -d)
cp "$here/check_algebra.py" "$here/message_passing.py" "$here/experiment.py" "$here/verify_experiment.py" \
   "$here/solution.md" "$tmp/"
cd "$tmp"
# Run a script with its own folder importable, also under `python -I` (which does not add it to the path).
run() { python -c 'import runpy, sys; sys.path.insert(0, "."); sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name="__main__")' "$@"; }
status=0
step() {   # step <script> <stdout file>; then compare the listed outputs
  script=$1; out=$2; shift 2
  echo "== python $script"
  if run "$script" > "$out"; then
    cat "$out"
    for f in "$out" "$@"; do
      printf -- '-> %s: ' "$f"
      python "$here/compare_outputs.py" "$here/$f" "$f" || status=1
    done
  else
    cat "$out"
    echo "-> $script FAILED"
    status=1
  fi
}
step check_algebra.py check_algebra.txt
step experiment.py experiment.txt experiment.csv
step verify_experiment.py verification.txt
cd /; rm -rf "$tmp"
[ $status -eq 0 ] && echo "All three checks passed; all outputs agree with the archived files."
exit $status
