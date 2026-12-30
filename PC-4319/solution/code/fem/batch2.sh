#!/bin/bash
# convergence in the order p (square, m=1e-4 and 1e-5, s=1) and zeros of lambda for the square and the octahedron, m=1e-3; 16 threads in total
cd "$(dirname "$0")"; mkdir -p out; export R=venv/run.sh
( NT=2 timeout 1500 $R lambda_test.py square 1e-4 1.0 2 1.0 0.5 0.7 > out/square_m1e-4_s1.0_p2_h1.0.txt 2>&1
  NT=2 timeout 1500 $R lambda_test.py square 1e-5 1.0 2 1.0 0.5 0.7 > out/square_m1e-5_s1.0_p2_h1.0.txt 2>&1 ) &
( NT=6 timeout 2400 $R lambda_test.py square 1e-4 1.0 4 1.0 0.5 0.7 > out/square_m1e-4_s1.0_p4_h1.0.txt 2>&1 ) &
( NT=4 timeout 2400 $R find_zero.py square 1e-3 0.9 1.0 3 1.0 0.5 0.7 > out/zero_square_m1e-3_p3.txt 2>&1 ) &
( NT=4 timeout 2400 $R find_zero.py octa 1e-3 0.9 1.0 3 1.0 0.5 0.7 > out/zero_octa_m1e-3_p3.txt 2>&1 ) &
wait
( NT=8 timeout 2400 $R lambda_test.py square 1e-5 1.0 4 1.0 0.5 0.7 > out/square_m1e-5_s1.0_p4_h1.0.txt 2>&1 ) &
( NT=8 timeout 2400 $R lambda_test.py square 1e-3 1.0 4 1.0 0.5 0.7 > out/square_m1e-3_s1.0_p4_h1.0.txt 2>&1 ) &
wait; echo BATCH2 DONE
