"""Direct test of the theorem at p=200: B_l(alpha;f) for l=0..lmax along the iteration from the planted start, against Sigma(alpha;f) of the fixed point measured by the other estimator (pdlib: Sigma=alpha e-E log Z).
usage: bl_conv.py name spec alpha lmax U seed out"""
import sys, json, numpy as np
from blib import bounds
from pdlib import Pop
from qrun import weight
name, spec, alpha, lmax, U, seed, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), sys.argv[7]
f = weight(spec, 200); r = bounds(f, alpha, lmax, U, seed); B = [x['B'] for x in r]; e = [x['err'] for x in r]
P = Pop(f, U=U, seed=seed+50); [P.step(alpha) for _ in range(120)]; v = []
for _ in range(40): s = P.step(alpha, gs=4); v.append(alpha*P.eG-s['lz'])
b = np.array([x.mean() for x in np.array_split(np.array(v), 5)]); S, dS = b.mean(), b.std(ddof=1)/5**.5
open(out, 'a').write(json.dumps(dict(name=name, spec=spec, p=200, alpha=alpha, U=U, seed=seed, B=B, err=e, Sigma=S, dS=dS, q=s['q']))+"\n")
d = np.diff(B); print("%s alpha=%.2f: " % (name, alpha)+" ".join("B%d=%.4f" % (l, B[l]) for l in (0, 1, 2, 3, 5, 8, 12, 20, 30, 40) if l <= lmax)+" (err %.4f) | Sigma=%.4f(%.4f) q=%.3f | largest increase of B_l: %.4f, min(B_l)-Sigma=%.4f" % (max(e), S, dS, s['q'], d.max(), min(B)-S), flush=True)
