#!/bin/bash
# runs all referee checks, at most 4 processes at a time, one thread each; logs in ./logs
cd reviews/local_checks_lemma; mkdir -p logs; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
date -u > logs/run_times.txt
job(){ local n=$1; shift; local s=$(date +%s); timeout 110 python3 "$@" > logs/$n.log 2>&1; local r=$?; echo "$n exit=$r seconds=$(( $(date +%s)-s ))" >> logs/run_times.txt; }
export -f job
{ echo l1 l1_identities_symbolic.py; echo l2 l2_revolution.py; for x in a b c d e; do echo l3_$x l3_topology.py $x; done; echo l3b l3b_convergence.py; echo l3d_46 l3d_order.py 4 6; echo l3d_8 l3d_order.py 8; echo l3e_46 l3e_order_boundary_zeros.py 4 6; echo l3e_8 l3e_order_boundary_zeros.py 8; for x in A B C D; do echo l3c_$x l3c_graded.py $x; done
  echo l4 l4_second_variation.py; for i in 0 1 2 3; do echo l5_$i l5_adversarial.py $i; done; for i in 0 1 2 3; do echo l5b_$i l5b_adversarial_box.py $i; done; echo l6 l6_part_d.py; } | xargs -P 4 -L 1 bash -c 'job "$@"' _
date -u >> logs/run_times.txt; cat logs/run_times.txt
