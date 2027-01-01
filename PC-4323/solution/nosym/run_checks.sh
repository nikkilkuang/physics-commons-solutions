#!/bin/bash
# independent checks of the numerical horizon without Killing field (coef_nosym.npz) and, for comparison, of the horizon H_6 of Theorem 3 (coef_H6.npz); about 10 minutes.   usage: ./run_checks.sh [threads]
# recorded output: checks.txt (last digits and eigenvalues of the size of the rounding errors can differ).  Last line ALL OK and exit status 0 only if the conditions in the last part of this file hold.
cd "$(dirname "$0")" || exit 2
unset PYTHONOPTIMIZE; export OPENBLAS_NUM_THREADS=${1:-4}; set -o pipefail; T=$(mktemp)
{ for f in coef_nosym.npz coef_H6.npz; do python3 verify_nosym_5d.py $f 1000 || exit 1; done
  for L in 2 4 6 8; do python3 no_killing.py coef_nosym.npz $L 4 || exit 1; done
  for L in 2 4 6; do python3 no_killing.py coef_H6.npz $L 4 || exit 1; done; } | tee "$T" || { echo FAILED; exit 1; }
python3 - "$T" <<'PY'
import re,sys
t=open(sys.argv[1]).read(); ok=[]; F='([-+0-9.e]+)'
for f,sym in (('coef_nosym.npz',False),('coef_H6.npz',True)):
    b=t.split(f+': 1000 random points')[1].split('coef_H6.npz: ')[0]; mx=[float(v) for v in re.findall('max '+F+',',b)]; assert len(mx)==5      # Einstein, Maxwell, three controls (the third one is no change for H_6)
    ok+=[mx[0]<1e-4,mx[1]<1e-4,mx[2]>1,mx[3]>1e-2,(mx[4]<1e-4) if sym else (mx[4]>1e-2)]
    ev=[float(v) for v in re.findall(re.escape(f)+r' L=\d: smallest eigenvalues of Q '+F,t)]; assert len(ev)==(3 if sym else 4)
    ok+=[abs(v)<1e-12 for v in ev] if sym else [v>1e-3 for v in ev]                     # H_6 has a Killing field; the smallest eigenvalue of the other horizon tends to 1.57e-3
print('ALL OK (%d conditions)'%len(ok) if all(ok) else 'FAILED'); sys.exit(0 if all(ok) else 1)
PY
s=$?; rm -f "$T"; exit $s
