"""One Q value per process: alpha(Q), Sigma(Q) for the contact family; used to look for additional fold branches."""
import sys, json
from pdlib import *
A, Q, a0 = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); U, burn, meas = int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]); out = sys.argv[7]
f = flat(200, 10, contact=A); r = fold_point(f, [Q], U=U, burn=burn, meas=meas, alpha0=a0)[0]; r.update(A=A, U=U, p=200)
open(out, "a").write(json.dumps({k: float(v) for k, v in r.items()})+"\n")
print("A %.2f Q %.3f alpha %.3f(%.3f) Sigma %.4f m %.4f q %.4f fail %d" % (A, Q, r['alpha'], r['alpha_err'], r['Sigma'], r['m'], r['q'], r['fail']), flush=True)
