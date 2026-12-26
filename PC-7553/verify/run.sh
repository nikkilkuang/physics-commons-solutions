#!/usr/bin/env bash
# Entry point of the verification of proof.md (PC-7553).
# Runs every numerical check behind the numbers of proof.md, prints their outputs, and then check.py, which tests
# each number against a stated tolerance and exits 1 if any test fails.
# Second claim (Gauss-Bonnet gravity, Theorem 9(b), 9(d), Proposition 6): the run's check_gb_*.py and check_bending.py,
# and the audit agent's own checks indep_gb_balance*.py, sym_bending.py (shortened to the parts used here) and sym_7770.py.
#
#   bash verify/run.sh [JOBS]     JOBS = number of checks run at the same time (default 4; one CPU each)
#
# Environment: PYTHON (default python3; needs verify/requirements.txt), OUT (default: verify/out).
# The scripts import their sibling modules, so do not run them with python -I or -P.
# Runtime: about 4.5 min with JOBS=16 on 16 cores (the longest single check, sym_bending, exact sympy, takes about
# 4.5 min).
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
JOBS="${1:-4}"
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1

# name | command (names as in the run's run_all.py where the run had the same job; long jobs first)
# indep_gb_balance*.py balance <N list> <seed> <amp> <cs>: N points per torus direction; seed of the random metric; amp,
# amplitude of its Fourier modes; cs, range of their frequencies in v and u (defaults 3, 0.12, 0.8). The arguments are
# those of the targeted audit's report. PD=4 selects D=6 in indep_gb_balance_D.py.
JOBLIST="check_oncut_l7|check_oncut.py 7 11 18
sym_bending|sym_bending.py
indep_gb_balance_D6_N24|PD=4 indep_gb_balance_D.py balance 24 3 0.3 1.2
indep_gb_balance_D6_N20|PD=4 indep_gb_balance_D.py balance 20 3 0.3 1.2
indep_gb_balance_D6_N16|PD=4 indep_gb_balance_D.py balance 16 3 0.3 1.2
indep_gb_balance_seed3_amp035|indep_gb_balance.py balance 16,20,24,32 3 0.35 1.5
indep_gb_balance_seed9|indep_gb_balance.py balance 16,24,32 9 0.3 1.2
check_oncut_l5|check_oncut.py 5 9 14
check_limit|check_limit.py 7 10 16
check_main_theorem_seed7_N35|check_main_theorem.py 7 35 0.3,-0.2,0.1
check_two_forms_n10|check_two_forms.py 4 10
check_kerr_equilibrium_critical|check_kerr_equilibrium.py critical 12 18
check_main_theorem_1|check_main_theorem.py 1 21
check_flow|check_flow.py 7 10 18 0.5 0.2
check_main_theorem_seed11_N27|check_main_theorem.py 11 27 -0.25,0.15,0.2
check_main_theorem_seed7_N27|check_main_theorem.py 7 27 0.3,-0.2,0.1
check_main_theorem_2|check_main_theorem.py 2 19 0.2,0.1,-0.15
check_main_theorem_3|check_main_theorem.py 2 19
check_main_theorem_seed7_N19|check_main_theorem.py 7 19 0.3,-0.2,0.1
check_two_forms_n14|check_two_forms.py 4 14
check_cone_kerr_l6|check_cone_kerr.py 6 10 16 0.5 0.15
check_cone_kerr_l10|check_cone_kerr.py 10 14 24 0.5 0.15
check_cone_kerr_l14|check_cone_kerr.py 14 18 32 0.5 0.15
check_kerr_equilibrium_hwz|check_kerr_equilibrium.py hwz 16 24
check_main_theorem_form24|check_main_theorem_form24.py 2 21 0.15
check_main_theorem_clock|check_main_theorem_clock.py 2 15
check_main_theorem_balance|check_main_theorem_balance.py 2 21 0.15
check_kerr_equilibrium_local|check_kerr_equilibrium.py local
check_grad_curvature|check_grad_curvature.py
check_variation|check_variation.py
check_graph_formula|check_graph_formula.py
check_gb_balance_D5_2|check_gb_balance.py 5 2 10,14
check_gb_balance_D6_2|check_gb_balance.py 6 2 10,14
check_gb_balance_D5_3a|check_gb_balance.py 5 3 6,8
check_gb_balance_D5_3b|check_gb_balance.py 5 3 10
check_gb_balance_D5_3c|check_gb_balance.py 5 3 12
check_gb_symbol_D5|check_gb_symbol.py 5
check_gb_symbol_D6|check_gb_symbol.py 6
check_gb_symbol_D7|check_gb_symbol.py 7
check_bending|check_bending.py
check_gb_identity_kerr|check_gb_identity.py kerr
check_gb_identity_D4|check_gb_identity.py 4
check_gb_identity_D5|check_gb_identity.py 5
indep_gb_killing|indep_gb_balance.py killing 8
indep_gb_bd|indep_gb_balance.py bd
sym_7770|sym_7770.py"

