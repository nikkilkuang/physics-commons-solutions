#!/usr/bin/env bash
# PC-6466: runs every check behind the results claimed in proof.md, Part I (Section I.7 maps claims to checks).
#   bash verify/run.sh            (Python 3.12 with verify/requirements.txt; about 5 minutes on 6 cores)
# Set PYTHON to choose the interpreter (default python3). Exit status 0 only if every program exits with status 0
# and prints its pass line. Programs of the run (unchanged): check_theory.py, test_monotone.py, test_AJ_numeric.py,
# shells.py. Written for this submission: numbers.py. Independent checks written by our deep review from the text
# only (unchanged): review_checks/*.py.
set -u
cd "$(dirname "$0")"
PY="${PYTHON:-python3}"
export JAX_PLATFORMS=cpu
fail=0
step() {   # step <pass-regex> <expected count> <program> [args...]
  local pat="$1" n="$2"; shift 2
  echo
  echo "=== $*"
  local t0=$SECONDS out rc
  out=$("$PY" -I "$@" 2>&1); rc=$?
  printf '%s\n' "$out"
  local got
  got=$(printf '%s\n' "$out" | grep -c -E "$pat")
  if [ "$rc" -eq 0 ] && [ "$got" -eq "$n" ]; then
    echo "--- ok: exit 0, pass line found ($got of $n); $((SECONDS - t0)) s"
  else
    echo "--- FAILED: exit $rc, pass lines $got of $n"; fail=1
  fi
}
"$PY" -I -c 'import sys, numpy, scipy, sympy, mpmath, jax; print("Python", sys.version.split()[0], "| numpy", numpy.__version__, "| scipy", scipy.__version__, "| sympy", sympy.__version__, "| mpmath", mpmath.__version__, "| jax", jax.__version__)'

# Run's programs
step '^ALL PASS$' 1 check_theory.py                 # Sections 1-4, 7 (exact part of Theorem E (i)) and others; Theorem B algebra
step '^PASS$' 1 test_monotone.py                    # Lemma 1 on exact Fock-space counts
step '^PASS$' 1 test_AJ_numeric.py 1                # Theorem B: random attack (numerical evidence)
step '^ALL CHECKS PASS$' 1 shells.py check          # Theorem E: identities and bounds on random shells
# Written for this submission
step '^ALL PASS$' 1 numbers.py                      # numbers quoted in Part I, README and issue
# Deep review's independent checks
step '\] = 1\.0$' 4 review_checks/thmB_extremal.py  # Theorem B: equality for extremal Kerr-AdS4, 30 digits
step '(= Matrix\(\[\[0, 0\], \[0, 0\]\]\)$)|(roots in \[0,1\]: 0 )' 6 review_checks/thmE_matrix.py   # Theorem E (i): exact matrix algebra
step 'smallest eigenvalue of M .*: 0\.00[0-9]+$' 1 review_checks/thmE_Mpos.py   # Theorem E (i): M >= 0, both signs of P_z
step '(^  (main|r3|r4a|r4b|r5a|r5b|rc) +([0-9]\.[0-9]{2}e-(0[7-9]|[1-9][0-9])|0\.00e\+00)$)|(^orientation sigma constant along each patch: True$)' 8 review_checks/thmE_pointwise.py   # Theorem E (i): identity pointwise

echo
if [ "$fail" -eq 0 ]; then echo "ALL STEPS OK"; else echo "SOME STEP FAILED"; fi
exit $fail
