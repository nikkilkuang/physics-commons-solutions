#!/usr/bin/env bash
# PC-3935: the checks behind the claimed results of proof.md
#   Theorem 9, Proposition 14.2, Corollary 9.1 (infinite isometry group) and Theorem 3 (a), (b) (Israel-type theorem).
#
# usage:  bash verify/run.sh          (about 1 minute on 2 cores; there is no separate full mode)
#
# Needs Python 3 with the packages of verify/requirements.txt (tested: 3.12.16 pinned, 3.11.15, 3.10.12). The interpreter is $PYTHON (default python3).
# The scripts import their sibling modules, so do not run them with python -I or -P.
# Exit status 0 if and only if every script ends with "ALL PASS" and prints no line containing "FAIL".
#
# The scripts are those of the run, unchanged except that one line of check_axisymmetric.py (in part F, which is not run)
# has spaces around the matrix product '@', so that a privacy scan does not read it as an e-mail address; the syntax
# tree is unchanged. What they check (section numbers of proof.md, Part II):
#   check_kasner.py           (7.1)-(7.4) in exact arithmetic on Kasner-type Einstein metrics (Theorem 2, used for Theorem 9)
#   check_identities.py 9     (7.1)-(7.4) numerically on three generic static metrics without symmetry (power series of order 9)
#   check_regions.py          Section 8: the comparison functions (8.6), (8.7), (8.10), the expansion (8.11) and the flux
#                             function of 8.4 (iii) symbolically; (8.8), (8.9) on generic static metrics; 8.4 on SdS;
#                             part D (thresholds of Theorem 3 (d)) is outside the claimed results
#   check_axisymmetric.py ABCDH   Section 14:
#        A  (14.1), (14.3)-(14.7), (14.7') as identities of exact power series on 6 random solutions without further
#           symmetry; two deliberately wrong versions must fail
#        B  the function Pi of (14.7) on Schwarzschild-de Sitter (sympy)
#        C  the inequalities and critical-point counts of 14.4-14.7 on the 15 numerical lens-space solutions of the run
#           (lens_data.json; numerical evidence; these triples are of case (iii) of Theorem 9)
#        D  the formulas (14.14) for conformal Killing fields and their restriction (14.14') to a horizon (exact)
#        H  the equations on a horizon for conformal Killing fields that are not Killing fields (last statement of
#           Proposition 14.2), and the field r d_l on the double of Schwarzschild-de Sitter (sympy)
#      Parts E, F, G of check_axisymmetric.py belong to Corollary 9.3, which is not part of this submission; they are not run.
#   Helpers (not run as scripts): series3.py (power-series static metrics), check_horizon.py (used by part D),
#   check_index.py and lens_solver.py (used by part C to evaluate the stored solutions in lens_data.json).
set -u
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
export OMP_NUM_THREADS=1
echo "PC-3935 verify/run.sh, started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
"$PY" -c "import sys, numpy, scipy, sympy, mpmath; print('Python', sys.version.split()[0], '| numpy', numpy.__version__, '| scipy', scipy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__)"
fail=0
run() {
  local t0=$SECONDS out rc last
  echo
  echo "=== $*"
  out=$("$PY" "$@" 2>&1); rc=$?
  printf '%s\n' "$out"
  last=$(printf '%s\n' "$out" | grep -v '^[[:space:]]*$' | tail -n 1)
  if [ $rc -eq 0 ] && printf '%s\n' "$last" | grep -q 'ALL PASS' && ! printf '%s\n' "$out" | grep -q 'FAIL'; then
    echo ">>> $*: ok ($((SECONDS - t0)) s)"
  else
    echo ">>> $*: NOT OK (exit status $rc, $((SECONDS - t0)) s)"; fail=1
  fi
}
run check_kasner.py
run check_identities.py 9
run check_regions.py
run check_axisymmetric.py ABCDH
echo
if [ $fail -eq 0 ]; then echo "ALL CHECKS PASS"; else echo "SOME CHECKS FAILED"; fi
exit $fail
