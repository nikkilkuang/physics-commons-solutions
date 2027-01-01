#!/bin/bash
# start-up check of all production sets (needs the raw time series data/d*/): six parts per run, averages over modes with |n|^2 <= 12 (d = 6: 9) -> solution/tables/burn_d{4,5,6}.txt. usage: burntab.sh [d ...]
cd .; export OMP_NUM_THREADS=1; T=solution/tables
for d in ${@:-4 5 6}; do
 case $d in
  4) S="4:0:48 4:1:48 4:0:64 4:1:64 4:0:96 4:1:96 4:0:128 4:1:128 4:0:192"; n=12;;
  5) S="5:0:24 5:1:24 5:0:32 5:1:32 5:0:48 5:1:48 5:0:64 5:1:64"; n=12;;
  6) S="6:0:16 6:1:16 6:0:24 6:1:24 6:0:32 6:1:32"; n=9; ls data/d6/d6m0_L48_b1.bin > /dev/null 2>&1 && grep -q 'DONE d6m0_L48_b1' data/jobs.log && S="$S 6:0:48";;
 esac
 python3 src/burncheck.py 6 $n $S > $T/burn_d$d.txt &
done; wait; tail -qn1 $T/burn_d?.txt
