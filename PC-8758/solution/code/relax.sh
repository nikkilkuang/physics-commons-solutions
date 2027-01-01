#!/bin/bash
# relaxation of the low modes from a flat start: many short independent runs. args: binary-suffix L splits M every nmeas first last outdirtag
cd .
for i in $(seq $7 $8); do bin2/rsos_$1 -L $2 -s $3 -M $4 -K 2 -n2 6 -burn 0 -every $5 -n $6 -seed $((900000+i)) -o data/relax/$9_$i.bin 2>/dev/null; done
