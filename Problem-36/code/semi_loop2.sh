#!/bin/bash
# search for new arrangements in the tighter relaxed landscape (FREE=plasma: only coils around the plasma may pass through each other) on one GPU, in turns:  semi_loop2.sh GPU CPUS RUN SEED CONFIG PREFIX HOURS FMAX NMAX RADIUS PMAX
# 1. staged evolution with all known minima on the tabu list (evo15.py)   2. descents with the exact grid of its new designs (semi_deep.py)   3. tabu list (semi_tabu.py)   4. closings of every new minimum below the best known value (semi_close.py)
# stop: touch RUN/STOPALL (ends after the running part; touch RUN/STOP ends the evolution part as well)
cd /workspace; export FREE=plasma SEMI='runs/sm_*/semi.npz,runs/sp_*/semi.npz'; G=$1; C=$2; R=$3; SEED=$4; CF=$5; P=$6; H=$7; FM=$8; NM=$9; RT=${10}; PM=${11}; N=$(basename $R); BEST=-22.8553; mkdir -p $R
k=0; while [ -e ${P}$k/DONE ]; do k=$((k+1)); done
while [ ! -e $R/STOPALL ]; do
  rm -f $R/STOP; CPUS=$C bash code/keep.sh $G $R logs/$N.log python3 code/evo15.py $R $SEED $H $CF
  CUDA_VISIBLE_DEVICES= taskset -c $C python3 code/novel_pool.py $R $P $k $FM $NM >> logs/$N.log 2>&1
  K=runs/th_calib/none.npz; for d in $(ls -d runs/sp_*[0-9] 2>/dev/null); do [ $d != ${P}$k ] && [ -e $d/semi.npz ] && K=$K,$d/semi.npz; done
  TOP=${TOP:--20.0,-21.0,-21.5,-21.8,-22.0,-22.1} CPUS=$C bash code/keep.sh $G ${P}$k logs/$N.log python3 code/semi_deep.py ${P}$k/pool.npz ${P}$k/semi.npz $PM $K
  CUDA_VISIBLE_DEVICES= taskset -c $C python3 code/semi_tabu.py round $R ${P}$k $RT 2>&1 | tee -a logs/$N.log | grep ROUND >> logs/semi_rounds.txt
  if python3 -c "
import sys, numpy as np; z = np.load('${P}$k/semi.npz'); sys.exit(0 if ((z['why'] == 3) & (z['phi'] < $BEST)).any() else 1)"; then
    CPUS=$C bash code/keep.sh $G ${P}$k logs/$N.log python3 code/semi_close.py ${P}$k/closed.npz ${P}$k/semi.npz $BEST 2 64 200 300 12 1300; grep "closed" logs/$N.log | tail -3 >> logs/semi_rounds.txt
  fi
  touch ${P}$k/DONE; k=$((k+1))
done
