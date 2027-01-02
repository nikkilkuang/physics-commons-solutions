#!/bin/sh
# numerical action map over the (mu, k/k_c) grid; both components are covered because mu is the mass of the primary surrounded.   usage: run_actionmap.sh OUTFILE [processes]       status 0 only if all 84 blocks were computed
# 12000 starting points on one half of each circle of symmetric points (the other half is its image under -1), 400 random starts.
# (With 600 points four orbits near mu = 1 were missed: mu = 0.999, k = 1.02 k_c, 1.5458 and 1.5462 times the action of B; mu = 0.999, k = 1.0001 k_c, 1.7321 times; mu = 0.9999, k = 1.0001 k_c, 1.7546 times.
#  With 6000 points one more is missed: mu = 0.9999, k = 1.0001 k_c, 1.8761 times.)
out=$1; j=${2:-4}; d=$(mktemp -d); export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1      # otherwise every process starts one thread per CPU of the computer
for mu in 0 0.0001 0.001 0.01 0.05 0.1 0.3 0.5 0.7 0.9 0.95 0.99 0.999 0.9999; do for f in 1.0001 1.02 1.1 1.3 1.7 2.5; do echo $mu $f; done; done |
 xargs -P $j -L 1 sh -c 'python3 actionmap.py $0 $1 12000 400 1 > '$d'/m$0_f$1.txt 2>&1'
ls $d | LC_ALL=C sort | while read f; do cat $d/$f; done > $out; rm -r "$d"      # an order that does not depend on the language setting
[ $(grep -c '^mu=' $out) = 84 ]
