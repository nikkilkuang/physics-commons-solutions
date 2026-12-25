#!/usr/bin/env bash
# Checks the claimed results of ../proof.md (PC-15036). Scripts and data are a subset of the autonomous run's code; commands as in its reproduce.sh.
#   usage: bash run.sh [quick|full|<target>]     default: quick
#   quick: no FORM, about 4 min on 4 cores. Prints the table of proof.md Sec. 0 (formula (7)), the closed-form limits of the near zone, alpha, A and the
#          sum rule of the outer region, the translation to beta, k_2 and delta_2, the operator identity I + II = 0 at d = 3, the Pauli-Villars step for
#          graviton and photon, the de Sitter test, the strict-D=4 partial-wave totals (also with all large-J coefficients fitted, by the separately
#          written code of an internal review), the order of the first running of the lowest partial waves, the ln R of other states without a tide
#          and the remaining arithmetic of proof.md (checks/derived_numbers.py). Its output is ../check_output.txt.
#   full:  every target below, in this order; regenerates ../data (loop data, closed forms, de Sitter loops, partial-wave runs) and needs FORM 5.
#          Run times of the targets: ../README.md. About 7 h on 6 cores (sum of the agent's times); 1.7 h on 32 cores with up to six targets at a time.
#   targets: loops sharpen closed independent checks operators tidefree desitter partialwaves_full partialwaves partialwaves_subst partialwaves_det partialwaves_reg2 pv table
# Needs: Python 3.12 with requirements.txt, a C compiler (cc, or the PyPI package ziglang); for full also FORM 5 (in PATH or env FORMBIN).
# The interpreter is $PYTHON (default python3). Scratch files: $LOVEWORK (default: lovework in the system temporary directory).
set -euo pipefail
cd "$(dirname "$0")/code"
PY=${PYTHON:-python3}
P=1/1000000
quick() {
  $PY assemble.py; cd checks; for f in closed_form_check stationary_engine partial_waves; do echo "== $f"; $PY $f.py; done
  echo "== graviton_operators"; $PY graviton_operators.py 3 E; echo "== pv_local"; for t in E B; do for s in 2 1; do OMP_NUM_THREADS=1 $PY pv_local.py $t $s; done; done
  for f in run_sds sds_operators; do echo "== de_sitter/$f"; $PY de_sitter/$f.py; done; echo "== partial_waves/pwsum"; $PY ../partial_waves/pwsum.py
  echo "== matter_running/lowest_wave"; (cd matter_running; $PY lowest_wave.py); echo "== state_log0"; $PY state_log0.py
  echo "== internal_review/partial_waves/sums_rational"; (cd internal_review/partial_waves; $PY sums_rational.py); echo "== derived_numbers"; $PY derived_numbers.py; cd ..
}
loops() {   # near zone, temporal gauge: all fields, eps=+-1e-6, two gauges
  for s in 0 1 3 2; do $PY driver.py $s $P 0; $PY driver.py $s $P 1; $PY driver.py $s -$P 0; $PY driver.py $s -$P -3/2; done | grep RESULT
  for s in 0 1 3 2; do $PY mag_driver.py $s $P 0,0,0; $PY mag_driver.py $s $P 1/3,1/5,-1/2; $PY mag_driver.py $s -$P 0,0,0; $PY mag_driver.py $s -$P 1/3,1/5,-1/2; done | grep RESULT
  for e in $P -$P; do for g in 0 2; do $PY spinor.py E $e $g; done; for g in 0,0,0 1,2,3; do $PY spinor.py B $e $g; done; done
}
sharpen() { $PY sharpen.py; }          # the limits at eps = +-1e-15
closed() { $PY closed_form.py 6 EB 0,12,1,3,2; $PY checks/closed_form_check.py; }     # near-zone coefficients as exact functions of d
independent() { $PY checks/independent_words.py 3 E 0 1 6; $PY checks/independent_words.py 3 B 0,0,0 1 6; }     # graviton integrands against explicit components (FORM only for the comparison)
checks() {   # reduction of the integrals, chat_E, alpha, Ricci flatness of the background
  $PY test_integrals.py 1; $PY gb.py; $PY gb_mag.py
  cd checks; echo "== bundle_traces"; $PY bundle_traces.py; echo "== ricci_flat"; $PY ricci_flat.py E 1; $PY ricci_flat.py B 1/3,1/5,-1/2; cd ..
}
operators() {   # graviton, removable worldline operators: I+II = 0 for every d, exact (needs FORM); the last call of the first line is a second gauge for the electric tide
  for t in E B 0; do $PY checks/operators_all_d.py scan $t 6; done; $PY checks/operators_all_d.py B 1/5 3,1499999/500000; $PY checks/operators_all_d.py E 1/3,-1/3 1499999/500000
  $PY checks/graviton_operators.py 3 B; $PY checks/graviton_operators.py 5 E 0 R; $PY checks/graviton_operators.py 5 E 0 V     # the same without FORM at d = 3 (B) and d = 5 (E; 13 min)
}
tidefree() { $PY checks/tide_free.py; }     # graviton loop without a tide: dimensional regularisation against Regge-Wheeler/Zerilli partial waves in D=4 (needs FORM)
desitter() { $PY checks/de_sitter/sds_loops.py $P 6; $PY checks/de_sitter/sds_loops.py 1/1000000000000 6; $PY checks/de_sitter/run_sds.py; $PY checks/de_sitter/sds_operators.py; }     # needs FORM
partialwaves() {   # graviton in strict D=4 with the tide itself: tests of the operators and of the boundary conditions at r = 0, J <= 5 on the exact background, totals. No FORM
  cd partial_waves; $PY pwbackground.py; for t in E B; do $PY pwtest.py maps $t; $PY pwtest.py bc $t; PREC=1500 $PY pwlow.py $t 6 40 100 56 ../../data/partial_waves/low_$t.json 6 -,5; $PY pwtest.py invariance $t; $PY pwchoices.py $t; done; $PY pwtest.py need; $PY pwtest.py tidefree; $PY pwsum.py; cd ..
}
partialwaves_subst() {   # the modes inserted into the field equations, written in Cartesian components with separate code (item 9): exact background, J = 0..6 ; regulated background, both regulators, J = 6
  cd partial_waves; export OMP_NUM_THREADS=1; for t in E B; do for J in 6 2 3 1 0 4 5; do for k in 2 1 0; do echo $t $J $k; done; done; done | xargs -P 6 -L 1 $PY pwsubst.py
  for x in 1,0 1,1; do for t in E B; do for k in 2 1 0; do echo $t 6 $k 1/7; done; done | REGAB=$x xargs -P 6 -L 1 $PY pwsubst.py; done; unset OMP_NUM_THREADS; cd ..
}
pwruns() {   # regulated runs for scalar, vector, tensor, both tides, both signs of delta ; $1 = regulator (REGAB), $2 = suffix of the data files
  cd partial_waves; local x t s reg=$1 suf=$2; for t in E B; do for x in "s0 0 0" "v1 1 1" "g2 2 0"; do set -- $x; for s in "p " "m -"; do REGAB=$reg PREC=2600 $PY pwreg.py $t $2 $3 ${s:2}1/100000000 0 16 80 200 90 ../../data/partial_waves/$1_${t}_${s:0:1}$suf.json 6; done; done; done; if [ -f ../../data/partial_waves/low_E.json ] && [ -f ../../data/partial_waves/low_B.json ]; then $PY pwsum.py; fi; cd ..
}
partialwaves_det() {   # the determinants evaluated from the modes a second time with separate code (item 10): J = 0..6, vector and tensor, both tides ; test of the boundary conditions at r = 0 (item 11)
  cd partial_waves; export OMP_NUM_THREADS=1; for t in E B; do echo $t 0-5 12 4 40 100 42; echo $t 6 12 4; done | xargs -P 2 -L 1 $PY pwdetcheck.py; printf 'E\nB\n' | xargs -P 2 -L 1 $PY pwbccheck.py; unset OMP_NUM_THREADS; cd ..
}
partialwaves_full() { pwruns 1,0 ""; }        # the regulated runs (J = 0..16) that partialwaves reads from ../data/partial_waves ; the totals only if low_E/B.json exist (they are printed at the end of partialwaves)
partialwaves_reg2() {   # tests at r -> infinity: second regulator (files *_r11.json) ; vector with -box - Ric in place of -box + Ric (files *_rho.json)
  cd partial_waves; PREC=2600 $PY pwreg.py E 1 -1 1/100000000 0 16 80 200 90 ../../data/partial_waves/v1_E_p_rho.json 6; PREC=2600 $PY pwreg.py E 1 -1 -1/100000000 0 16 80 200 90 ../../data/partial_waves/v1_E_m_rho.json 6; cd ..; pwruns 1,1 _r11
}
pv() { for t in E B; do for s in 0 1/2 1 2; do OMP_NUM_THREADS=1 $PY checks/pv_local.py $t $s; done; done; }     # Pauli-Villars test, spins 0, 1/2, 1, 2
table() { $PY assemble.py; }
T=${1:-quick}
case "$T" in
  quick|loops|sharpen|closed|independent|checks|operators|tidefree|desitter|partialwaves|partialwaves_subst|partialwaves_det|partialwaves_full|partialwaves_reg2|pv|table) $T;;
  full) for t in loops sharpen closed independent checks operators tidefree desitter partialwaves_full partialwaves partialwaves_subst partialwaves_det partialwaves_reg2 pv table; do echo "##### $t"; (cd .. && bash run.sh $t); done;;
  *) sed -n 2,14p "$0"; exit 1;;
esac
