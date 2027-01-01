#!/bin/bash
# Runs the 14 check scripts of this folder, one after the other (about 1-2 minutes in all).
# Usage (from any directory): bash solution/checks/run_all.sh
# Needs Python 3.12 with the packages of requirements.txt. Exit code 0 means that every script passed.
# (Added for the submission; the list of scripts and their order are those of the run's README.)
D=$(cd "$(dirname "$0")" && pwd)
fail=0
for f in check_expansions check_quadratic_form check_upper_linear check_fillin check_contact check_second_variation \
         check_cutoff check_thin_collar check_modules check_null_cone_sign check_folded_slice \
         gah_symbolic gah_minkowski gah_slice_check; do
  echo "=== $f.py"
  python3 -I "$D/$f.py"
  rc=$?
  echo "=== $f.py: exit code $rc"
  [ $rc = 0 ] || fail=1
done
if [ $fail = 0 ]; then echo "=== all 14 scripts: exit code 0"; else echo "=== at least one script FAILED"; fi
exit $fail
