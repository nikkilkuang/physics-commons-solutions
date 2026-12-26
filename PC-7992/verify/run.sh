#!/usr/bin/env bash
# Entry point of the verification of proof.md (PC-7992).
#
#   bash verify/run.sh                 # one program at a time
#   PARALLEL=8 bash verify/run.sh      # up to 8 programs at once (each is single-threaded)
#
# Runs the run's programs behind Results R1-R5 of proof.md (in verify/solution/, copied unchanged from the run)
# and the review's independent metric-jet checks (in verify/review/), prints every output, and then runs
# verify/check.py, which tests the stated numbers and exits 1 if any test fails.
#
# The run's programs are run as the run's own verify.py ran them: `python solution/check_X.py` from verify/, with
# SYMPY_GROUND_TYPES=python. Their standard output must be byte-identical to the output recorded by the run
# (solution/*-check.txt). The review's programs print timings, so check.py tests their key lines instead.
#
# Environment: PYTHON (default python3), OUT (default verify/out), PARALLEL (default 1).
# Needs Python 3.12 with verify/requirements.txt. The run's programs import their sibling modules, so do not run
# them with python -I or -P.
# Runtime on one core per program: about 18 min for check_weyl_mode_jets.py and 8 min for check_weyl_plane_jets.py;
# everything else takes under 5 min each. In total about 18 min with PARALLEL=8 and about 40 min with PARALLEL=1.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
case "$PY" in */*) PY="$(cd "$(dirname "$PY")" && pwd)/$(basename "$PY")" ;; esac  # the review checks run in OUT
OUT="${OUT:-$HERE/out}"
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
export HERE PY OUT OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1

# name | kind | program and arguments   (order follows proof.md, Part I)
JOBS="weyl_fifth_equation|run|check_weyl_fifth_equation.py
weyl_plane_jets|run|check_weyl_plane_jets.py
weyl_mode_jets|run|check_weyl_mode_jets.py
weyl_wave_transforms|run|check_weyl_wave_transforms.py
weyl_spacetime_jets|run|check_weyl_spacetime_jets.py
extreme_reconstruction|run|check_extreme_reconstruction.py
separated_helicities|run|check_separated_helicities.py
kernel|run|check_kernel.py
square_bianchi|run|check_square_bianchi.py
curvature_closure|run|check_curvature_closure.py
cartesian_axis|run|check_cartesian_axis.py
local_rigidity|run|check_local_rigidity.py
curvature_gauge_orbits|run|check_curvature_gauge_orbits.py
review_448_pt1_K9|review|jetcheck.py --K=9
review_448_pt2|review|jetcheck.py --K=7 --a=2 --b=1 --mu=12 --r0=4 --y0=3/2 --om=-5/13 --kP=7/2 --kw=9/5
review_448_pt3|review|jetcheck.py --K=7 --a=7/2 --b=3/2 --mu=31 --r0=6 --y0=5/2 --om=3/4 --kP=-2/9 --kw=4/3
review_448_zero_labels|review|jetcheck.py --K=7 --om=0 --kP=0 --kw=0
review_448_extremal|review|jetcheck.py --K=7 --a=3 --b=1 --mu=16 --r0=5 --y0=2 --om=1/3 --kP=1/5 --kw=-1/2
review_448_pt4_K8|review|jetcheck.py --K=8 --a=5 --b=2 --mu=60 --r0=7 --y0=3 --om=-1/6 --kP=11/4 --kw=-7/3
review_448_control_G11|review|jetcheck.py --K=7 --variant=G11
review_448_control_d33alt|review|jetcheck.py --K=7 --variant=d33alt
review_449_symbol|review|symbol449.py
review_104_m0|review|jetcheck.py --K=10 --test=104 --om=0 --kP=0 --kw=0 --variant=save:m0.npz
review_104_m1|review|jetcheck.py --K=10 --test=104 --om=2/7 --kP=5/3 --kw=-3/11 --variant=save:m1.npz
review_104_m2|review|jetcheck.py --K=10 --test=104 --om=-5/13 --kP=7/2 --kw=9/5 --variant=save:m2.npz
review_104_m3|review|jetcheck.py --K=10 --test=104 --om=3/4 --kP=-2/9 --kw=4/3 --variant=save:m3.npz
review_104_m4|review|jetcheck.py --K=10 --test=104 --om=1/9 --kP=13/5 --kw=-8/7 --variant=save:m4.npz
review_450_labels|review|jetcheck.py --K=12 --test=450 --om=2/7 --kP=5/3 --kw=-3/11
review_450_zero_labels|review|jetcheck.py --K=12 --test=450 --om=0 --kP=0 --kw=0"
# run after the jobs above, because it reads their m0-m4.npz
COMBINE="review_104_combine|review|combine104.py m0.npz m1.npz m2.npz m3.npz m4.npz"

one() {  # one job line; writes OUT/name.{txt,exit,time} (and .err, .cmp for the run's programs)
  IFS='|' read -r name kind cmd <<< "$1"
  local t=$(date +%s)
  if [ "$kind" = run ]; then
    ( cd "$HERE" && SYMPY_GROUND_TYPES=python "$PY" -B solution/$cmd ) > "$OUT/$name.txt" 2> "$OUT/$name.err"
    echo $? > "$OUT/$name.exit"
    local cap="${cmd#check_}"; cap="solution/$(echo "${cap%.py}" | tr _ -)-check.txt"
    if cmp -s "$OUT/$name.txt" "$HERE/$cap"; then echo "identical to $cap"; else echo "DIFFERS from $cap"; fi > "$OUT/$name.cmp"
  else
    ( cd "$OUT" && "$PY" -B "$HERE/review/"$cmd ) > "$OUT/$name.txt" 2>&1
    echo $? > "$OUT/$name.exit"
  fi
  echo $(( $(date +%s)-t )) > "$OUT/$name.time"
}
export -f one

T0=$(date +%s)
echo "PC-7992 verification: $("$PY" -c 'import sys,platform; print("Python", sys.version.split()[0], platform.machine())')"
"$PY" - <<'EOF'
import importlib
for m in ("numpy", "scipy", "sympy", "mpmath", "flint", "gmpy2"):
    try:
        print(f"  {m} {importlib.import_module(m).__version__}")
    except Exception as e:
        print(f"  {m} missing ({e})")
EOF
echo
printf '%s\n' "$JOBS" | xargs -d '\n' -n1 -P "${PARALLEL:-1}" bash -c 'one "$1"' _
one "$COMBINE"
while IFS='|' read -r name kind cmd; do
  dir=solution; [ "$kind" = review ] && dir=review
  echo "=== $name: python -B $dir/$cmd   (exit $(cat "$OUT/$name.exit"), $(cat "$OUT/$name.time") s)"
  [ -f "$OUT/$name.cmp" ] && echo "[standard output $(cat "$OUT/$name.cmp")]"
  cat "$OUT/$name.txt"
  [ -s "$OUT/$name.err" ] && { echo "[standard error]"; cat "$OUT/$name.err"; }
  echo
done <<< "$JOBS
$COMBINE"
echo "all programs finished after $(( $(date +%s)-T0 )) s"
echo
"$PY" "$HERE/check.py" "$OUT"
