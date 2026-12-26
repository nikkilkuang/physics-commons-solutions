#!/bin/bash
# Entry point of the computer-assisted part of proof.md (Theorems 1-6, 9, 10, Corollaries 7, 8).
# Needs Python 3.12 with requirements.txt as "python3" on PATH.  Nothing is read from outside this directory except
# the small Newton starting guess start_40_72.npz shipped here; everything else is recomputed into OUT.
#
#   bash run.sh quick [OUT]   about 1.7 h on 8 cores (steps use up to 6 processes).  Checked during preparation.
#        1. computer algebra: verify_einstein.py, verify_ends.py, verify_final_mass.py (seconds);
#        2. run_pipeline.sh: background.py (non-rigorous Newton iteration for the critical solution, 45 min), then
#           the certified facts F1-F7 and F22 and the growing mode (eigenmode.py);
#        3. the first steps of run_fate_data.sh: the stage-A approximation of the unstable manifold (manifold.py,
#           correction.py patch; not rigorous) and its residual bounds (stage A of F8), F9 (correction.py),
#           F16 (transversality.py), verify_class.py;
#        4. summary.py on OUT.  It prints and re-tests F1-F7, F9, F16, F22 and lists the results that only the full
#           mode produces as "missing results".
#        Exit status 0 if the computer algebra passes, verify_class.py reports OK, and summary.py reports
#        F1-F7, F9, F16, F22 ok with no failed line.
#   bash run.sh full [OUT]    about 8 h on 6-8 cores, up to 24 GB memory, 2 GB disk.  Runs the computer algebra,
#        run_pipeline.sh and run_fate_data.sh (all of F1-F22, with the checks verify_residuals.py, verify_majorant.py,
#        verify_rounding.py), then summary.py; exit status 0 if the computer algebra passes and summary.py ends with
#        "ALL INEQUALITIES HOLD".  (The run's container had 6 cores and 12 GB at first; 12 GB was exceeded once and
#        the limits were raised to 8 cores and 24 GB during the run.)  Run once from an empty directory by an
#        independent audit (32 cores, 274 min, PASS): the F11-F21 lines were identical to the run's; the F8 N+
#        residual bounds and the F10+ error entries differed from the run's by up to about 10 %, and the stage-A
#        bounds as in quick mode.
# OUT (default ./out next to this directory; a relative OUT is taken relative to the current directory) must be new
# or empty: the pipelines skip every step whose output exists.
# manifold.py and background.py are not rigorous and their float output is not bit-identical across machines, so
# the certified bounds computed from them can differ from the numbers quoted in proof.md: in the last digits for
# most facts, by up to about 10 % for the F8 N+ bounds and the F10 error entries, and by up to about 30 % for the
# stage-A bounds of F8 (see check_output.txt for a recorded run); the decisive test is that the inequalities hold.
# summary.py accepts some facts against fixed constants, the run's values rounded up: F1 eps_res <= 2.03e-80,
# F3 exponent <= 8.932 and Gamma <= 2.25e5, F4 <= 3.54e-6, F6 |E| <= 261.4 and |d| <= 12.99, F16 < -2.28.  On other
# hardware such a line can print FAIL by a last-digit change with no mathematical failure; then compare the printed
# value with the requirement it serves (for F1, the Newton-Kantorovich criterion of F7).
set -e
C=$(cd "$(dirname "$0")" && pwd)
mode=$1; out=${2:-$C/../out}
[ "$mode" = quick ] || [ "$mode" = full ] || { echo "usage: bash run.sh quick|full [OUT]"; exit 2; }
mkdir -p "$out"; out=$(cd "$out" && pwd)   # resolved before the cd below
[ -z "$(ls -A "$out")" ] || { echo "OUT is not empty"; exit 2; }
cd "$C"
O=$(realpath --relative-to="$C" "$out")   # relative path, so that the printed commands contain no local paths
export OPENBLAS_NUM_THREADS=1
t0=$(date +%s); say(){ echo "$(date -u +%H:%M:%S) $*"; }
run(){ local l=$1; shift; say "$*"; "$@" > "$O/$l.log" 2>&1 || { echo "FAILED $l"; tail -5 "$O/$l.log"; exit 1; }; }
say "run.sh $mode; $(python3 -c 'import sys,numpy,scipy,sympy,mpmath,flint; print("Python",sys.version.split()[0],"numpy",numpy.__version__,"scipy",scipy.__version__,"sympy",sympy.__version__,"mpmath",mpmath.__version__,"python-flint",flint.__version__)')"
cp start_40_72.npz "$O/"
st=0
for s in verify_einstein verify_ends verify_final_mass; do   # computer algebra, both modes
  run $s python3 $s.py; cat "$O/$s.log"
  ! grep -q "False\|FAIL" "$O/$s.log" || st=1
done
case $mode in
quick)
  DATA=$O bash run_pipeline.sh
  B=$O/bgqH_384_736.txt; D=$O
  T="$B $D/background_cert.npz $D/mode.txt $D/evolve.npz $D/spectrum.json $D/existence.json $D/eigenmode.json"
  run manifold_A_raw env OPENBLAS_NUM_THREADS=6 python3 manifold.py A $B $D/mode.txt $D/manifold_A_raw.npz 88 44 13 16 104 6
  run manifold_A_patch python3 correction.py patch $T $D/manifold_A_raw.npz $D/manifold_A_patch.npz
  run manifold_A python3 manifold.py P $D/manifold_A_raw.npz $D/manifold_A_patch.npz $D/manifold_A.npz 104 6
  run manifold_A_res python3 manifold_residual.py A $D/manifold_A.npz $D/manifold_A_res.json 6
  cat "$D/manifold_A_res.log"
  run correction python3 correction.py $T $D/manifold_A.npz $D/manifold_A_res.json $D/correction.json
  run transversality python3 transversality.py $B $D/background_cert.json $D/mode.txt $D/evolve.npz $D/existence.json $D/eigenmode.json $D/correction.json $D/manifold_A.npz $D/transversality.json
  run verify_class python3 verify_class.py $B $D/existence.json; cat "$D/verify_class.log"
  grep -q "<0.18: OK" "$D/verify_class.log" || st=1
  say "summary.py"
  python3 summary.py "$D" | tee "$D/summary.log"
  for f in F1 F2 F3 F4 F5 F6 F7 F22 F9 F16; do grep -q "^$f *ok " "$D/summary.log" || st=1; done
  grep -q "^failed: \[\]" "$D/summary.log" || st=1
  say "quick check finished after $(( ($(date +%s)-t0)/60 )) min: $([ $st = 0 ] && echo PASS || echo FAIL)"; exit $st ;;
full)
  DATA=$O bash run_pipeline.sh
  DATA=$O bash run_fate_data.sh | tee "$O/summary_full.log"
  grep -q "^ALL INEQUALITIES HOLD" "$O/summary_full.log" || st=1
  say "full check finished after $(( ($(date +%s)-t0)/60 )) min: $([ $st = 0 ] && echo PASS || echo FAIL)"; exit $st ;;
esac
