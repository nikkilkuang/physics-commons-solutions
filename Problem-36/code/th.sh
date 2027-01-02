#!/bin/bash
# hop search at the true limits:  th.sh start|stop OUT SEED DIRS [ranks]      (settings from the calibration runs/th_calib, 04:05 UTC 1 Jan)
export TRUE=1 STREAM=1 SUB=0.5 B=${B:-64} START=${START:-runs/deep_e/pool.npz} POOLP=${POOLP:-0.05} TEMP=${TEMP:-0.25} FCUT=${FCUT:--21.85} PAUSE=${PAUSE:-0} GCUT=${GCUT:--22.1,-22.2,-22.25,-22.28,-22.3,-22.3,-22.3,-22.3,-22.3,-22.3}
O=$2; N=$(basename $O)
if [ "$1" = start ]; then mkdir -p $O; rm -f $O/STOP; for g in ${5:-0 1}; do CPUS=${CP:-$((g*8))-$((g*8+7))} setsid nohup bash code/keep.sh $g $O logs/${N}_g$g.log python code/ghostramp.py $O $g 2 48 hop:$3:$4 > /dev/null 2>&1 & done
else bash code/grctl.sh stop $O; fi
