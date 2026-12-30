#!/bin/bash
# third check's scripts, unchanged, on more simulated samples (only the seeds differ): is the decomposition of the slope in README line 67-68 stable? Everything is written below work/check4/toy
export OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 MKL_NUM_THREADS=4 PYTHONDONTWRITEBYTECODE=1; cd /workspace/work/check4/toy; P=/workspace/submission/val/third_check; L=()
for s in 7001 8001 8002 8003 8004 8005 8006 8007; do /opt/venv/bin/python $P/toy_make.py /workspace/work/check4/toy/f$s.npz $s > /dev/null; L+=(/workspace/work/check4/toy/f$s.npz); done
/opt/venv/bin/python $P/shift_cause.py "${L[@]}" > shift_cause_8.txt 2>&1
rm -f f7001*.npz f800?*.npz
