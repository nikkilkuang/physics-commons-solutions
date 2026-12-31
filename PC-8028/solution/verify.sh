#!/bin/sh
# Added for this submission. Re-runs the run's three check scripts and compares each output with the file the run
# archived. Usage, from the folder that contains solution/:  sh solution/verify.sh
# Needs Python 3.12 with the versions pinned in solution/requirements.txt (`python` on the PATH). About one minute.
# Exit code 0 only if every script exits 0 and every output is identical to the archived one.
set -u
cd "$(dirname "$0")"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
tmp=$(mktemp -d)
status=0
for pair in "check.py check-output.txt" "check_tree.py tree-output.txt" "check_tree_independent.py tree-independent-output.txt"; do
  set -- $pair
  echo "== python $1"
  if python "$1" > "$tmp/$2"; then
    cat "$tmp/$2"
    if cmp -s "$tmp/$2" "$2"; then
      echo "-> exit 0; output identical to $2"
    else
      echo "-> exit 0; output DIFFERS from $2:"
      diff "$2" "$tmp/$2"
      status=1
    fi
  else
    cat "$tmp/$2"
    echo "-> $1 FAILED"
    status=1
  fi
done
rm -rf "$tmp"
[ $status -eq 0 ] && echo "All three checks passed; all outputs identical to the archived files."
exit $status
