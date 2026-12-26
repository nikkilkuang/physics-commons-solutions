#!/bin/bash
# Certified pipeline (Theorems 1-4, 10).  About 1.5 h on 5 cores.  Start: background.py (45 min) unless $DATA/bgqH_384_736.txt exists; needs $DATA/start_40_72.npz.
set -e; cd "$(dirname "$0")"; D=${DATA:?set DATA to the output directory, see run.sh}; B=$D/bgqH_384_736.txt; export OPENBLAS_NUM_THREADS=1; run(){ local l=$1; shift; echo "$(date -u +%H:%M:%S) $*"; "$@" > $D/$l.log 2>&1 || { echo "FAILED $l"; tail -5 $D/$l.log; exit 1; }; }
[ -f $B ] || run bgqH_384_736 python3 background.py 384 736 60 110 21 20 $D/start_40_72.npz $B 480
[ -f $D/background_cert.npz ] || run background_cert python3 certify_background.py $B $D/background_cert.npz 85 1000 60 260 150
[ -f $D/residual.json ] || run certify_residual python3 certify_residual.py $B $D/background_cert.json $D/residual.json 801 800 480 5
[ -f $D/growth.npz ] || run growth python3 growth.py $D/background_cert.npz $D/growth.npz 80 1000 6 4 -8.5 768 160 5
[ -f $D/kmatrix.npz ] || run kmatrix python3 kmatrix.py $B $D/background_cert.json $D/kmatrix.npz 80 1000 480 199 40 5 320 260
[ -f $D/evolve.npz ] || OPENBLAS_NUM_THREADS=5 run evolve python3 evolve.py $D/kmatrix.npz $D/growth.npz $D/evolve.npz 1,1,2,4,8,16,16,16,32 24 14 360 440
[ -f $D/spectrum.json ] || run spectrum python3 spectrum.py $D/evolve.npz $D/spectrum.json 0.5 $B $D/background_cert.json
[ -f $D/existence.json ] || run existence python3 existence.py $B $D/background_cert.npz $D/residual.json $D/evolve.npz $D/spectrum.json $D/existence.json
[ -f $D/spectrum_inner.json ] || run spectrum_inner python3 spectrum.py $D/evolve.npz $D/spectrum_inner.json 0.15   # F22 (Theorem 10)
[ -f $D/mode.txt ] || run mode_solve python3 eigenmode.py solve $B 200 340 48 80 $D/mode.txt 300
[ -f $D/eigenmode.json ] || run eigenmode python3 eigenmode.py certify $B $D/background_cert.json $D/mode.txt $D/spectrum.json $D/evolve.npz $D/existence.json $D/eigenmode.json 481 600 360 5
echo "$(date -u +%H:%M:%S) pipeline complete"
