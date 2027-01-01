"""Test of the full derivative (fullgrad.py) in small models, where the implicit part is large and finite differences are precise: p = 20 states, f(0) = 0, random weights f, random directions phi.
Predicted: (1/p) sum_a f_a phi_a (p dB_l/df_a).  Measured: central differences at steps s and s/2, common random numbers, term of third order removed.
usage: fullgrad_small.py [U nseeds eps]"""
import sys, time, numpy as np
from fullgrad import fullgrad, combine, bounds
U, ns, eps = (int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (65536, 6, .3)
p = 20; t0 = time.time()
for alpha, l, sd in ((8., 1, 1), (8., 2, 1), (8., 3, 1), (12., 1, 2), (12., 2, 2), (12., 3, 2), (15., 3, 4)):
    rng = np.random.default_rng(sd); h = np.exp(.5*rng.standard_normal(p//2+1)); h[0] = 0; f = np.r_[h, h[1:-1][::-1]]; f = f/f.mean(); x = rng.standard_normal(p//2+1); x = np.r_[x, x[1:-1][::-1]]; x = x-np.mean(f*x)
    R = [fullgrad(f, alpha, l, U, 10+s, eps) for s in range(ns)]; q = np.mean(f*x*combine(f, R), -1); c = np.cumsum(q, 1); m, e = c.mean(0), c.std(0, ddof=1)/ns**.5
    def B(s, k): w = f*np.exp(s*x); return bounds(w/w.mean(), alpha, l, U, 500+k)[l]['B']
    D = np.array([[(B(s, k)-B(-s, k))/2/s for s in (.1, .2)] for k in range(6*ns)]); r = (4*D[:, 0]-D[:, 1])/3
    print("alpha=%g l=%d: explicit part %.4f(%.4f), with k <= 1..l: %s ; measured %.4f(%.4f)   t %.0f" % (alpha, l, m[0], e[0], ", ".join("%.4f(%.4f)" % (a, b) for a, b in zip(m[1:], e[1:])), r.mean(), r.std(ddof=1)/len(r)**.5, time.time()-t0), flush=True)
