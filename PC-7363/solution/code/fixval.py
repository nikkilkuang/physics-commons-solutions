"""Kernel value of q, e, E log Z_i, Sigma at fixed alpha from the planted start (standard population dynamics, no overlap constraint).
usage: fixval.py spec p alpha U burn meas seed out"""
import sys, json
from pdlib import *
from qrun import weight
spec, p, alpha, U, burn, meas, seed, out = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7]), sys.argv[8]
P = Pop(weight(spec, p), U=U, seed=seed); [P.step(alpha) for _ in range(burn)]; rec = []
for _ in range(meas): s = P.step(alpha, gs=4); rec.append((s['q'], P.eG, s['lz'], alpha*P.eG-s['lz']))
rec = np.array(rec); b = np.array([x.mean(0) for x in np.array_split(rec, 5)]); m = rec.mean(0); er = b.std(0, ddof=1)/5**.5
open(out, 'a').write(json.dumps(dict(spec=spec, p=p, alpha=alpha, U=P.U, seed=seed, q=m[0], e=m[1], lz=m[2], Sigma=m[3], err=er.tolist()))+"\n")
print("kernel %s p=%d alpha=%.2f U=%d seed=%d q=%.4f(%.4f) e=%.5f(%.5f) lz=%.4f(%.4f) Sigma=%.4f(%.4f)" % (spec, p, alpha, P.U, seed, m[0], er[0], m[1], er[1], m[2], er[2], m[3], er[3]))
