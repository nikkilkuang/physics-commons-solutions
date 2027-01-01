#!/bin/sh
# every script alone, at most 6 processes, OMP_NUM_THREADS=1; output in out/
cd "$(dirname "$0")" || exit 1
export OMP_NUM_THREADS=1
run() { n=$1; shift; s=$(date +%s); timeout 170 python3 "$@" > "out/$n.txt" 2>&1; c=$?; echo "exit code $c, wall time $(( $(date +%s) - s )) s" >> "out/$n.txt"; }
run t0 t0_validate.py
run t1 t1_pf.py
run t2 t2_ec_uniform.py
run t3 t3_dichotomy.py
run t4 t4_collision.py
run t5 t5_largeT.py
run t6 t6_misc.py
run t7a t7_monodromy_repair.py a
run t7b t7_monodromy_repair.py b
run t7c t7_monodromy_repair.py c
run t8a t8_inputs_pie.py a
run t8b t8_inputs_pie.py b
run t9 t9_edge.py
run t10 t10_slit.py
