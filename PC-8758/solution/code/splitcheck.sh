#!/bin/bash
# growth from a flat surface with two lattice splits (production split A, reference split B): files data/splittest/d{D}m{m}_L{L}_s{split}_{seed}.bin ; evaluate with splitcheck.py D m L A B
# usage: splitcheck.sh D m L A B nseeds M K n2 "optA" "optB" [parallel]   ; env BURN, NM, EV: start time, number and distance of the measurements (default 40, 5, 24)
cd .; D=$1; m=$2; L=$3; A=$4; B=$5; n=$6; M=$7; K=$8; N2=$9; OA=${10}; OB=${11}; P=${12:-3}
for sd in $(seq 1 $n); do for x in A B; do
  if [ $x = A ]; then s=$A; o=$OA; else s=$B; o=$OB; fi
  t=$(echo $s | tr -d ,); f=data/splittest/d${D}m${m}_L${L}_s${t}_$sd.bin
  [ -s $f ] || echo "timeout 300 bin3/rsos_d${D}m${m} -L $L -s $s -T 1 -M $M -K $K -n2 $N2 -burn ${BURN:-40} -n ${NM:-5} -every ${EV:-24} -seed $((sd*100003+D*1000+m*37)) $o -o $f > /dev/null 2>&1"
done; done | xargs -P $P -d '\n' -I{} bash -c '{}'
