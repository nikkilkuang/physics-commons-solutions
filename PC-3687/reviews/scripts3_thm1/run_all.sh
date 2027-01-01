#!/bin/bash
# Referee's tests for Theorem 1(c),(d).  Every command runs in about a minute or less; at most 5 at a time, one thread each.
cd "$(dirname "$0")"; export OMP_NUM_THREADS=1
r() { out=$1; shift; timeout 115 python3 "$@" > "$out" 2>&1; echo "exit $?" >> "$out"; }
r out_t01.txt t01_eval.py & r out_t02.txt t02_step1.py 1 & r out_t03.txt t03_branch.py & r out_t04a.txt t04_follow.py 7 8 9 10 12 & r out_t04b.txt t04_follow.py 13 14 16 18 & wait
r out_t05d.txt t05_sheets.py d & r out_t05c.txt t05_sheets.py c & r out_t07.txt t07_gj72.py & r out_t08.txt t08_asym.py & r out_t09.txt t09_pole.py & wait
r out_t10.txt t10_gj72_interval.py & r out_t11.txt t11_gap.py & r out_t12.txt t12_boundary.py & r out_t13.txt t13_lemma2.py & r out_t14.txt t14_certify.py & wait
r out_t15.txt t15_e3.py 1 & r out_t16.txt t16_small_r.py & r out_t17.txt t17_from_D.py & r out_t18.txt t18_gj71.py & r out_fast.txt fast.py & wait
r out_t19.txt t19_k6.py & r out_t20.txt t20_b1.py & wait
