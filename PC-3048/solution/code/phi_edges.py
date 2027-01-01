"""Sec. 12: how much does the exponent phi of l* = A (h_c-h)^(-phi) depend on the assumed mu1 inside the error interval of r_c, and on the range of fields?
Same definition of l* (time of <g> = 0 of the averaged curve, L = 128, 16 samples) and the same weights as in phi_fit.py, h_c free.
usage: phi_edges.py    (reads ../data/relax_edges_L128.npz, ../data/relax_r065_L128.npz)"""
import os, numpy as np
from scipy.optimize import least_squares
here = os.path.dirname(os.path.abspath(__file__)); data = os.path.join(here, '..', 'data'); rng = np.random.default_rng(7)


def crossing(t, g): return np.interp(0, -g[t > 2.5], t[t > 2.5]) if g.min() < 0 else np.nan


def table(fn, r):
    """h, l*, bootstrap error for all fields whose decay is complete"""
    z = np.load(os.path.join(data, fn)); t = z['grid']; ir = int(np.argmin(abs(z['rs']-r))); assert abs(z['rs'][ir]-r) < 1e-9 and int(z['L']) == 128; R = []
    for j, h in enumerate(z['hs']):
        g = z['D'][ir, j, :, 0].astype(float)
        if not np.any(g) or np.mean(g[:, -1]) > -.5: continue
        n = len(g); R.append((float(h), crossing(t, g.mean(0)), np.nanstd([crossing(t, g[rng.integers(0, n, n)].mean(0)) for _ in range(300)])))
    return np.array(sorted(R))


def fit(q):
    y = np.log(q[:, 1]); e = np.maximum(q[:, 2]/q[:, 1], .01); f = lambda p: (y-p[0]+p[1]*np.log(np.maximum(p[2]-q[:, 0], 1e-6)))/e
    s = min((least_squares(f, [0, 1.2, h0], x_scale=[1, 1, 1e-3]) for h0 in (-.01, -.016, -.02) if h0 > q[:, 0].max()), key=lambda s: s.cost); C = np.linalg.inv(s.jac.T@s.jac)
    return s.x[1], C[1, 1]**.5, s.x[2], C[2, 2]**.5, 2*s.cost, len(q)-3


for r, fn in ((-.64, 'relax_edges_L128.npz'), (-.65, 'relax_r065_L128.npz'), (-.68, 'relax_edges_L128.npz')):
    R = table(fn, r); R = R[R[:, 0] > -.121]; print(f'r = {r}:   h: l*(error)   ' + '  '.join(f'{h:+.3f}: {c:.1f}({e:.1f})' for h, c, e in R))
    for hm in (-.12, -.08, -.055):
        q = R[R[:, 0] > hm-1e-6]; p = fit(q); print(f'     {len(q)} fields, h >= {hm:+.3f}:  phi = {p[0]:.2f}({p[1]:.2f})   h_c = {p[2]:+.4f}({p[3]:.4f})   chi2 = {p[4]:.1f}/{p[5]}')
