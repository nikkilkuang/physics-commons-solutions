#!/usr/bin/env python3
"""Sec. 13, d = 4: finite-size scaling of the largest quasi-static jump (output of branch_nd.py).
J = L^(-b) P(x), x = (r-r_c) (L/16)^(1/nu), P cubic; exponents fixed to those of cond-mat/9807336 (1/nu = 1.12, b = beta/nu = 0.19) or free; errors from a bootstrap over samples.
Field of the jump: h_J(L,r) = h_c(r) + c L^(-beta delta/nu), beta delta/nu = 1.93 [the same source].       usage: d4_fss.py Lmin rmin rmax file.npz [file.npz ...]"""
import sys
import numpy as np
from scipy.optimize import least_squares

Lmin, rmin, rmax = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); D = {}; rng = np.random.default_rng(3)
for fn in sys.argv[4:]:
    z = np.load(fn)
    for i, r in enumerate(z['rs']):
        if np.any(z['J'][i]): D[int(z['L']), round(float(r), 3)] = (z['J'][i], z['HJ'][i])
Ls = sorted({k[0] for k in D}); rs = sorted({k[1] for k in D}, reverse=True); print('largest jump J (error in the last digits):\n   r     ' + ''.join(f'L={L:<14d}' for L in Ls))
for r in rs: print(f'{r:+.3f}   ' + ''.join((f'{D[L, r][0].mean():.4f}({D[L, r][0].std() / np.sqrt(len(D[L, r][0]) - 1) * 1e4:.0f})').ljust(16) if (L, r) in D else ' ' * 16 for L in Ls))
K = [k for k in D if k[0] >= Lmin and rmin - 1e-9 <= k[1] <= rmax + 1e-9]; e = np.array([D[k][0].std() / np.sqrt(len(D[k][0]) - 1) for k in K])
for fix in ((1.12, 0.19), None):
    def res(p, j):
        inv, b = fix if fix else p[5:7]; x = np.array([(k[1] - p[0]) * (k[0] / 16) ** inv for k in K]) * 10
        return (np.array([(k[0] / 16) ** -b for k in K]) * (p[1] + x * (p[2] + x * (p[3] + x * p[4]))) - j) / e
    J = np.array([D[k][0].mean() for k in K]); s = least_squares(res, [-0.13, 0.42, -0.5, 0, 0] + ([] if fix else [1.12, 0.19]), args=(J,)); B = []
    for m in range(100): B.append(least_squares(res, s.x, args=(np.array([D[k][0][rng.integers(0, len(D[k][0]), len(D[k][0]))].mean() for k in K]),)).x)
    B = np.array(B); print(f'fit of {len(K)} points, L >= {Lmin}, {rmin} <= r <= {rmax}, ' + ('exponents fixed' if fix else 'exponents free') + f': r_c = {s.x[0]:.4f}({B[:, 0].std():.4f})' + ('' if fix else f', 1/nu = {s.x[5]:.2f}({B[:, 5].std():.2f}), beta/nu = {s.x[6]:.2f}({B[:, 6].std():.2f})') + f', chi2 = {2 * s.cost:.1f} for {len(K) - len(s.x)} degrees of freedom')
print('field of the jump:')
for r in rs:
    q = [L for L in Ls if (L, r) in D and L >= Lmin]; h = np.array([D[L, r][1].mean() for L in q]); s = np.array([D[L, r][1].std() / np.sqrt(len(D[L, r][1]) - 1) for L in q]); t = f'r={r:+.3f}: ' + ' '.join(f'{L}: {x:+.5f}({y * 1e5:.0f})' for L, x, y in zip(q, h, s))
    if len(q) > 2: A = np.stack([np.ones(len(q)), np.array(q, float) ** -1.93], 1) / s[:, None]; c, *_ = np.linalg.lstsq(A, h / s, rcond=None); C = np.linalg.inv(A.T @ A); t += f'   -> h_c = {c[0]:+.5f}({C[0, 0] ** 0.5 * 1e5:.0f}), chi2 = {((A @ c - h / s) ** 2).sum():.1f}/{len(q) - 2}'
    print(t)
