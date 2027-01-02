#!/bin/sh
# Runs every check script (all at the same time, they are independent), then prints the outputs in a fixed order with run times and
# exit codes. Usage: sh solution/checks/run_all.sh
cd "$(dirname "$0")" || exit 1
echo "# $(date -u '+%Y-%m-%d %H:%M:%S UTC'), $(python3 --version 2>&1)"
# few threads per script: on a busy machine more threads make the matrix checks slower
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2
tmp=$(mktemp -d) || exit 1
list="check_antiwick check_squeezed check_weyl_flux check_weights check_exponents check_weighted_norm check_gluing check_cylinder check_nontransitive check_toy_baker check_cone check_conic_form check_neck check_badend check_reduction check_bragg"
for f in $list; do
  ( t0=$(date +%s); nice -n 10 timeout 300 python3 "$f.py" > "$tmp/$f.out" 2>&1; echo "$? $(( $(date +%s) - t0 ))" > "$tmp/$f.rc" ) &
done
wait
fail=0
for f in $list; do
  echo "== $f.py"
  cat "$tmp/$f.out"
  read -r rc sec < "$tmp/$f.rc"
  echo "-- exit code $rc, $sec s"
  [ "$rc" -eq 0 ] || fail=1
done
rm -r "$tmp"
[ $fail -eq 0 ] && echo "ALL CHECKS PASSED" || echo "SOME CHECKS FAILED"
exit $fail
