#!/bin/bash
# first look: d=5 RSOS m=1 stationary runs at small L (30 s each, one thread each), plus DP re-validation
cd .
run() { # L splits M every
  timeout 45 bin/rsos_d5m1 -L $1 -s $2 -M $3 -every $4 -burn $(( $4 * 60 )) -n 100000 -seed 3 -tmax 30 -o data/test/e5_$1.bin &
}
run 8 1,2,2,2,2 8 4
run 12 1,2,2,2,2 12 8
run 16 1,4,4,2,2 16 13
run 24 2,4,4,4,2 24 27
run 32 4,4,4,4,2 16 46
timeout 40 bin/dp_d4 -L 8 -s 4,2,1,1 -M 8 -noise 1 -burn 300 -n 6000 -every 4 -o data/test/d4n1.bin -tmax 25 &
timeout 40 bin/dp_d5 -L 8 -s 2,2,2,1,1 -M 8 -noise 1 -burn 300 -n 6000 -every 4 -o data/test/d5n1.bin -tmax 25 &
wait
