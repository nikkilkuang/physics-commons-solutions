#!/bin/bash
# uniform_inverse.py with elements of order 3, 4 and 5: the constant without the parameters lambda_a grows like 1/m^2.
# 12 threads. The runs of order 5 need up to about 25 GB each and are done one after the other. About 70 minutes.
cd "$(dirname "$0")"; mkdir -p out; R=venv/run.sh; U="uniform_inverse.py"; M="1e-2 3e-3 1e-3"
( NT=6 timeout 5000 $R $U square 3 1.0 0.5 0.7 -0.5 $M > out/uniform_square_p3_nu-0.5.txt 2>&1
  NT=6 timeout 5000 $R $U square 4 1.0 0.5 0.7 -0.5 $M > out/uniform_square_p4_nu-0.5.txt 2>&1 ) &
( NT=6 timeout 5000 $R $U square 4 1.0 0.5 0.7 -0.1 $M > out/uniform_square_p4_nu-0.1.txt 2>&1
  NT=6 timeout 7000 $R $U octa 4 1.0 0.5 0.7 -0.5 $M > out/uniform_octa_p4_nu-0.5.txt 2>&1 ) &
wait
NT=12 timeout 7000 $R $U square 5 1.0 0.5 0.7 -0.5 $M > out/uniform_square_p5_nu-0.5.txt 2>&1
NT=12 timeout 7000 $R $U square 5 1.0 0.5 0.7 -0.1 $M > out/uniform_square_p5_nu-0.1.txt 2>&1
echo BATCH5 DONE
