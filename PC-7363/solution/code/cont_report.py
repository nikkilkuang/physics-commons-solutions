"""Continuum campaign: fold per (weight,p), extrapolation in 1/p^2. usage: cont_report.py file"""
import sys, json, numpy as np
from qfit import load, result
g = load(sys.argv[1]); T = {}
for k in sorted(g, key=lambda k: (k[0], k[2], k[3])):
    if len({r['Q'] for r in g[k]}) < 5: print("%s p=%d U=%d: only %d overlap value(s), no fold fit (at least 5 needed for a cubic)" % (k[0], k[2], k[3], len({r['Q'] for r in g[k]}))); continue
    m, er, ok, ns, n = result(g[k], 3); T.setdefault(k[0], []).append((k[2], k[3], m[0], er[0], m[2], er[2], m[1], g[k][0]['KS'], ns, n, ok))
for w in T:
    print(w); [print("  p=%d U=%d alpha_d %.3f(%.3f) Sigma_d %.4f(%.4f) Q_d %.3f KS %.1f seeds %d pts %d %s" % (*t[:8], t[8], t[9], "" if t[10] else "MIN AT EDGE")) for t in T[w]]
    v = np.array([t[:6] for t in T[w] if t[0] >= 800 and t[0] % 100 == 0], float)
    if len(v) >= 2:
        for nm, c in (("alpha_d", 2), ("Sigma_d", 4)):
            x = 1/v[:, 0]**2; W = 1/v[:, c+1]; A = np.stack([np.ones_like(x), x], 1); C = np.linalg.inv((A*W[:, None]).T@(A*W[:, None])); b = C@((A*W[:, None]).T@(v[:, c]*W)); print("    %s(p->inf) = %.4f(%.4f), slope %.3g" % (nm, b[0], C[0, 0]**.5, b[1]))
