#!/usr/bin/env python3
"""Sec. 12, below the singularity: time l* of <g> = 0 and largest slope v_m of the averaged curve with bootstrap errors, both sizes together (for each field the largest system whose relaxation is complete),
fit l* = A (h_c - h)^(-phi) and v_m = B (h_c - h)^y with h_c free or fixed, local exponents, scatter of the samples.     usage: phi_fit.py hmin file.npz [file.npz ...]"""
import sys
import numpy as np
from scipy.optimize import least_squares

hmin = float(sys.argv[1]); rng = np.random.default_rng(7); D = {}
for fn in sys.argv[2:]:
    z = np.load(fn); t = z['grid']
    for j, h in enumerate(z['hs']):
        g = z['D'][0, j, :, 0].astype(float)
        if np.any(g) and np.mean(g[:, -1]) < -0.5: D[round(float(h), 4)] = (int(z['L']), t, g)


def crossing(t, g): return np.interp(0, -g[t > 2.5], t[t > 2.5]) if g.min() < 0 else np.nan


def slope(t, g):
    x = np.log(t); u = np.arange(np.log(2.5), x[-1], 0.02); y = np.interp(u, x, g); w = 5; v = -(y[2 * w:] - y[:-2 * w]) / (np.exp(u[2 * w:]) - np.exp(u[:-2 * w])); return v[y[w:-w] < 0.62].max()


H = np.array(sorted(D)); R = []
print('     h      L   l* (error)       v_m (error)          scatter of l* between samples   v_m of curves aligned at their own l*')
for h in H:
    L, t, g = D[h]; n = len(g); b = [g[rng.integers(0, n, n)].mean(0) for _ in range(300)]; c = crossing(t, g.mean(0)); v = slope(t, g.mean(0)); ec = np.nanstd([crossing(t, q) for q in b]); ev = np.std([slope(t, q) for q in b])
    cs = np.array([crossing(t, q) for q in g]); ok = np.isfinite(cs); x = np.linspace(0.05, 1.5, 600); al = np.mean([np.interp(x * a, t, q) for a, q in zip(cs[ok], g[ok])], 0); va = slope(x * np.mean(cs[ok]), al) if np.mean(cs[ok]) * 1.5 > 6 else np.nan
    R.append((h, c, ec, v, ev)); print(f'{h:+.4f}  {L:4d}  {c:7.1f}({ec:.1f})   {v:.5f}({ev:.5f})    {np.std(cs[ok]) / np.mean(cs[ok]) * 100:5.1f} %  ({ok.sum()}/{n})          {va:.5f}')
R = np.array(R); q = R[R[:, 0] >= hmin - 1e-9]; print(f'\nfits to the {len(q)} fields with h >= {hmin} (relative error at least 1 %):')
for col, name, sg in ((1, 'phi', -1), (3, 'exponent of v_m', 1)):
    y = np.log(q[:, col]); e = np.maximum(q[:, col + 1] / q[:, col], 0.01)
    f = lambda p: (y - p[0] - sg * p[1] * np.log(np.maximum(p[2] - q[:, 0], 1e-6))) / e; s = least_squares(f, [0, 1.2, -0.0160], x_scale=[1, 1, 1e-3]); C = np.linalg.inv(s.jac.T @ s.jac)
    print(f'  {name}: h_c free: {s.x[1]:.2f}({C[1, 1] ** 0.5:.2f}), h_c = {s.x[2]:+.4f}({C[2, 2] ** 0.5:.4f}), chi2 = {2 * s.cost:.1f}/{len(q) - 3}')
    for hc in (-0.0150, -0.0155, -0.0160, -0.0163, -0.0165, -0.0170): s = least_squares(lambda p: f([p[0], p[1], hc]), [0, 1.2]); C = np.linalg.inv(s.jac.T @ s.jac); print(f'        h_c = {hc:+.4f}: {s.x[1]:.2f}({C[1, 1] ** 0.5:.2f}), chi2 = {2 * s.cost:.1f}/{len(q) - 2}')
for hc in (-0.0155, -0.0160, -0.0165):
    d = np.log(hc - R[:, 0]); print(f'h_c = {hc}: local exponents of l*: ' + ' '.join('%.2f' % v for v in -np.diff(np.log(R[:, 1])) / np.diff(d)) + ' ; of v_m: ' + ' '.join('%.2f' % v for v in np.diff(np.log(R[:, 3])) / np.diff(d)) + ' ; (h_c-h)/v_m: ' + ' '.join('%.2f' % v for v in (hc - R[:, 0]) / R[:, 3]))
