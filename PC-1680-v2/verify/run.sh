#!/bin/bash
# Reruns every check of this package, from this folder: bash verify/run.sh
# Needs Python 3.12 as python3, with the packages of requirements.txt, and about 8 cores (about 10 minutes).
# Step 1 runs the run's run_all.py: exact algebra on the seeds and on the comparison family (verify/), point checks against
# the raw metric and the second proof of (S5)(a) (arb/), and the Arb certificates for N = 4096 (arb/certify_4096.py).
# Step 2 runs the second program for (C1)-(C8) (second_code/run_all.sh: tests, certificates, negative controls, other
# precisions, floating-point exploration).  Then all logs are printed.  The output is ../check_output.txt.
# Exit status 0 only if both steps end as expected.
cd "$(dirname "$0")" || exit 2
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
echo "== environment"
python3 -c "import platform, flint, numpy, sympy, mpmath; print('Python', platform.python_version(), '| python-flint', flint.__version__, '| numpy', numpy.__version__, '| sympy', sympy.__version__, '| mpmath', mpmath.__version__)"
echo
echo "== step 1: python3 run_all.py (verify/, arb/, arb/certify_4096.py; logs in logs/)"
python3 run_all.py; s1=$?
echo
echo "== step 2: bash second_code/run_all.sh (logs in second_code/out/)"
bash second_code/run_all.sh; s2=$?
echo
echo "== logs of step 1"
for f in logs/*.txt; do echo; echo "---- $f"; cat "$f"; done
echo
echo "== logs of step 2"
for f in second_code/out/*.txt; do echo; echo "---- $f"; cat "$f"; done
echo
echo "== result: run_all.py exit status $s1, second_code/run_all.sh exit status $s2"
if [ "$s1" -eq 0 ] && [ "$s2" -eq 0 ]; then echo "ALL CHECKS ENDED AS EXPECTED"; else echo "SOME CHECKS FAILED"; exit 1; fi
