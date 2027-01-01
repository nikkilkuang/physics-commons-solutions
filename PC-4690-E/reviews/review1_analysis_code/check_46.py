"""Interface Section 4 -> Section 6: centres (tau, s, z) of centers.json -> alpha = omega/tau, y(theta) by (4.1), X = log(1+y), shifted to the upward zero; compared with the
referee's time-domain orbit at the same alpha (period and profile)."""
import json, numpy as np
from dde import *
d = json.load(open('scratch/review_v1/A/work/copy/data/centers.json')); nodes_ = d['nodes']; h = float.fromhex
for i in [0, 40, 120, 200, 260, 300]:
    c = nodes_[i]; om, tau, s = h(c['omega']), h(c['tau']), h(c['s']); z = np.array([complex(h(u), h(v)) for u, v in c['z']]); k = np.arange(1, len(z)+1)
    w = np.where(k % 2 == 1, np.sqrt(s), s); y = lambda th: 2*np.real(np.exp(1j*np.outer(th, k))@(w*z)); al = om/tau
    th = np.linspace(0, 2*np.pi, 4001); v = y(th); j = [q for q in range(4000) if v[q] < 0 <= v[q+1]]; lo, hi = th[j[0]], th[j[0]+1]
    for _ in range(60):
        m = (lo+hi)/2
        if y(np.array([m]))[0] < 0: lo = m
        else: hi = m
    x, P, zz, e = orbit(al, M=60, iters=4000, tol=1e-15); u = np.linspace(0, 1, 2001)[:-1]
    prof4 = np.log1p(y(lo+2*np.pi*u)); prof5 = x(u*P); print('node %3d omega=%.6f alpha=%.8f  upward zeros per period: %d  L(Fourier)=%.9f L(time)=%.9f  max profile difference %.1e  min(1+y)=%.2e  s=%.4f' % (i, om, al, len(j), 2*np.pi/om, P/al, abs(prof4-prof5).max(), 1+v.min(), s))
