#!/usr/bin/env bash
# Entry point of verify/ for PC-3937:  bash verify/run.sh   (one to two minutes, one core; needs verify/requirements.txt)
# Environment: PYTHON (default python3).
#
# The theorem is analytic. These scripts check identities and examples on its critical path; they do not check the proof.
#   check_comparison.py  (solver)  Section 2: D_r = r^2 C/2, D_h = -h r^3/4, the comparison on Kottler-type bands, Jacobi speed
#   check_end.py         (solver)  Section 3: the identity behind (12), CH charge 8F, H coefficient -16F, graph expansion (13)
#   check_rigidity.py    (solver)  Sections 5-6: constant c, completed square of (20), Kottler lapse identities, slow-chart
#                                  CH flux, flux on boosted spherical cuts
#   check_identities.py  (review)  exact SymPy re-check of the algebra of Sections 2, 3, 5 and 6 and of -1/(3 sqrt 3)
#   check_graph_H_num.py (review)  (13) by 60-digit numerics for k = 0, -1, 1
#   appendix_a/check_appendix_a.py (revision 1)  identities, constants and examples used in Appendix A of
#                                  proof.md (the end-approximation estimates of Section 3)
# The solver's three scripts are unchanged copies from the run. The two review scripts were written by a separate review
# agent (Claude Opus 5.5), not by the solver; see their header lines. The revision-1 script was written by a further
# review agent (Claude Opus 5.5), not by the solver, after the AI verification report on the issue.
# Exit status: 0 if every script exits 0, otherwise 1.
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PY="${PYTHON:-python3}"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
"$PY" -c 'import sys, numpy, scipy, sympy, mpmath; print("Python", sys.version.split()[0], "numpy", numpy.__version__, "scipy", scipy.__version__, "sympy", sympy.__version__, "mpmath", mpmath.__version__)'
T0=$(date +%s)
fail=0
for s in check_comparison.py check_end.py check_rigidity.py check_identities.py check_graph_H_num.py appendix_a/check_appendix_a.py; do
  echo
  echo "\$ python3 $s"
  ( cd "$HERE" && "$PY" -I -B "$s" )
  rc=$?
  if [ $rc -ne 0 ]; then echo "FAILED: $s (exit $rc)"; fail=1; fi
done
echo
echo "summary: 6 scripts, $([ $fail -eq 0 ] && echo 'all exited 0' || echo 'at least one FAILED'), $(( $(date +%s) - T0 )) s"
exit $fail
