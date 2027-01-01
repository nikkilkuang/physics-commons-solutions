"""Straight part of the averaged correlator near the shifted singularity (output of relax.py at one r, several h).
For every h: l0 = time of <g> = 0 on the averaged curve; v = -d<g>/dl (smoothed over 10 % in l); largest v; interval in which v >= 0.8 max v, in l and in <g>.
Then fits l0 = A (hc-h)^(-phi) with hc free or given, over the fields listed.   usage: window_rc.py file.npz [hc]"""
import sys, numpy as np
from scipy.optimize import least_squares
z = np.load(sys.argv[1]); t = z['grid']; hs = z['hs']; D = z['D'][0]; out = []; rng = np.random.default_rng(5)
def curve(g):
    x = np.log(t); y = np.interp(np.arange(np.log(2.5), x[-1], 0.02), x, g); u = np.arange(np.log(2.5), x[-1], 0.02); w = 5; v = -(y[2*w:]-y[:-2*w])/(np.exp(u[2*w:])-np.exp(u[:-2*w])); return np.exp(u[w:-w]), y[w:-w], v
cross = lambda g: np.interp(0, -g[t > 2.5], t[t > 2.5]) if g.min() < 0 else np.nan
print(f"L={int(z['L'])} a={float(z['a'])} r={z['rs'][0]:.3f} samples {D.shape[1]}\n   h        l(<g>=0)      max v      window: l1 ... l2   width   <g>1 ... <g>2   width*max v   width/l(<g>=0)")
for j in np.argsort(hs):
    g = D[j, :, 0].mean(0); c = cross(g); b = [cross(D[j, rng.integers(0, D.shape[1], D.shape[1]), 0].mean(0)) for _ in range(200)]
    if not np.isfinite(c) or g[-1] > -0.5: print(f'{hs[j]:+.4f}   {c:8.1f}   relaxation not complete at l = {t[-1]:.0f}: <g> = {g[-1]:+.3f}'); continue
    u, y, v = curve(g); s = y < 0.62; k = np.where(s)[0][0]+v[s].argmax(); i1 = k
    while i1 > 0 and v[i1-1] >= .8*v[k]: i1 -= 1
    i2 = k
    while i2 < len(v)-1 and v[i2+1] >= .8*v[k]: i2 += 1
    print(f'{hs[j]:+.4f}   {c:8.1f}({np.nanstd(b):.1f})  {v[k]:.5f}   {u[i1]:7.1f} ... {u[i2]:7.1f}  {u[i2]-u[i1]:7.1f}   {y[i1]:+.2f} ... {y[i2]:+.2f}   {(u[i2]-u[i1])*v[k]:.2f}   {(u[i2]-u[i1])/c:.2f}'); out.append((hs[j], c, np.nanstd(b), v[k], u[i2]-u[i1]))
o = np.array(out); 
for m in range(0, max(1, len(o)-3)):
    q = o[m:]; f = lambda p: (np.log(q[:, 1])-p[0]+p[1]*np.log(np.maximum(p[2]-q[:, 0], 1e-6)))/np.hypot(q[:, 2]/q[:, 1], 0.01); r = least_squares(f, [0, 1.2, -0.015]); c = np.linalg.pinv(r.jac.T@r.jac); s = max(1, (2*r.cost/max(1, len(q)-3))**.5)
    print(f'fit |h| <= {abs(q[0,0]):.3f} ({len(q)} fields): phi = {r.x[1]:.2f}({s*c[1,1]**.5:.2f})  hc = {r.x[2]:+.4f}({s*c[2,2]**.5:.4f})  chi2/dof {2*r.cost:.1f}/{len(q)-3}')
for hc in ([float(v) for v in sys.argv[2].split(',')] if len(sys.argv) > 2 else []):
    print(f'hc = {hc}: local exponents of l(<g>=0):', ' '.join(f'{np.log(b[1]/a[1])/np.log((hc-a[0])/(hc-b[0])):.2f}' for a, b in zip(o, o[1:])), '; of the largest slope:', ' '.join(f'{np.log(a[3]/b[3])/np.log((hc-a[0])/(hc-b[0])):.2f}' for a, b in zip(o, o[1:])))
