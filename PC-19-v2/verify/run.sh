#!/bin/bash
# Reruns the checks of this package, from this folder: bash verify/run.sh        (about 8 minutes; "bash verify/run.sh full": see step 5)
# Needs Python 3.12 as python3 with the packages of requirements.txt.
# Step 1: the run's 13 exact computer-algebra checks behind the proofs (code/run_checks.sh, 4 processes; logs in data/logs/).
# Step 2: a re-check of identity (3.10) of Theorem 5 written by our deep review, a separate AI agent (review/indep_3_10.py).
# Step 3: the run's floating-point tests that Part II quotes (not used in any proof).
# Step 4: the commands behind the tables of Part III that are kept (tests of 4.2, R1, R3, R4, R16): floating-point evidence only.
# Step 5, only with "full": the long recomputations of the first row of R3 (wedge_table.py, about 35 minutes) and of the
#   R4 table (necklace_table.py; q = 3, 4, 5 at levels 0, 1 and q = 6 at levels 1, 2, as the run ran them).
#   These two programs write their states into data/, as in the run.
# The programs in code/ are the run's files. The only change: absolute paths of the run's container (its folders solution/
# and scratch/) are replaced by ../ and ../scratch/, since the programs run in code/. Logs of steps 2-5 go to out/.
# Exit status 0 only if every command exits with status 0, step 1 ends with ALL CHECKS OK and step 2 with INDEPENDENT CHECK OK.
cd "$(dirname "$0")" || exit 2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
mkdir -p out
fail=0
run() { local name=$1; shift; local s=$(date +%s); (cd code && "$@") > "out/$name.txt" 2>&1; local r=$?
        echo "$name: exit status $r ($(( $(date +%s) - s )) s)"; [ "$r" -eq 0 ] || fail=1; }
echo "== environment"
python3 -c "import platform, numpy, scipy, sympy, mpmath; print('Python', platform.python_version(), '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__)"
echo
echo "== step 1: bash code/run_checks.sh (13 exact checks)"
t0=$(date +%s)
(cd code && bash run_checks.sh) > out/run_checks.txt 2>&1; s1=$?
cat out/run_checks.txt; echo "(step 1: exit status $s1, $(( $(date +%s) - t0 )) s)"
[ "$s1" -eq 0 ] && tail -n 1 out/run_checks.txt | grep -qx "ALL CHECKS OK" || fail=1
echo
echo "== step 2: separate re-check of (3.10)"
run indep_3_10 python3 ../review/indep_3_10.py
tail -n 1 out/indep_3_10.txt | grep -q "^INDEPENDENT CHECK OK" || fail=1
echo
echo "== step 3: floating-point tests quoted in Part II"
run num_minprinciple   python3 num_minprinciple.py
run num_volume         python3 num_volume.py
run check_uniform_num  python3 check_uniform_num.py
run check_ring_num     python3 check_ring_num.py
echo
echo "== step 4: commands behind the kept tables of Part III"
run T42_ode_family           python3 ode_family.py -0.1795 -0.4322 -0.8822 -1.4457
run T42_wedge_fast_test      python3 wedge_fast.py test ../data/wedge_unequal
run R1_modes_M_scan          python3 modes_M.py scan
run R3_wedge_unequal_table   python3 wedge_unequal_table.py
run R3_second_branch_again   python3 wedge_fast.py unequal ../data/wedge_unequal ../out/R3_second_branch_again.json ../data/wedge_unequal/equal_-2.700.pkl 0.2 0.4 0.7 1.0 1.4
run R3_third_branch_table    python3 wedge_third.py table
run R3_lcf_unequal_M4        python3 lcf_unequal.py 4
run R4_verify_full_q3        python3 verify_full.py ../data/necklace_q3_lev1_min.pkl
run R16_table                python3 wedge_sheet.py table '../data/wedge_sheets/*.json'
run R16_table_gap            python3 wedge_sheet.py table '../data/wedge_sheets/gap/*.json'
run R16_table_deep           python3 wedge_sheet.py table '../data/wedge_sheets/deep/*.json'
run R16_table_fine           python3 wedge_sheet.py table '../data/wedge_sheets/fine/*.json'
run R16_one_curve_again      python3 wedge_sheet.py line 1 -2.1 1 240 ../out/R16_one_curve_again.json
run R16_ode                  python3 wedge_sheet.py ode
if [ "$1" = "full" ]; then
  echo
  echo "== step 5 (full): long recomputations"
  run R3_wedge_table_lev1    python3 wedge_table.py ../out/R3_wedge_table_lev1.json 1
  for q in 3 4 5; do run R4_necklace_table_q$q python3 necklace_table.py $q ../out/R4_necklace_table_q$q.json; done
  run R4_necklace_table_q6     python3 necklace_table.py 6 ../out/R4_necklace_table_q6.json 1,2
fi
echo
echo "== logs of step 1 (data/logs/)"
for f in data/logs/check_*.txt; do echo; echo "---- $f"; cat "$f"; done
echo
echo "== logs of steps 2-5 (out/)"
for f in out/*.txt; do [ "$f" = out/run_checks.txt ] && continue; echo; echo "---- $f"; cat "$f"; done
echo
if [ "$fail" -eq 0 ]; then echo "ALL COMMANDS ENDED AS EXPECTED"; else echo "SOME COMMAND FAILED"; exit 1; fi
