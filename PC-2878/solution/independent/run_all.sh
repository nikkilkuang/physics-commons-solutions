#!/bin/bash
# complete verification: builds (one after the other), arithmetic and formula tests, the three proofs, audits.   usage: run_all.sh [threads]
T=${1:-4}; cd "$(dirname "$(readlink -f "$0")")"; R=results; exec > >(tee $R/summary.txt) 2>&1
date; grep -m1 "model name" /proc/cpuinfo; python3 -m ziglang version
for f in test_arith test_funs probe_in probe_out t_orbit inner outer; do ./build.sh $f.cpp || exit 1; done
echo "=== 1. arithmetic against Arb"; ./test_arith 3000 > $R/ta.txt; python3 test_arith.py < $R/ta.txt; ./test_funs > $R/tf.txt; python3 test_funs.py < $R/tf.txt
echo "=== 2. formulas"; python3 raw.py; python3 algebra_check.py; python3 check_derivatives.py; python3 check_quotients.py
python3 check_inner.py 300 1e-9 21; python3 check_outer.py 600 1e-9 22; echo "--- inclusion of raw values in enclosures over boxes"; python3 check_inner.py 200 0.004 23; python3 check_inner.py 200 0.012 24; python3 check_outer.py 700 0.004 25; python3 check_outer.py 700 0.02 26
echo "=== 3. orbit against direct integration"; python3 orbit_raw.py
echo "=== 4. proofs"; echo "--- (O)"; ./outer 1 0 1 32 0 0.2 16 $T $R/outer_p0-0.2.log 40 8 2 0 0 0.004 $R/leaves_outer1.txt; ./outer 2 0 1 32 0.2 0.25 20 $T $R/outer_p0.2-0.25.log 40 8 2 0 0 0.002 $R/leaves_outer2.txt
echo "--- (E),(T),(I),(A)"; ./inner 0 1 64 0 0.25 50 $T $R/inner.log 5 0 0 0.0004 $R/leaves_inner.txt
echo "--- the same with other subdivisions / variables"; ./outer 1 0 1 45 0.2 0.25 23 $T $R/outer_x_p0.2-0.25.log 40 7 3; ./outer 2 0 1 37 0.12 0.25 41 $T $R/outer_xi_p0.12-0.25.log 40 5 3; ./inner 0 1 90 0 0.25 70 $T $R/inner_fine.log 5
echo "--- certified margins (O: F and G above the given margins, or positive by the neck criterion; for p<=0.2 without the neck criterion see controls.sh, E)"; ./outer 1 0 1 32 0 0.2 16 $T $R/m1.log 40 8 2 0.2 0.5; ./outer 2 0 1 32 0.2 0.25 20 $T $R/m2.log 40 8 2 0.1 0.1; ./inner 0 1 64 0 0.25 50 $T $R/m3.log 3 0.17 0.35
echo "=== 5. audits of random accepted leaves and discarded boxes with raw values"; python3 audit_outer.py $R/leaves_outer1.txt $R/leaves_outer2.txt; python3 audit_inner.py $R/leaves_inner.txt 1000 | tail -1; python3 check_discard.py $R/inner.log
python3 check_tiling.py | tee $R/tiling.txt
date; echo END
