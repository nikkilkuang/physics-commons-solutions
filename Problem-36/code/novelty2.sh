#!/bin/bash
# search for new ghost families on one GPU, in turns (the deep engine is slow beside another program):  [FIRST=deep] novelty2.sh GPU CPUS RUN SEED CONFIG PREFIX HOURS FMAX NMAX RADIUS
# 1. staged evolution without the coil-coil limit, known families on the tabu list (evo13.py)   2. its new designs: deep descents, closings of every ghost minimum that is not known (ghostramp.py)
# 3. starts that fell into known minima and the new minima go on the tabu list (novel_tabu.py)
# stop: touch RUN/STOPALL (ends after the running part; touch RUN/STOP or PREFIX<k>/STOP to end that part as well)
cd /workspace; G=$1; C=$2; R=$3; SEED=$4; CF=$5; P=$6; H=$7; FM=$8; NM=$9; RT=${10}; BASE=runs/gr_a,runs/gh_test2,runs/gh_t3,runs/gh_a,runs/rc_a,runs/rc_b; N=$(basename $R); OTHER=${OTHER:-}
k=0; while [ -e ${P}$k/DONE ]; do k=$((k+1)); done
if [ "$FIRST" = deep ]; then while pgrep -f "evo13.py $R " > /dev/null; do sleep 3; done; fi
while [ ! -e $R/STOPALL ]; do
  if [ "$FIRST" != deep ]; then rm -f $R/STOP; CPUS=$C bash code/keep.sh $G $R logs/$N.log python code/evo13.py $R $SEED $H $CF; fi; FIRST=
  [ -e $R/STOPALL ] && break
  CUDA_VISIBLE_DEVICES= taskset -c $C python code/novel_pool.py $R $P $k $FM $NM >> logs/$N.log 2>&1
  K=$BASE; for d in $(ls -d ${P}[0-9]* ${OTHER:+$OTHER[0-9]*} 2>/dev/null); do [ $d != ${P}$k ] && [ -e $d/gmin_0.npz ] && K=$K,$d; done
  KNOWN=$K KEEP=0.3 CPUS=$C bash code/keep.sh $G ${P}$k logs/$N.log python code/ghostramp.py ${P}$k 0 1 2 ${P}$k/pool.npz
  CUDA_VISIBLE_DEVICES= taskset -c $C python code/novel_tabu.py $R ${P}$k $RT 2>&1 | tee -a logs/$N.log | grep ROUND >> logs/novelty.txt
  touch ${P}$k/DONE; k=$((k+1))
done
