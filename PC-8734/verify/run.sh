#!/bin/bash
# Reruns the run's numerical tests of the claimed results (Section 2 of the run's write-up), from this folder:
#   bash verify/run.sh          quick mode, under 2 minutes with JOBS=6
#   bash verify/run.sh full     adds the two largest interacting rings and the test of rule (R3) in the Potts chain
#                               (72 sites, matrix-product states; about 50 more minutes with JOBS=6)
# Needs Python 3.12 as python3, with the packages of requirements.txt.
# code/ holds the run's programs from its solution/code/ (on 18 lines of 9 programs spaces were put around the matrix-product
# operator @, which leaves the Python syntax tree unchanged; see the README). They write their results to data/
# (created empty here). compare.py then compares every result with the run's stored file in expected/.
# JOBS commands run at a time (default 4), each with one BLAS thread. Exit status 0 only if every command succeeds and
# every compared file agrees within the tolerance printed by compare.py.
MODE=${1:-quick}; JOBS=${JOBS:-4}
cd "$(dirname "$0")" || exit 2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
rm -rf data && mkdir data || exit 2
echo "== environment"
python3 -c "import platform, numpy, scipy, sympy, mpmath; print('Python', platform.python_version(), '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__)"
echo "mode $MODE, JOBS=$JOBS"
FAILED=0
run() {   # reads one command per line; runs JOBS at a time inside code/; prints each output in order
  local d n=0 c f; d=$(mktemp -d)
  while IFS= read -r c; do c="${c%%#*}"; [ -n "${c// /}" ] && { n=$((n+1)); printf '%s\n' "$c" > "$d/$(printf %03d $n)"; }; done
  ls "$d" | grep -v '\.' | xargs -P "$JOBS" -I{} bash -c 'cd code && s=$(date +%s); bash "$0/{}" > "$0/{}.out" 2>&1 || touch "$0/{}.fail"; echo "($(( $(date +%s)-s )) s)" >> "$0/{}.out"' "$d"
  for f in "$d"/???; do echo "\$ $(cat "$f")"; cat "$f.out"; [ -e "$f.fail" ] && { echo "FAILED: $(cat "$f")"; FAILED=1; }; echo; done
  rm -rf "$d"
}
echo; echo "== stage 1"
run <<'Q'
python3 check_theorem2_slit.py                                   # Theorem 2 end to end: free fermions, a literal slit, n = 1, 2, 3
python3 check_fold.py inequality                                 # Lemma 1 on the lattice (also with 700 digits); constant of Step 6
python3 check_fold.py bounds 400 20 10 && python3 check_fold.py bounds 800 20 10   # the bounds of Steps 3-6 on S_2, S_3
python3 check_fold.py late 400 10 && python3 check_fold.py old 400 10              # growth of (2.15b) with t_w; the term of (2.15)
python3 check_fold_xxz.py 0.5                                    # Lemma 1 in interacting XXZ rings, exact density matrices
python3 check_fold_xxz.py 1
python3 check_rings.py xxz 20 .5 .5                              # Theorem 2 in an interacting XXZ ring, exact evolution
python3 check_rings.py potts 12 .242                             # the same for the three-state Potts ring
python3 check_maps.py && python3 check_pulse.py && python3 check_cross_ratio.py   # conformal maps; Appendix D.5; (2.11)-(2.13)
python3 check_mixed_strip.py 200 10 420 && python3 check_mixed_strip.py 400 20 820   # constants used by check_single_states.py
python3 check_explicit_states.py ring 400 20 1 && python3 check_explicit_states.py reversed 400 20 1 && python3 check_explicit_states.py halves 400 20 1   # Theorem 2 at t_w = 0; Proposition 1
python3 check_slits.py two 400 40 4                              # Theorem 3 with literal slits, nothing fitted
python3 check_slits.py rule                                      # the last sentence of rule (R3), free fermions
python3 check_joined.py 400 20 20 line && python3 check_joined.py 400 20 20 20   # Theorem 3 with smooth joints; Remark (iv) of Section 2.4
python3 check_orbifold.py                                        # Remark (vi) of Section 2.3: boundary conditions of symmetric orbifolds
python3 check_upper.py                                           # (2.5a), free fermions
python3 check_upper.py potts 8 10 12                             # (2.5a): small blocks of Potts rings on finer lattices at fixed L/beta
python3 check_step6.py                                           # Step 6 for the ring of two joined intervals (Remark (iv) of Section 2.4)
python3 check_segment.py 400 20 3 1                              # Theorem 1(c), (2.4)
Q
echo "== stage 2 (uses files of stage 1)"
run <<'Q'
python3 check_single_states.py 200 10 3 1 && python3 check_single_states.py 400 20 4 2   # Theorem 1(a), (b) for energy eigenstates
python3 check_upper.py rings                                     # (2.5a) on the interacting rings of stage 1
Q
if [ "$MODE" = full ]; then
  echo "== full mode"
  run <<'Q'
python3 check_rings.py xxz 24 .5 .5                              # largest XXZ ring (about 8 min)
python3 check_rings.py potts 14 .242                             # largest Potts ring (about 4 min)
python3 check_rule_potts.py ground                               # rule (R3) in the Potts chain, 72 sites: ground state, then slits and smooth joints (5 to 25 min each)
python3 check_rule_potts.py slit 1
python3 check_rule_potts.py slit 2
python3 check_rule_potts.py slit 4
python3 check_rule_potts.py smooth 2
python3 check_rule_potts.py smooth 4
python3 check_rule_potts.py smooth 8
python3 check_rule_potts.py smooth 16
Q
  run <<'Q'
python3 check_rule_potts.py show
Q
fi
echo "== comparison with the run's stored results (expected/)"
python3 compare.py "$MODE"; CMP=$?
echo
if [ "$FAILED" -eq 0 ] && [ "$CMP" -eq 0 ]; then echo "ALL CHECKS ENDED AS EXPECTED ($MODE mode)"; else echo "SOME CHECKS FAILED"; exit 1; fi
