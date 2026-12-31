#!/bin/bash
# one clean training of the final recipe with 4 threads: run_seed.sh <seed> <out dir>
export OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
cd /workspace
time python -W ignore code/train.py --data /data/public/train_background.npy --task /task --out "$2" --seed "$1" --threads 4
