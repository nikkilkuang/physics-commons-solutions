#!/bin/bash
cd /tmp/refI_round4/checks
export OPENBLAS_NUM_THREADS=2 OMP_NUM_THREADS=2
for s in check_local check_f5_flux check_large_R check_b6_exterior check_constants check_crossing_value; do
  timeout 170 python3 $s.py > /tmp/refI_round4/run/cheap/$s.txt 2>&1
done
echo done > /tmp/refI_round4/run/cheap/finished
