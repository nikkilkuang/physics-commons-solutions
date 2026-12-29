import sys, time, numpy as np
from cross_interface import *
T, ppp, k = float(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); m, r2, w = 320, .97*R, .03
t = time.time(); o = grid(m*ppp, r2, w, k); r = np.exp(o.x)[:, None]
f = (1-step1((r-r2)/(R-r2)))*(1-step((r-1)/w)*(1-np.cos(2*m*o.t)[None, :])/2)
o.solve(o.A_from_f(f, T)); nz, mn = o.zeros_outside(80); W, res = o.newton(1.0*np.exp(1j*(np.pi/2-.595)), 80)
print(f"T={T} nodes/period={ppp} radial refinement {k} (Nx={o.Nx}): zeros outside (pairs) {nz}, min|dZbar/dZ| {mn:.4f}; Newton |W| {abs(W):.5f}  ({time.time()-t:.0f} s)", flush=True)
