#!/usr/bin/env python3
"""Sec. 12, at the shifted singularity: what do the relaxation curves at r = -0.65 say about the form of the decay after the end of L1?
1. For every field: decrements of <g> between the times l_k (ratio 2^(1/2)), averaged over the samples, fitted by five forms; chi2 from the sample-to-sample errors of the decrements.
2. Drift D(l) = -d<g>/dln l interpolated linearly in h between the simulated fields; exponent p of D ~ l^-p for an assumed critical field.
usage: drift_fit.py lmin lmax file.npz h1,h2,..  (fields used in 2: at least two)"""
import sys
import numpy as np
from scipy.optimize import least_squares

lmin, lmax = float(sys.argv[1]), float(sys.argv[2]); z = np.load(sys.argv[3]); H = [float(v) for v in sys.argv[4].split(',')]; t = z['grid']; x = np.log(t); T = lmin * 2 ** (np.arange(0, 2 * np.log2(lmax / lmin) + 1e-6) / 2)
at = lambda g: np.array([np.interp(np.log(T), x, y) for y in g]); D = {h: z['D'][0, int(np.argmin(abs(z['hs'] - h))), :, 0].astype(float) for h in H}
print(f"L = {int(z['L'])}, r = {float(z['rs'][0])}, {len(D[H[0]])} samples, times " + ' '.join('%.0f' % v for v in T))
F = {'c + A/l^2': (lambda l, p: p[0] / l ** 2, [1.0]), 'c + A/l^(1/2)': (lambda l, p: p[0] / l ** 0.5, [1.0]), 'c - b ln l': (lambda l, p: -p[0] * np.log(l), [0.02]), 'c + A l^-q': (lambda l, p: p[0] * np.expm1(-p[1] * np.log(l)) / p[1], [0.02, 0.1]),
     'g_c + A l^-theta, g_c = -0.09': None, 'c + A exp(-(l/tau)^b)': (lambda l, p: p[0] * np.exp(-(l / np.exp(p[1])) ** p[2]), [0.1, 4.0, 0.5])}
for h in H:
    g = at(D[h]); d = g[:, :-1] - g[:, 1:]; m = d.mean(0); e = d.std(0) / np.sqrt(len(d) - 1); print(f'h = {h:+.4f}: decrements ' + ' '.join('%.4f(%.0f)' % (a, b * 1e4) for a, b in zip(m, e)))
    for name, q in F.items():
        if q is None:
            y = np.log(g.mean(0) + 0.09); w = g.std(0) / np.sqrt(len(g) - 1) / (g.mean(0) + 0.09); c = np.polyfit(np.log(T), y, 1); print(f'      {name}: theta = {-c[0]:.3f} (unweighted slope)'); continue
        f, p0 = q; s = least_squares(lambda p: (f(T[:-1], p) - f(T[1:], p) - m) / e, p0); print(f'      {name}: chi2 = {2 * s.cost:.1f} for {len(m) - len(p0)} d.o.f., parameters ' + ' '.join('%.4g' % v for v in s.x))
if len(H) > 1:
    W = 0.35; lo, up = np.exp(-W / 2), np.exp(W / 2); dr = {h: np.array([(np.interp(np.log(T * lo), x, y) - np.interp(np.log(T * up), x, y)) / W for y in D[h]]) for h in H}; hs = np.array(sorted(H)); print('D(l) interpolated in h:')
    for hc in np.arange(hs[0], hs[-1] + 1e-9, 0.00025):
        k = min(max(np.searchsorted(hs, hc), 1), len(hs) - 1); a = (hc - hs[k - 1]) / (hs[k] - hs[k - 1]); q = (1 - a) * dr[hs[k - 1]] + a * dr[hs[k]] if len(dr[hs[k]]) == len(dr[hs[k - 1]]) else None
        if q is None: continue
        m = q.mean(0); e = q.std(0) / np.sqrt(len(q) - 1); ok = m > 2 * e
        if ok.sum() < 4: continue
        c = np.polyfit(np.log(T[ok]), np.log(m[ok]), 1, w=m[ok] / e[ok]); rng = np.random.default_rng(2); b = [np.polyfit(np.log(T[ok]), np.log(np.maximum(q[rng.integers(0, len(q), len(q))].mean(0)[ok], 1e-6)), 1, w=m[ok] / e[ok])[0] for _ in range(200)]
        print(f'   h_c = {hc:+.5f}: p = {-c[0]:+.2f}({np.std(b):.2f})   D = ' + ' '.join('%.4f' % v for v in m))
