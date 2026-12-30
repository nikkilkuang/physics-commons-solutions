#!/bin/bash
# zero of lambda for the octahedron; test of the uniform linear estimate (uniform_inverse.py). At most 10 threads at a time.
cd "$(dirname "$0")"; mkdir -p out; R=venv/run.sh; U="uniform_inverse.py"
( NT=4 timeout 2400 $R find_zero.py octa 1e-3 0.955 0.97 3 1.0 0.5 0.7 > out/zero_octa_m1e-3_p3.txt 2>&1
  NT=4 timeout 1800 $R $U square 3 1.0 0.5 0.7 -0.1 1e-2 1e-4 > out/uniform_square_p3_nu-0.1.txt 2>&1 ) &
( NT=2 timeout 1800 $R $U square 2 1.0 0.5 0.7 -0.5 1e-2 1e-3 1e-4 > out/uniform_square_p2_nu-0.5_a.txt 2>&1
  NT=2 timeout 1800 $R $U square 2 1.0 0.5 0.7 -0.5 1e-5 1e-6 1e-8 > out/uniform_square_p2_nu-0.5_b.txt 2>&1 ) &
( NT=2 timeout 1800 $R $U square 2 1.0 0.5 0.7 -0.1 1e-2 1e-3 1e-4 1e-5 1e-6 1e-8 > out/uniform_square_p2_nu-0.1.txt 2>&1 ) &
( NT=2 timeout 1800 $R $U octa 2 1.0 0.5 0.7 -0.5 1e-2 1e-3 1e-4 1e-5 1e-6 > out/uniform_octa_p2_nu-0.5.txt 2>&1 ) &
wait; echo BATCH3 DONE
