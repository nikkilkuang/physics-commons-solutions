#!/usr/bin/env python3
"""Sec. 13, d = 4: tables from the relaxation runs of lattice_nd.py (one r, several h).
For every field: <g>, drift D = -d<g>/dln l, local exponent theta_loc = D/(<g>-g_c), kappa = <(dg/dl)^2>/v; time l* at which the averaged curve passes g_c; slope -d<g>/dl there.
Then the local exponents of l* for given h_c.     usage: d4_analysis.py g_c h_c file.npz [file.npz ...]"""
import sys
import numpy as np

gc, hc = float(sys.argv[1]), float(sys.argv[2]); LS = np.array([2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 25, 32, 40, 50, 64, 80, 100]); W = 0.35; rng = np.random.default_rng(1); f = lambda v, s: ' '.join(s % x for x in v)
for name in sys.argv[3:]:
    z = np.load(name); t = z['grid']; x = np.log(t); D = z['D'][0].astype(float); hs = z['hs']; r = float(z['rs'][0]); done = [j for j in range(len(hs)) if np.any(D[j])]; rows = []
    print(f"d={int(z['d'])} L={int(z['L'])} a={float(z['a']):g} r={r:g} samples {D.shape[1]}, g_c={gc:g}, drift from differences over {W} in ln l"); print('   l =               ' + f(LS, '%7d'))
    for j in sorted(done, key=lambda j: -hs[j]):
        g = D[j, :, 0]; m = g.mean(0); n = len(g); at = lambda y, l: np.interp(np.log(l), x, y); up, dn = LS * np.exp(-W / 2), LS * np.exp(W / 2)
        dr = np.array([(at(y, up) - at(y, dn)) / W for y in g]); d0, de = dr.mean(0), dr.std(0) / np.sqrt(n - 1); mv, v2 = D[j, :, 2].mean(0), D[j, :, 3].mean(0)
        I = lambda q: np.concatenate([[0], np.cumsum(0.5 * (q[1:] + q[:-1]) * np.diff(t))]); kap = (at(I(v2), dn) - at(I(v2), up)) / np.maximum(at(I(mv), dn) - at(I(mv), up), 1e-12)
        print(f' h={hs[j]:+.4f}  <g>       ' + f(at(m, LS), '%7.3f')); print('            (error)   ' + f(at(g.std(0) / np.sqrt(n - 1), LS), '%7.3f')); print('            D         ' + f(d0, '%7.4f')); print('            (error)   ' + f(de, '%7.4f'))
        print('            theta_loc ' + f(np.where(at(m, LS) > gc + 0.03, d0 / (at(m, LS) - gc), np.nan), '%7.3f')); print('            kappa     ' + f(np.where(d0 > 1e-3, kap, np.nan), '%7.3f'))
        cross = lambda y: np.interp(-gc, -y[t > 2], t[t > 2]) if y.min() < gc else np.nan
        c = cross(m)
        if np.isfinite(c):
            b = [cross(g[rng.integers(0, n, n)].mean(0)) for _ in range(300)]; s = (np.interp(c * 0.95, t, m) - np.interp(c * 1.05, t, m)) / (0.1 * c)
            rows.append((hs[j], c, np.nanstd(b), s))
    print('   h        l*            slope at g_c    (h_c-h)/slope')
    for h, c, e, s in rows: print(f'{h:+.4f}  {c:7.1f}({e:.1f})   {s:.4f}        {(hc-h)/s:.3f}')
    q = [a for a in rows if a[0] < hc]; print(f'local exponents for h_c={hc:g}: of l*: ' + ' '.join('%.2f' % (np.log(a[1] / b[1]) / np.log((hc - b[0]) / (hc - a[0]))) for a, b in zip(q, q[1:])) + ' ; of the slope: ' + ' '.join('%.2f' % (np.log(b[3] / a[3]) / np.log((hc - b[0]) / (hc - a[0]))) for a, b in zip(q, q[1:])) + '\n')