# order in which the outputs are printed (follows proof.md, Part II, Section 11)
ORDER="check_variation check_graph_formula
check_main_theorem_1 check_main_theorem_2 check_main_theorem_3 check_main_theorem_form24 check_main_theorem_clock check_main_theorem_balance
check_main_theorem_seed7_N19 check_main_theorem_seed7_N27 check_main_theorem_seed7_N35 check_main_theorem_seed11_N27
check_kerr_equilibrium_local check_kerr_equilibrium_critical check_kerr_equilibrium_hwz
check_two_forms_n10 check_two_forms_n14 check_grad_curvature
check_cone_kerr_l6 check_cone_kerr_l10 check_cone_kerr_l14 check_flow check_limit slope_from_limit check_oncut_l5 check_oncut_l7
check_gb_symbol_D5 check_gb_symbol_D6 check_gb_symbol_D7 check_gb_identity_D4 check_gb_identity_D5 check_gb_identity_kerr
check_gb_balance_D5_2 check_gb_balance_D6_2 check_gb_balance_D5_3a check_gb_balance_D5_3b check_gb_balance_D5_3c check_bending
indep_gb_bd indep_gb_killing indep_gb_balance_seed9 indep_gb_balance_seed3_amp035 indep_gb_balance_D6_N16 indep_gb_balance_D6_N20 indep_gb_balance_D6_N24
sym_bending sym_7770"

run_job() {  # name, [VAR=value ...], script and arguments; output and exit code go to $OUT
  local name="$1"; shift
  local envs=()
  while [[ "$1" == *=* ]]; do envs+=("$1"); shift; done
  ( cd "$HERE" && { echo "\$ ${envs[*]+${envs[*]} }python3 $*"; env ${envs[@]+"${envs[@]}"} "$PY" "$@"; } > "$OUT/$name.txt" 2>&1; echo $? > "$OUT/$name.exit" )
}

T0=$(date +%s)
echo "PC-7553 verification: bash verify/run.sh $JOBS"
"$PY" -c "import sys, numpy, sympy, mpmath, jax, jaxlib; print('Python', sys.version.split()[0], '| numpy', numpy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__, '| jax', jax.__version__, '| jaxlib', jaxlib.__version__)"
echo "started $(date -u +%Y-%m-%dT%H:%M:%SZ), $JOBS checks at a time"
echo

n=0
while IFS='|' read -r name cmd; do
  [ -z "$name" ] && continue
  run_job "$name" $cmd &
  n=$((n + 1))
  if [ "$n" -ge "$JOBS" ]; then wait -n; n=$((n - 1)); fi
done <<< "$JOBLIST"
wait
run_job slope_from_limit slope_from_limit.py "$OUT/check_limit.txt"
sed -i "1s|.*|\$ python3 slope_from_limit.py check_limit.txt|" "$OUT/slope_from_limit.txt"

for name in $ORDER; do
  echo "==================== $name (exit code $(cat "$OUT/$name.exit" 2>/dev/null || echo missing))"
  cat "$OUT/$name.txt" 2>/dev/null
  echo
done

echo "==================== tests of the numbers (check.py)"
"$PY" "$HERE/check.py" "$OUT"
status=$?
echo
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ), wall clock $(( $(date +%s) - T0 )) s, exit code $status"
exit $status
