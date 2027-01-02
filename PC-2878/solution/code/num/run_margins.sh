#!/bin/sh
# range of X phi/(omega Lambda) on a phase-space grid, 14 mass ratios x 6 energies.   usage: run_margins.sh OUTFILE [processes]       status 0 only if all 84 lines were computed
out=$1; j=${2:-2}; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
echo "mu       k/k_c      k       min      max      margin=1-max  margin*k^3/16  points" > $out
for mu in 0 0.0001 0.001 0.01 0.05 0.1 0.3 0.5 0.7 0.9 0.95 0.99 0.999 0.9999; do echo $mu; done | xargs -P $j -I{} python3 margins.py {} | LC_ALL=C sort -g -k1,1 -k2,2 >> $out
[ $(wc -l < $out) = 85 ]
