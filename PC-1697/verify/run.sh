#!/bin/bash
# Reruns the checks behind the claimed results of proof.md (Theorems 8, 9 and 10 of Part II), from this folder:
#   bash verify/run.sh          quick mode, about 15 minutes with JOBS=6 (6 cores)
#   bash verify/run.sh full     also proves all 551 certified intervals of Theorem 8 again (about 20 CPU hours)
# Needs Python 3.12 as python3, with the packages of requirements.txt (python-flint supplies the ball arithmetic).
# code/ and data/ are unchanged copies of the run's files in solution/code/ and solution/data/ (list: proof.md, Part I, I.6).
# Each program prints its results; run.sh saves every output in out/ (created empty) and prints it. check.py then checks
# the outputs against the statements of proof.md, and the intervals proved again against the run's certificates in data/.
# JOBS programs run at a time (default 6), each with one BLAS thread; cap_recheck.py and cap_det.py use JOBS processes.
# Exit status 0 only if every program succeeds and every check of check.py passes.
MODE=${1:-quick}; JOBS=${JOBS:-6}
cd "$(dirname "$0")" || exit 2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
rm -rf out && mkdir out || exit 2
echo "== environment"
python3 -c "import platform, numpy, scipy, sympy, mpmath, flint; print('Python', platform.python_version(), '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__, '| python-flint', flint.__version__)"
echo "mode $MODE, JOBS=$JOBS"
FAILED=0
run() {   # reads lines "name: command"; runs P of them at a time inside code/; prints each output in order; output in out/<name>.txt
  local P=$1 d n=0 c f; d=$(mktemp -d)
  while IFS= read -r c; do [ -n "${c// /}" ] && { n=$((n+1)); printf '%s\n' "$c" > "$d/$(printf %03d $n)"; }; done
  ls "$d" | xargs -P "$P" -I{} bash -c 'l=$(cat "$0/{}"); nm=${l%%:*}; cmd=${l#*: }; cd code && s=$(date +%s); bash -c "$cmd" > "../out/$nm.txt" 2>&1 || touch "$0/{}.fail"; echo "($(( $(date +%s)-s )) s)" > "$0/{}.time"' "$d"
  for f in "$d"/???; do l=$(cat "$f"); nm=${l%%:*}; echo "\$ ${l#*: }"; cat "out/$nm.txt"; cat "$f.time"; [ -e "$f.fail" ] && { echo "FAILED: $nm"; FAILED=1; }; echo; done
  rm -rf "$d"
}
echo; echo "== stage 1: algebra, coverage, independent integrations, tests of the verifier, Theorems 9 and 10"
run "$JOBS" <<'Q'
cover_q1.5: python3 cap_cover.py 3/2 .6774 ../data/cap_q1.5_finite.json ../data/cap_q1.5_large.json
cover_q1.6: python3 cap_cover.py 8/5 .677 ../data/cap_q1.6_finite.json ../data/cap_q1.6_large.json
cover_q2: python3 cap_cover.py 2 .65 ../data/cap_q2_finite.json ../data/cap_q2_large.json
cover_q2.4: python3 cap_cover.py 12/5 .6 ../data/cap_q2.4_finite.json ../data/cap_q2.4_large.json
derive: python3 cap_derive.py
sys: python3 cap_sys.py
identities: python3 cap_identities.py
tm: python3 cap_tm.py
pointcharge: python3 pointcharge_check.py
check_q1.5: python3 cap_check.py 3/2 ../data/cap_q1.5_finite.json
check_q1.6: python3 cap_check.py 8/5 ../data/cap_q1.6_finite.json
check_q2: python3 cap_check.py 2 ../data/cap_q2_finite.json
check_q2.4: python3 cap_check.py 12/5 ../data/cap_q2.4_finite.json
destroy: python3 cap_destroy.py
test_finite: python3 cap_test.py finite q=8/5 a=2 ah=.05 n=2
test_large: python3 cap_test.py large q=3/2 cell=70,73 n=2 x1=.96 xM=36 r=1e-10
si_identities: python3 scale_invariant_identities.py
si_onset: python3 scale_invariant_onset.py
si_horizon: python3 scale_invariant_horizon.py
horizon_bound: python3 horizon_bound.py
Q
echo "== stage 2: Theorem 8, 38 of the 551 certified intervals proved again from the stored centre data"
echo "   (for each charge: first and last interval, largest |F-r xi|/r and largest curvature bound, first and last"
echo "    large-amplitude interval, and three intervals drawn at random with seed 1697; indices as in cap_recheck.py)"
run 1 <<Q
recheck_q1.5: python3 cap_recheck.py q=3/2 n=$JOBS only=0,13,25,96,125,162,163,164,176,177 out=../out/recheck_q1.5.json ../data/cap_q1.5_finite.json ../data/cap_q1.5_large.json
recheck_q1.6: python3 cap_recheck.py q=8/5 n=$JOBS only=0,15,17,19,36,51,123,124,135 out=../out/recheck_q1.6.json ../data/cap_q1.6_finite.json ../data/cap_q1.6_large.json
recheck_q2: python3 cap_recheck.py q=2 n=$JOBS only=0,10,19,20,21,36,106,107,114,118 out=../out/recheck_q2.json ../data/cap_q2_finite.json ../data/cap_q2_large.json
recheck_q2.4: python3 cap_recheck.py q=12/5 n=$JOBS only=0,16,26,43,68,103,104,110,117 out=../out/recheck_q2.4.json ../data/cap_q2.4_finite.json ../data/cap_q2.4_large.json
det: python3 cap_det.py n=$JOBS
Q
if [ "$MODE" = full ]; then
  echo "== full mode: all 551 intervals of Theorem 8 proved again (about 20 CPU hours)"
  run 1 <<Q
full_q1.5: python3 cap_recheck.py q=3/2 n=$JOBS out=../out/full_q1.5.json ../data/cap_q1.5_finite.json ../data/cap_q1.5_large.json
full_q1.6: python3 cap_recheck.py q=8/5 n=$JOBS out=../out/full_q1.6.json ../data/cap_q1.6_finite.json ../data/cap_q1.6_large.json
full_q2: python3 cap_recheck.py q=2 n=$JOBS out=../out/full_q2.json ../data/cap_q2_finite.json ../data/cap_q2_large.json
full_q2.4: python3 cap_recheck.py q=12/5 n=$JOBS out=../out/full_q2.4.json ../data/cap_q2.4_finite.json ../data/cap_q2.4_large.json
Q
fi
echo "== checks of the outputs (check.py)"
python3 check.py "$MODE"; CHK=$?
echo
if [ "$FAILED" -eq 0 ] && [ "$CHK" -eq 0 ]; then echo "ALL CHECKS PASSED ($MODE mode)"; else echo "SOME CHECKS FAILED"; exit 1; fi
