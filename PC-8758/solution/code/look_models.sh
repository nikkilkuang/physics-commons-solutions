#!/bin/bash
# structure factor of candidate models at d=5, L=32 (about 40 s each, 2 threads each)
cd .
for m in 1 2 3; do
  timeout 55 bin/rsos_d5m$m -L 32 -s 4,4,4,4,2 -T 2 -M 32 -K 8 -n2 64 -every 50 -burn 1500 -n 100000 -seed 4 -tmax 38 -o data/test/m5_rsos$m.bin &
done
for n in 0 1 3 6 5; do
  timeout 55 bin/dp_d5 -L 32 -s 4,4,4,1,1 -T 2 -M 32 -K 8 -n2 64 -every 25 -burn 700 -n 100000 -noise $n -seed 4 -tmax 38 -o data/test/m5_dp$n.bin &
done
wait
