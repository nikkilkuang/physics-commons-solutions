#!/bin/bash
# Runs every check and test that solution.md refers to, several at a time, and writes one log per command to ../data/.
# usage: bash run_all.sh [checks|numerics|all] [number of parallel jobs, default 6]
# checks: computer algebra and constants (seconds). numerics: tests of the inputs and of the rates (about ten minutes); no proof depends on them.
cd "$(dirname "$0")" || exit 1; mkdir -p ../data; what=${1:-all}; jobs=${2:-6}; export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
list=$(mktemp)
if [ "$what" != numerics ]; then for f in check_*.py; do echo "${f%.py}|python3 $f"; done >> "$list"; fi
if [ "$what" != checks ]; then
  for m in 0 1 2 5; do echo "kernel_bound_m$m|python3 test_kernel_bound.py $m"; done >> "$list"
  for m in 0 1 2 5; do for s in 1 -1; do echo "kernel_large_m${m}_s${s}_11500|python3 test_kernel_large.py $m 11500 $s"; done; echo "kernel_large_m${m}_1000|python3 test_kernel_large.py $m 1000"; done >> "$list"
  for m in 0 1 2 5 20; do echo "kernel_large_m$m|python3 test_kernel_large.py $m"; done >> "$list"
  for k in sp1H sm1H sp1I sm1I sp2H sm2H sp0 sm0; do echo "conormal_$k|python3 test_conormal.py $k"; done >> "$list"
  for a in "0 3" "1 3" "2 4"; do for s in 1 -1; do echo "modestability_s${s}_m${a% *}|python3 test_modestability.py $s $a"; done; done >> "$list"
  echo "scaling|python3 test_scaling.py" >> "$list"; for m in 0 1 -1 2 5; do echo "forbidden_m$m|python3 test_forbidden.py $m"; done >> "$list"
  for s in 1 -1; do for m in 0 1 2; do echo "rates_s${s}_m$m|python3 test_rates.py $s $m 180 5 horizon 1024"; echo "energies_s${s}_m$m|python3 test_energies.py $s $m 128 5 horizon 256 2"; done; done >> "$list"
  echo "profile_m2|python3 test_profile.py 2 240 3 horizon 10" >> "$list"
  for s in 1 -1; do for m in 0 1 2; do echo "representation_s${s}_m$m|python3 test_representation.py $s $m"; done; done >> "$list"
  for s in 1 -1; do for m in 0 1 2; do echo "all_data_s${s}_m$m|python3 test_all_data.py $s $m"; done; done >> "$list"
  echo "all_data_s1_m2_long|python3 test_all_data.py 1 2 240 12 3 2 13" >> "$list"
  for s in 1 -1; do for a in "10 3" "36 6"; do echo "all_data_s${s}_m1_${a/ /_}|python3 test_all_data.py $s 1 128 $a 2 9"; done; done >> "$list"
  for a in "1 200" "1 260" "2 200" "2 260"; do set -- $a; echo "alpha_rate_m$1_N$2|python3 test_alpha_rate.py $1 $2 3"; done >> "$list"
  for s in 1 -1; do for m in 0 1 2; do echo "pointwise_s${s}_m$m|python3 test_pointwise.py $s $m 160 5 horizon 9"; done; done >> "$list"
  for k in horizon gauss; do echo "charge_$k|python3 test_charge.py 160 5 $k 10"; done >> "$list"
  echo "charge_data|python3 test_charge_data.py 300 4 9 0.1" >> "$list"
  for m in 1 2 3; do echo "growth_functional_m$m|python3 test_growth_functional.py $m"; done >> "$list"
  echo "growth_functional_m1_14_4|python3 test_growth_functional.py 1 14 4" >> "$list"
  for m in 1 2; do echo "growth_maxwell_m$m|python3 test_growth_maxwell.py $m 200 5 10"; done >> "$list"
  for a in "1 gauss" "1 horizon" "2 horizon" "3 horizon" "1 both" "2 both" "3 both"; do set -- $a
    echo "growth_m$1_$2|python3 test_growth.py $1 200 3 $2 10 | tee ../data/tmp_g_$1_$2.txt; python3 test_growth_constant.py $1 $2 ../data/tmp_g_$1_$2.txt; rm -f ../data/tmp_g_$1_$2.txt"; done >> "$list"
fi
one() { n=${1%%|*}; c=${1#*|}; t0=$(date +%s); { echo "\$ $c"; bash -c "$c"; echo "exit code $?"; } > ../data/$n.log 2>&1; r=$(grep '^exit code' ../data/$n.log | tail -1); f=$(grep -c 'FAIL' ../data/$n.log); echo "$n: $r, lines with FAIL: $f, $(( $(date +%s)-t0 )) s"; }
export -f one; tr '\n' '\0' < "$list" | xargs -0 -P "$jobs" -I{} bash -c 'one "$@"' _ {}; rm -f "$list"
