#!/bin/bash
# two fits at a time, 4 threads each
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 TRAIN_THREADS=4; P=/workspace/work/audit3; cd /tmp/audit3
one(){ python3 $P/toy_fit.py /tmp/audit3/$1.npz $2 /tmp/audit3/fit_$1_$2.npz > /tmp/audit3/fit_$1_$2.log 2>&1; echo "$1 $2 rc=$? $(date +%T)"; }
python3 $P/toy_make.py /tmp/audit3/toy2.npz 7002 flat
one toy1 corrected & one toy1 true & wait
one toy1 measured & one toy2 corrected & wait
one toy2 measured
echo finished
