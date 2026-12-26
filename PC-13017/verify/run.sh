#!/usr/bin/env bash
# Entry point of the checks for PC-13017:   bash verify/run.sh   (from any directory)
# Needs Python 3.12 with verify/requirements.txt (numpy, scipy, sympy, mpmath). About 6 to 13 minutes on one core.
# Set PYTHON=/path/to/python to choose the interpreter (default: python3).
#
#  1. The run's two programs, unchanged copies in verify/solution/. Each output is compared byte for byte with the
#     run's saved output (verify/solution/*_checks.txt, also unchanged copies).
#  2. The deep review's re-checks, unchanged copies in verify/review/ (written by a separate review agent):
#     contact_check.py (Bianchi inputs, direct contact Laplacian, symbolic minimisation, sign of the Weitzenbock
#     reaction, comparison width) and sharp36.py (sup/inf of N on the 36-centre Gibbons-Hawking family,
#     k = 40, 80, 160, 320, 640, at four fibre-base angles phi).
#  3. A summary of the sharp36.py lines: every printed ratio - 2/sqrt3 is positive and decreases with k.
# Exits non-zero if any program fails or any comparison differs.
set -euo pipefail
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
fail=0

echo "== PC-13017 verification, $(date -u +%Y-%m-%dT%H:%M:%SZ)"
"$PY" -c 'import sys, numpy, scipy, sympy, mpmath; print("python", sys.version.split()[0], "| numpy", numpy.__version__, "| scipy", scipy.__version__, "| sympy", sympy.__version__, "| mpmath", mpmath.__version__)'

echo
echo "== 1. The run's programs (verify/solution/, unchanged)"
for pair in "check_weyl_oscillation.py weyl_oscillation_checks.txt" "check_fixed_oscillation.py fixed_oscillation_checks.txt"; do
  set -- $pair
  echo "-- python $1"
  t0=$(date +%s)
  tmp=$(mktemp)
  (cd solution && "$PY" "$1") > "$tmp" || { echo "FAILED: $1 exited non-zero"; fail=1; }
  cat "$tmp"
  if cmp -s "$tmp" "solution/$2"; then
    echo "MATCH: output byte-identical to the run's saved $2 ($(( $(date +%s) - t0 )) s)"
  else
    echo "DIFFER: output differs from the run's saved $2"; fail=1
  fi
  rm -f "$tmp"
done

echo
echo "== 2a. Review re-check: contact_check.py (verify/review/, unchanged)"
t0=$(date +%s)
(cd review && "$PY" contact_check.py) || { echo "FAILED: contact_check.py exited non-zero"; fail=1; }
echo "($(( $(date +%s) - t0 )) s)"

echo
echo "== 2b. Review re-check: sharp36.py k phi (verify/review/, unchanged); phi = 0, 0.129, 0.37, pi/6"
t0=$(date +%s)
sharp=""
for k in 40 80 160 320 640; do
  for phi in 0 0.129 0.37 0.5235987755982988731; do
    line=$(cd review && "$PY" sharp36.py "$k" "$phi") || { echo "FAILED: sharp36.py $k $phi"; fail=1; line=""; }
    printf '%s\n' "$line"
    sharp+="$line"$'\n'
  done
done
echo "($(( $(date +%s) - t0 )) s)"

echo
echo "== 3. Summary of the sharp36.py lines"
printf '%s' "$sharp" | "$PY" -c '
import re, sys
rows = [(int(m.group(1)), m.group(2), float(m.group(3)))
        for m in (re.search(r"k=(\d+) phi=(\S+) .* ratio-2/sqrt3=(\S+)", l) for l in sys.stdin) if m]
ok = len(rows) == 20 and all(d > 0 for _, _, d in rows)
for phi in sorted({p for _, p, _ in rows}):
    ds = [d for k, p, d in sorted(rows) if p == phi]
    ok = ok and all(a > b for a, b in zip(ds, ds[1:]))
for k in sorted({k for k, _, _ in rows}):
    d = max(d for kk, _, d in rows if kk == k)
    print("k=%d  largest ratio-2/sqrt3 over the four angles = %.6g   k*(ratio-2/sqrt3) = %.4f" % (k, d, k * d))
print(("PASS" if ok else "FAIL") + ": all 20 ratios exceed 2/sqrt3 and, at each angle, decrease as k grows")
sys.exit(0 if ok else 1)
' || fail=1

echo
if [ "$fail" -eq 0 ]; then echo "ALL VERIFY STEPS PASSED"; else echo "SOME VERIFY STEPS FAILED"; fi
exit "$fail"
