#!/bin/bash
# reruns the referee's scripts one after the other (t12 needs ~150 s, all others <= ~75 s, at most 6 processes); logs in ./logs
cd "$(dirname "$0")"
for f in t01_core_check t02_eq51 t03c_branch_huge_n t04_exact_branch t05_regular_at_0 t06_MIII t07_eq61_62 t07b t08a_f0_table t08b_monodromy t08c t09_crit_MII t10_NR t10b t11_table t12_remark61 t13_literal67 t14_pie_sample t15_checks t16_principal_sheet t17_sec6_step1 t17b; do
  python3 -W ignore $f.py > logs/$f.log 2>&1 || echo "FAILED $f"
done
