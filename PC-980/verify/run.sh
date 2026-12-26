#!/usr/bin/env bash
# Entry point of the checks for PC-980.   Usage:  bash run.sh [quick|full]      (default: quick)
#   Python: the interpreter named by $PYTHON, else `python` on PATH, with the packages of requirements.txt.
#   quick (about 4 minutes on one core per program):
#     A. eight programs of the solver run on the critical path of (R15), with their helper modules, unchanged;
#        their outputs are compared with the run's own stored transcript (expected/);
#     B. independent checks written by a separate review agent (Claude, not the solver): the algebraic identities
#        of sections 1-3, and the real Green kernel test of (R3) at azimuths m = 2 and 8.
#     C. a targeted numerical test of (R3) written by a separate audit agent (Claude, same model family; not the solver),
#        at azimuths m = 1, 2, 4, 8 ($NPROC processes, default 4); its summary is compared with expected/audit_r3_quick.txt.
#   full: quick, plus the Green kernel test at m = 32 and m = 64 (the m = 32 and 64 steps use 4 processes), and test C at
#        all 1290 cases of the audit (m = 1 to 256 and retrograde m = -1 to -128); the summaries are compared with
#        expected/green_sweep_full.txt and expected/audit_r3_full.txt.  Runtime: 892 s with 16 cores and NPROC=12;
#        test C needs about 2600 CPU-seconds, so expect about 25 minutes with 4 cores.
#     D. (revision 1) the symbolic and numerical checks of Appendix A of proof.md, written by a further review agent
#        (Claude, same model family; not the solver): identities, constants and examples (about one minute).
#   The tests in B and C are numerical evidence; they are not part of the proof. Nor are the checks in D.
# Outputs go to ./out (recreated). Exit status 0 and the last line "ALL CHECKS PASSED" only if every check passed.
set -u
cd "$(dirname "$0")"
PY=${PYTHON:-python}
MODE=${1:-quick}
case "$MODE" in quick|full) ;; *) echo "usage: bash run.sh [quick|full]"; exit 2;; esac
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
rm -rf out; mkdir out
fail=0
T0=$(date +%s)
echo "PC-980 checks, mode $MODE, started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
"$PY" -c "import sys, numpy, scipy, sympy, mpmath, numba; print('Python', sys.version.split()[0], '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__, '| numba', numba.__version__)" || fail=1

step() {   # step NAME DIR ARGS...   runs python in DIR, prints and saves the output
  local name=$1 dir=$2; shift 2
  local s=$(date +%s)
  (cd "$dir" && "$PY" -B "$@") > "out/$name.txt" 2> "out/$name.err"
  local rc=$?
  echo
  echo "=== $name: exit $rc, $(( $(date +%s) - s )) s"
  cat "out/$name.txt"
  if [ $rc -ne 0 ]; then fail=1; echo "--- stderr:"; tail -20 "out/$name.err"; fi
}

echo; echo "##### A. Programs of the solver run (unchanged), outputs compared with the run's transcript"
RUN="check_superradiance verify_paired_inverse verify_real_axis_proof verify_uniform_complex_arc verify_all_mode_laplace verify_real_outer_weights verify_threshold_subspaces verify_gauss_correction"
for p in $RUN; do step "$p" . "$p.py"; done
step verify_real_axis_proof_radiation . verify_real_axis_proof.py --radiation
echo; echo "=== comparison with the stored transcript (expected/)"
"$PY" -B compare_outputs.py out $RUN verify_real_axis_proof_radiation || fail=1

echo; echo "##### B. Independent checks by a separate review agent (Claude, not the solver)"
step check_identities independent check_identities.py
"$PY" -B independent/check_identities_expect.py out/check_identities.txt || fail=1
step green_sweep_m2_m8 independent green_sweep.py '[2, 8]'
SW="out/green_sweep_m2_m8.txt"
if [ "$MODE" = full ]; then
  step green_sweep_m32 independent green_sweep.py '[32]'
  step green_sweep_m64 independent green_sweep2.py '[64]'
  SW="$SW out/green_sweep_m32.txt out/green_sweep_m64.txt"
fi
echo; echo "=== summary of the real Green kernel test (|K| = largest kernel modulus for y, y' in [-1, 1]; B = max(|m|, |alpha|, sqrt|lambda|, 1))"
"$PY" -B independent/summarize_sweep.py $SW > out/green_sweep_$MODE.txt || fail=1
cat out/green_sweep_$MODE.txt
"$PY" -B compare_outputs.py out green_sweep_$MODE || fail=1

echo; echo "##### C. Targeted test of (R3) by a separate audit agent (Claude, same model family; not the solver). A test, not part of the proof"
NP=${NPROC:-4}
ML=1,2,4,8; AJ="out/audit_r3_main.jsonl"; FL=""
[ "$MODE" = full ] && ML=1,2,4,8,16,32,64,128,256
step audit_r3_sweep audit_r3 sweep_r3.py $ML ../out/audit_r3_main.jsonl 0.035 $NP
if [ "$MODE" = full ]; then
  step audit_r3_retro audit_r3 sweep_retro.py ../out/audit_r3_retro.jsonl
  AJ="$AJ out/audit_r3_retro.jsonl"; FL="--full"
fi
echo; echo "=== summary of the (R3) test (R = sup |K|/(B w w') on the computed core inside [a0,b0]^2, B = 1 + l + alpha)"
"$PY" -B audit_r3/summarize_r3.py $FL $AJ > out/audit_r3_$MODE.txt || fail=1
cat out/audit_r3_$MODE.txt
"$PY" -B compare_outputs.py out audit_r3_$MODE || fail=1

echo; echo "##### D. Checks of Appendix A of proof.md (revision 1), by a further review agent (Claude, same model family; not the solver). Not part of the proof"
step appendix_a appendix_a check_appendix_a.py

echo
echo "total time $(( $(date +%s) - T0 )) s"
if [ $fail -eq 0 ]; then echo "ALL CHECKS PASSED"; else echo "SOME CHECKS FAILED"; exit 1; fi
