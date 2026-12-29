import sys, time, numpy as np
from cross_interface import *
T, ppp = float(sys.argv[1]), int(sys.argv[2]); m, r2, w = 320, .97*R, .03
t = time.time(); o = grid(m*ppp, r2, w); r = np.exp(o.x)[:, None]
f = (1-step1((r-r2)/(R-r2)))*(1-step((r-1)/w)*(1-np.cos(2*m*o.t)[None, :])/2)
o.solve(o.A_from_f(f, T)); nz, mn = o.zeros_outside(80)
out = []
for nm in (40, 80, 160):
    W, res = o.newton(1.0*np.exp(1j*(np.pi/2-.595)), nm); out.append(f"{abs(W):.5f}({res:.0e})")
print(f"T={T} nodes/period={ppp}: zeros outside (pairs) {nz}, min|dZbar/dZ| {mn:.4f}; Newton |W| for 40, 80, 160 modes: "+', '.join(out)+f"  ({time.time()-t:.0f} s)", flush=True)
