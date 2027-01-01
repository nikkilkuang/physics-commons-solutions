#!/bin/bash
# validate the single-step code against the naive reference, and re-check m=1,2 after the refactoring
cd .
timeout 40 bin/naive 4 0 8 0 400 8000 4 31 &
timeout 40 bin/naive 5 0 8 0 600 4000 4 32 &
timeout 40 bin/naive 6 0 6 0 600 3000 4 33 &
timeout 40 bin/rsos_d4m0 -L 8 -s 1,2,2,2 -M 8 -K 2 -n2 4 -burn 600 -n 100000 -every 4 -check -o data/test/s4.bin -tmax 25 -seed 8 &
timeout 40 bin/rsos_d5m0 -L 8 -s 1,2,2,2,2 -M 8 -K 2 -n2 4 -burn 600 -n 100000 -every 4 -check -o data/test/s5.bin -tmax 25 -seed 8 &
timeout 40 bin/rsos_d6m0 -L 8 -s 1,2,2,2,2,2 -M 8 -K 2 -n2 4 -burn 600 -n 100000 -every 4 -check -o data/test/s6.bin -tmax 25 -seed 8 &
timeout 40 bin/rsos_d5m1 -L 8 -s 1,2,2,2,2 -M 8 -K 2 -n2 4 -burn 600 -n 100000 -every 4 -check -o data/test/s5m1.bin -tmax 25 -seed 8 &
timeout 40 bin/rsos_d5m2 -L 8 -s 2,4,4,2,2 -M 8 -K 2 -n2 4 -burn 600 -n 100000 -every 4 -check -o data/test/s5m2.bin -tmax 25 -seed 8 &
wait
