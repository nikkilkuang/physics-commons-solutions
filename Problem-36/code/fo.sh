#!/bin/bash
# fresh random designs without the coil-coil limit, successive halving, then closings of the new ghost minima:  fo.sh start|stop OUT SEED DIRS [ranks]       (thresholds from runs/th_calib/founders.npz)
unset TRUE; export FOUND=1 WILD=${WILD:-0} TRI=${TRI:-0} CLS=$CLS NW=${NW:-6} STREAM=1 B=${B:-32} START=runs/gr_a/pool.npz PAUSE=0 LOGA=${LOGA:-300} TH=${TH:-20:-4.5,40:-10.5,60:-12.5,100:-15,140:-16.5,200:-18.3,300:-20.0,400:-20.8,500:-21.3,600:-21.6} KN=${KN:-600:0.25}
export GCUT=${GCUT:--22.0,-22.4,-22.65,-22.8,-22.88,-22.93,-22.95} RCUT=-22.95,-22.95,-22.93,-22.93,-22.775,-22.795,-22.815
O=$2; N=$(basename $O)
if [ "$1" = start ]; then mkdir -p $O; rm -f $O/STOP; for g in ${5:-0 1}; do CPUS=${CP:-$((g*8))-$((g*8+7))} setsid nohup bash code/keep.sh $g $O logs/${N}_g$g.log python code/ghostramp.py $O $g 2 48 hop:$3:$4 > /dev/null 2>&1 & done
else bash code/grctl.sh stop $O; fi
