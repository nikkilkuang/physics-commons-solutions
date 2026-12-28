#!/bin/bash
# Recomputes the numbers behind the claimed results of proof.md (Part I) from scratch, with the run's own scripts in
# code/ (unchanged copies), and then checks them (check.py): against the run's stored logs in expected/, and against
# the values quoted in proof.md, README.md and the issue, with tolerances of one unit in the last quoted digit.
# usage: bash verify/run.sh       Python: $PYTHON (default python3), with numpy and scipy (requirements.txt).
# At most 6 processes; about 3 minutes on 6 cores.  Writes only verify/data/ and verify/out/.
set -u
cd "$(dirname "$0")" || exit 1
PY="${PYTHON:-python3}"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
rm -rf data out; mkdir -p data out
"$PY" -I -c 'import sys, numpy, scipy; print("python", sys.version.split()[0], "numpy", numpy.__version__, "scipy", scipy.__version__)'
step() {   # step <log name> <script> [args]: run code/<script>.py, keep its output in out/<log name>.txt and print it
  local name="$1" script="$2"; shift 2
  local t0=$SECONDS
  echo "=== $script.py $* -> out/$name.txt"
  "$PY" -I -B pyrun.py "code/$script.py" "$@" > "out/$name.txt" 2>&1 || echo "EXIT STATUS $? of $script.py" >> "out/$name.txt"
  cat "out/$name.txt"; echo "    ($((SECONDS - t0)) s)"
}
# greybody factors (Regge-Wheeler, s = 0, 1/2, 1, 2): main grid and second grid, as in the run's run_all.sh
# (the run used 2 worker processes per call, 4 calls at a time; here 6 workers, one call at a time; same results)
for s in 0 0.5 1 2; do step "greybody_$s" greybody $s 120 6 3.2 8; done
for s in 0 0.5 1 2; do step "greybody_check_$s" greybody $s 90 6 2.6 10 _check; done
step fluxes fluxes;  step fluxes_check fluxes _check                  # Appendix A: alpha, s, d_E, d_P per field
step recoil recoil                                                    # Theorem 3: recoil coefficients
step barrier_bound barrier_bound                                      # Theorem 9: kappa, beta, Page point, tests
step barrier_period barrier_period                                    # Theorem 9: finite periods, linear field
step barrier_infinity barrier_infinity                                # Theorem 9: only fields at null infinity
step mc_M20 mc_recoil 20 12500 2 12                                   # Theorem 3: Monte Carlo of the recoil
echo "=== check.py"
"$PY" -I -B check.py
