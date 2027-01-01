#!/bin/bash
# at most 4 processes at a time, one thread each
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd "$(dirname "$0")"
run(){ n=$1; shift; timeout 200 python3 "$@" > logs/$n.txt 2>&1; }
( run t1 t1_formulas.py; run t2 t2_operator.py; run t3 t3_steps.py; run t10 t10_extra.py ) &
( run t4 t4_branch.py; run t12 t12_truncation.py; run t13 t13_convergence.py ) &
( run t5 t5_DI.py; run t6 t6_misc.py; run t7 t7_sheets.py 0.3 0.12 0.1005 0.0925 0.0885 0.0855 0.0825; run t8 t8_scan.py 2 3 4 5 6 7 8 9 10 ) &
( run t15 t15_pontryagin.py; run t9 t9_certify.py; run t11 t11_realroots.py; run t14 t14_alt.py 10 11 12 13 14 16 20; run t16 t16_gj_example.py; run t17 t17_largezeros.py; run t18 t18_sigma.py ) &
wait
