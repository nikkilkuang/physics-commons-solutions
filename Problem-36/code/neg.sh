#!/bin/bash
# hop search without the coil-coil limit among designs in which one coil links the plasma in the opposite sense:  neg.sh start|stop OUT SEED DIRS [ranks]
unset TRUE FOUND CLS; export NEG=1 STREAM=1 SUB=0.5 B=${B:-64} START=runs/gr_a/pool.npz POOLP=0 TEMP=${TEMP:-0.15} PAUSE=0 NW=${NW:-5} TH=${TH:-20:-15,40:-19.5,60:-20.6,80:-21.0,100:-21.3,140:-21.6,200:-21.85} GCUT=${GCUT:--20.8,-21.6,-22.0,-22.3,-22.45,-22.5,-22.55}
export KINDSET=${KINDSET:-rec1:0.28,rec2:0.14,rec2b:0.06,cross:0.12,rigid:0.14,noise:0.08,blend:0.08,ref:0.04,swap:0.02,graft:0.02,split:0.01,merge:0.01}
O=$2; N=$(basename $O)
if [ "$1" = start ]; then mkdir -p $O; rm -f $O/STOP; for g in ${5:-0 1}; do CPUS=${CP:-$((g*8))-$((g*8+7))} setsid nohup bash code/keep.sh $g $O logs/${N}_g$g.log python code/ghostramp.py $O $g 2 48 hop:$3:$4 > /dev/null 2>&1 & done
else bash code/grctl.sh stop $O; fi
