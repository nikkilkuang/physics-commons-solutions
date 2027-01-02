#!/bin/bash
# hop search with growing list of parents:  hop_loop.sh GPU CPUS CPUS_DEEP FIRST SEED0 MINUTES FMAX PMIN [MODE]        stop: touch runs/HOP_LOOP_STOP_$GPU (after the running round)
# round k = FIRST, FIRST+1, ...: parents (all different known semi-ghost minima below PMIN, code/semi_hop.py parents, MODE balance: classes balanced) -> runs/semi_s/parents_gGPU_k.npz; stream of children for MINUTES (runs/ss_hopk, seed SEED0+k);
# deep descents of everything that passed in any scan since the last deep phase (runs/sm_kk), new minima become parents of the next round
cd /workspace; G=$1; C=$2; CD=$3; k=$4; S=$5; M=$6; FM=$7; PM=$8; MODE=${9:-balance}
while [ ! -e runs/HOP_LOOP_STOP_$G ]; do
  P=runs/semi_s/parents_${SS:+${SS}_}g${G}_$k.npz; [ -e $P ] || taskset -c $CD python3 code/semi_hop.py parents $P $PM $MODE 2>&1 | grep -v W0101 | head -12
  O=runs/${SS:-ss}_hop$k; echo "$(date -u +%FT%TZ) round $k: stream $O"
  KNOWN=$P NW=4 TH=${TH:-20:-4,40:-9,60:-12.5,80:-14.5,100:-15.8,140:-17.2,200:-18.7,300:-20.2,400:-21.1,500:-21.6,600:-21.85} bash code/skel.sh $G $C $O $((S + k)) 10 hop:$P &
  for i in $(seq 1 $((M * 6))); do sleep 10; [ -e runs/HOP_LOOP_STOP_$G ] && break; done; touch $O/STOP; wait
  echo "$(date -u +%FT%TZ) round $k: $(tail -1 $O/log.jsonl | cut -c1-20) $(grep '^end' logs/${SS:-ss}_hop$k.log | tail -1)"; bash code/deep_phase.sh $k $G $CD $FM -22.3; echo "$(date -u +%FT%TZ) round $k: deep phase finished"
  taskset -c $CD python3 code/new_minima.py runs/${SM:-sm}_k$k 6 2>&1 | grep -v W0101; k=$((k + 2))
done
