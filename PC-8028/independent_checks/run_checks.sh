#!/bin/sh
# Added for this submission (packaging agent): re-runs the reviewer's checks and compares each output with the file
# archived in out/. Usage, from this folder:  sh run_checks.sh [quick|full]
#   quick (default): k2_quartic, onersb, grid_dp for SK and t^4 at K = 3, sparse_mp seed 1 of rows a, c, e
#                    (about 4 minutes on one core)
#   full:            every archived output (about 1 hour on one core; grid_dp at K = 6 takes about 10 minutes each)
# Needs Python 3.12 with requirements.txt (`python` on the PATH). Exit code 0 only if all outputs are identical.
set -u
cd "$(dirname "$0")"
mode=${1:-quick}
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
tmp=$(mktemp -d)
status=0
check() {   # check <archived file in out/> <command...>
  f=$1; shift
  echo "== $* -> out/$f"
  "$@" > "$tmp/$f" 2> "$tmp/$f.err" || { echo "FAILED"; cat "$tmp/$f.err"; status=1; return; }
  if cmp -s "$tmp/$f" "out/$f"; then echo "identical"; else echo "DIFFERS:"; diff "out/$f" "$tmp/$f"; status=1; fi
}
sp2() {     # two sparse_mp runs appended to one file, as in the reviewer's runs
  f=$1; a=$2; b=$3
  echo "== sparse_mp.py $a ; sparse_mp.py $b -> out/$f"
  { python sparse_mp.py $a && python sparse_mp.py $b; } > "$tmp/$f" 2>&1 || { echo FAILED; status=1; return; }
  if cmp -s "$tmp/$f" "out/$f"; then echo "identical"; else echo "DIFFERS:"; diff "out/$f" "$tmp/$f"; status=1; fi
}
sp1() {
  f=$1; a=$2
  echo "== sparse_mp.py $a -> out/$f"
  python sparse_mp.py $a > "$tmp/$f" 2>&1 || { echo FAILED; status=1; return; }
  if cmp -s "$tmp/$f" "out/$f"; then echo "identical"; else echo "DIFFERS:"; diff "out/$f" "$tmp/$f"; status=1; fi
}
check k2_quartic.txt python k2_quartic.py
check onersb.txt python onersb.py
check dp_sk_3.txt python grid_dp.py sk 3
check dp_p4_3.txt python grid_dp.py p4 3
if [ "$mode" = full ]; then
  check dp_sk_4.txt python grid_dp.py sk 4
  check dp_sk_6.txt python grid_dp.py sk 6
  check dp_p4_4.txt python grid_dp.py p4 4
  check dp_p4_6.txt python grid_dp.py p4 6 0.004 0.55,0.62,0.70,0.82,1.05
  check dp_xor4_4.txt python grid_dp.py xor4 4
  check dp_mix24_4.txt python grid_dp.py mix24 4
  seeds="1 2 3"
else
  seeds="1"
fi
for s in $seeds; do
  sp2 sp_a_$s.txt "2 3 8 400000 $s 1 1 2 1" "2 3 32 200000 $s 1 1 2 1"
  sp2 sp_c_$s.txt "4 3 8 400000 $s 2 1 2 0.5" "4 3 32 150000 $s 2 1 2 0.5"
  sp1 sp_e_$s.txt "4 4 16 200000 $s 2 1 1 2 0.5"
  if [ "$mode" = full ]; then
    sp2 sp_b_$s.txt "2 3 128 80000 $s 1 1 2 1" "2 3 512 20000 $s 1 1 2 1"
    sp1 sp_d_$s.txt "4 3 128 40000 $s 2 1 2 0.5"
    sp1 sp_f_$s.txt "4 4 64 60000 $s 2 1 1 2 0.5"
  fi
done
rm -rf "$tmp"
[ $status -eq 0 ] && echo "All re-run outputs ($mode mode) are identical to the archived files in out/."
exit $status
