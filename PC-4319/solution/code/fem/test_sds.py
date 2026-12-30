"""Test with a known solution: one hole at the centre. The solution must be Schwarzschild-de Sitter with
kappa_hole/kappa_cosmological = 1/(4m).  Usage: test_sds.py m order hhole grading maxh"""
import sys, time, math, numpy as np
from scipy.optimize import brentq
t = time.time()
from static_fem import *
m = float(sys.argv[1]); order = int(sys.argv[2]); hh, gr, mh = map(float, sys.argv[3:6])
def sds(M):
    r = sorted(w.real for w in np.roots([-1, 0, 1, -2*M]) if w.real > 0); fp = lambda r: 2*M/r**2 - 2*r; return r[0], r[1], fp(r[0])/abs(fp(r[1]))
M = brentq(lambda M: sds(M)[2] - 1/(4*m), 1e-8, 0.19); rb, rc, _ = sds(M)
bg = Background('one', m, 1.0); P = Problem(bg, order=order, hhole=hh, grading=gr, maxh=mh)
print(f'm={m} order={order} ne={P.ne} ndof={P.ndof} quadrature points={P.ne*P.nq} setup {time.time()-t:.1f}s', flush=True)
P.newton(tol=1e-9, maxit=8); d = P.diagnostics(); idd = (d['area_c'] + d['area0']/(4*m))/(3*d['vol']) - 1
print(f'   exact SdS mass {M:.6f}; hole area {d["area0"]:.8f}, exact {4*math.pi*rb**2:.8f}, rel.err {d["area0"]/(4*math.pi*rb**2)-1:+.1e}; '
      f'cosm. area {d["area_c"]:.6f}, exact {4*math.pi*rc**2:.6f}, rel.err {d["area_c"]/(4*math.pi*rc**2)-1:+.1e}; |W| {d["W_L2"]:.2e}; identity defect {idd:+.1e}; |u| {d["u_L2"]:.2e}; time {time.time()-t:.1f}s')
