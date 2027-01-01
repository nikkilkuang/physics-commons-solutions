#!/usr/bin/env python3
"""Local jumps and the late-time laws: infinite-range version of (U), Secs. 9(vii) and 13.

   (dg_i/dl)^2 = R_i = max(0, r g_i + g_i^3 + K_i (g_i - m) - h - s_i),     m = sum_i K_i g_i / sum_i K_i ,    s_i Gaussian (standard deviation SD).
The couplings are symmetric (g_i and g_j interact with strength K_i K_j / sum K), so the sum of the coupling terms vanishes and identity 9(v) holds.
A fraction p of the sites has K_i = K1 so small that r + K1 < 0 (two stable states); the others have K_i = K0 (one state).  Static laws: mean field.

Statics (descending branch): g = largest root of k g + g^3 = x,  k = r + K,  x = h + s + K m;  self-consistency  <K g> = <K> m.
   dh/dm = (<K> - <K^2 A>) / <K A>,  A = dg/dx including the jump.  Critical point: min over m of dh/dm = 0.   H(m) = field of the static branch at given m.
Dynamics: implicit Euler step for each site, self-consistent m; time step min(eps l, dmax), so that jumps are resolved.
Predictions without fit (v = -d<g>/dl):
   <(dg/dl)^2>/v -> kappa_0 = rho W,   rho = jumps per site and unit of <g>,  W = int sqrt(R) dg over one jump;
   F/v -> Lambda(v),  F = H(m) - h the static force at the actual m.  A site that loses its static state leaves it only after a time ~ ln(1/v); this lag keeps <K g>
   above its static value by p K1 dens K1 u a(u),  u = -dm/dl, a(u) = int dl (g - g_static) for one site under the ramp x = x_c - K1 u l  =>  F = p K1^2 dens u a(u) / <K A>.
usage: mf_jumps.py p dh lmax [dmax]      relaxation at r_c, h = h_c + dh;  curve stored in ../data/mf_jumps_p<p>_dh<dh>.npz
"""
import os
import sys
import numpy as np
from numba import njit
from scipy.special import ndtr, ndtri
from scipy.optimize import brentq

K0, K1, SD = 3.0, 0.6, 2.0


def largest_root(x, k):
    """largest real root of g^3 + k g = x, elementwise"""
    x = np.asarray(x, float); D = (x / 2) ** 2 + (k / 3) ** 3; one = D > 0
    big = np.cbrt(np.abs(x) / 2 + np.sqrt(np.where(one, D, 0.0)))
    g = np.sign(x) * (big - k / 3 / np.where(big > 0, big, 1.0))
    if k < 0:
        q = np.sqrt(-k / 3); g = np.where(one, g, 2 * q * np.cos(np.arccos(np.clip(x / (2 * q ** 3), -1, 1)) / 3))
    for _ in range(3):
        f = 3 * g * g + k; g = np.where(np.abs(f) > 1e-7, g - (g ** 3 + k * g - x) / np.where(np.abs(f) > 1e-7, f, 1.0), g)
    return g


pdf = lambda y: np.exp(-0.5 * (y / SD) ** 2) / (SD * np.sqrt(2 * np.pi))
nodes = lambda n: SD * ndtri((np.arange(n) + 0.5) / n)


def response(r, m, h, s0):
    """A0, A1: mean response d g/dx of the two kinds of sites on the descending branch (A1 includes the jump); g0, g1: mean g"""
    k0, k1 = r + K0, r + K1; g = largest_root(h + s0 + K0 * m, k0); A0 = (1 / (k0 + 3 * g * g)).mean(); g0 = g.mean()
    if k1 >= 0:
        g = largest_root(h + s0 + K1 * m, k1); return A0, (1 / (k1 + 3 * g * g)).mean(), g0, g.mean()
    q = np.sqrt(-k1 / 3); sc = -2 * q ** 3 - h - K1 * m; u = np.linspace(0, np.sqrt(9 * SD + abs(sc)), 20001); up = largest_root(-2 * q ** 3 + u ** 2, k1)      # s = sc + u^2 removes the square root at the jump
    wu = 2 * u / np.maximum(k1 + 3 * up ** 2, 1e-300); wu[0] = 1 / np.sqrt(3 * q); lo = np.linspace(-9 * SD - abs(sc), sc, 20001); gl = largest_root(lo + h + K1 * m - 1e-14, k1); gl[-1] = -2 * q
    A1 = np.trapezoid(pdf(sc + u ** 2) * wu, u) + np.trapezoid(pdf(lo) / (k1 + 3 * gl ** 2), lo) + pdf(sc) * 3 * q
    return A0, A1, g0, np.trapezoid(pdf(sc + u ** 2) * up * 2 * u, u) + np.trapezoid(pdf(lo) * gl, lo)


def field(r, p, m, s0):
    def f(h): A0, A1, g0, g1 = response(r, m, h, s0); return (1 - p) * K0 * (g0 - m) + p * K1 * (g1 - m)
    return brentq(f, -6 - 2 * abs(m) ** 3, 6 + 2 * abs(m) ** 3, xtol=1e-14, rtol=1e-14)


def slope(r, p, m, h, s0):
    A0, A1, _, _ = response(r, m, h, s0); return ((1 - p) * K0 + p * K1 - (1 - p) * K0 ** 2 * A0 - p * K1 ** 2 * A1) / ((1 - p) * K0 * A0 + p * K1 * A1)


def critical_point(p, s0):
    def low(r):
        f = lambda m: slope(r, p, m, field(r, p, m, s0), s0); ms = np.linspace(-0.4, 0.4, 17); y = np.array([f(m) for m in ms]); i = int(np.argmin(y[1:-1])) + 1; c, d = ms[i], ms[1] - ms[0]
        for _ in range(4):
            t = np.array([c - d, c, c + d]); q = np.polyfit(t - c, [f(v) for v in t], 2); c = c - q[1] / (2 * q[0]); d /= 4
        return f(c), c
    lo, hi = -1.6, -0.2
    r = brentq(lambda r: low(r)[0], lo, hi, xtol=1e-9); m = low(r)[1]
    return r, m, field(r, p, m, s0)


def lag_area(u, k):
    """int dl (g - g_static) for one site while x = -x_c - K1 u l decreases through the threshold (l = 0)"""
    q = np.sqrt(-k / 3); xc = 2 * q ** 3; T = 1 / np.sqrt(3 * q); l = -200 * T; dt = 0.002 * T; x = -xc - K1 * u * l; g = float(largest_root(x, k)); a = 0.0
    return _lag(g, l, dt, k, K1 * u, xc, q)


@njit(cache=True)
def _lag(g, l, dt, k, ku, xc, q):
    a = 0.0; gs = g
    while True:
        l += dt; x = -xc - ku * l; R = k * g + g ** 3 - x                    # implicit step
        if R > 0:
            y = g - np.sqrt(R) * dt / 2
            for _ in range(50):
                w = (g - y) / dt; Ry = k * y + y ** 3 - x; f = w * w - (Ry if Ry > 0 else 0.0); d = -2 * w / dt - ((k + 3 * y * y) if Ry > 0 else 0.0); z = y - f / d; z = min(z, g)
                if abs(z - y) < 1e-14: break
                y = z
            g = z
        # static branch: upper one before the threshold, lower one after it (Newton from the last value)
        if l <= 0: gs = max(gs, q)
        elif gs > -q: gs = -2 * q
        for _ in range(60):
            e = 3 * gs * gs + k
            if abs(e) < 1e-9: break
            n = gs - (gs ** 3 + k * gs - x) / e
            if abs(n - gs) < 1e-13: gs = n; break
            gs = n
        a += (g - gs) * dt
        if l > 0 and abs(g - gs) < 1e-6 + 2 * ku: return a


@njit(cache=True)
def run(g, s, k, kc, w, h, l0, l1, eps, dmax, per):
    """implicit Euler; for each step Newton iteration for m (outer) and for each site (inner, inside a bracket).  Output: l, m, <g>, int <(dg/dl)^2> dl, -dm/dl"""
    n = g.size; g = g.copy(); wk = w * kc; wk = wk / wk.sum(); m = (wk * g).sum(); J = int(np.floor(np.log2(l1 / l0) * per + 1e-9)) + 1; out = np.zeros((J, 5)); l = l0; j = 0; mv = 0.0; gn = g.copy(); vi = np.zeros(n); S2 = 0.0
    while j < J:
        target = l0 * 2.0 ** (j / per)
        if l >= target * (1 - 1e-13):
            out[j, 0] = l; out[j, 1] = m; out[j, 2] = (w * g).sum(); out[j, 3] = S2; out[j, 4] = mv; j += 1; continue
        dt = min(eps * l, dmax, target - l); mn = m - mv * dt; i2 = 1 / dt ** 2
        for i in range(n): gn[i] = g[i] - vi[i] * dt
        for it in range(60):                                 # f(mn) = m[g(mn)] - mn = 0
            acc = 0.0; da = 0.0
            for i in range(n):
                c = kc[i] * mn + h + s[i]; R = k[i] * g[i] + g[i] ** 3 - c
                if R <= 0: gn[i] = g[i]; acc += wk[i] * g[i]; continue
                hi = g[i]; lo = g[i] - 2 * np.sqrt(R) * dt - 1e-12
                while (g[i] - lo) ** 2 * i2 <= max(k[i] * lo + lo ** 3 - c, 0.0): lo = g[i] - 2 * (g[i] - lo)
                y = gn[i]
                if not lo < y < hi: y = 0.5 * (lo + hi)
                for q in range(80):                          # (g-y)^2/dt^2 = k y + y^3 - c
                    f = (g[i] - y) ** 2 * i2 - (k[i] * y + y ** 3 - c); fp = -2 * (g[i] - y) * i2 - k[i] - 3 * y * y
                    if f > 0: lo = y
                    else: hi = y
                    z = y - f / fp if fp < 0 else lo
                    if not lo <= z <= hi: z = 0.5 * (lo + hi)
                    e = abs(z - y); y = z
                    if e < 1e-13 * (1 + abs(y)): break
                gn[i] = y; acc += wk[i] * y; D = 2 * (g[i] - y) * i2 + k[i] + 3 * y * y
                if D > 0: da += wk[i] * kc[i] / D
            f1 = acc - mn
            if abs(f1) < 1e-13: break
            mn = mn + f1 / (1 - da) if da < 1 - 1e-9 else acc
        for i in range(n): vi[i] = (g[i] - gn[i]) / dt; S2 += w[i] * vi[i] ** 2 * dt; g[i] = gn[i]
        mv = (m - mn) / dt; m = mn; l += dt
    return out


if __name__ == '__main__':
    p, dh, lmax = (float(v) for v in sys.argv[1:4]); dmax = float(sys.argv[4]) if len(sys.argv) > 4 else 0.05
    n0, l0 = 1001, 0.25; s0 = nodes(n0); r, m, h = critical_point(p, s0); k1 = r + K1; s, K, w = s0, np.full(n0, K0), np.full(n0, 1 / n0)
    if p > 0:                                                # bistable sites: dense nodes where they jump while |m - m_c| < 0.4, coarse nodes elsewhere
        q = np.sqrt(-k1 / 3); sc = -2 * q ** 3 - h - K1 * m; b = 0.4 * K1
        e = np.concatenate([np.linspace(-6 * SD, sc - b, 1001), np.linspace(sc - b, sc + b, 16001)[1:], np.linspace(sc + b, 6 * SD, 1001)[1:]]); c = 0.5 * (e[1:] + e[:-1]); d = np.diff(ndtr(e / SD))
        s = np.concatenate([s0, c]); K = np.concatenate([K, np.full(c.size, K1)]); w = np.concatenate([w * (1 - p), p * d / d.sum()])
    A0, A1, g0, g1 = response(r, m, h, s0); Q = (1 - p) * K0 * A0 + p * K1 * A1; mu = Q; gc = (1 - p) * g0 + p * g1       # mu = d<g>/dm at fixed h
    # critical field for exactly the nodes of the dynamics
    sf = lambda x: (w * K * (np.where(K == K1, largest_root(x + s + K1 * m, r + K1), largest_root(x + s + K0 * m, r + K0)) - m)).sum(); hn = brentq(sf, h - 0.02, h + 0.02, xtol=1e-15, rtol=1e-15)
    dens = pdf(-2 * (-k1 / 3) ** 1.5 - h - K1 * m) if k1 < 0 else 0.0; q = np.sqrt(max(-k1, 0) / 3); y = np.linspace(-2 * q, q, 400001); W = np.trapezoid(np.sqrt(np.maximum(0, k1 * y + y ** 3 + 2 * q ** 3)), y) if p > 0 else 0.0
    kap = p * dens * K1 / mu * W
    o = run(np.full(s.size, 4 / l0 ** 2), s, r + K, K, w, hn + dh, l0, lmax, 0.004, dmax, 8); L, M, G, S2 = o[:, 0], o[:, 1], o[:, 2], o[:, 3]
    np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', f'mf_jumps_p{p:g}_dh{dh:g}.npz'), l=L, m=M, g=G, S2=S2, r=r, mc=m, hc=hn, gc=gc, kappa0=kap, dh=dh, dmax=dmax)
    print(f'p={p:g} dh={dh:g}: r_c={r:.6f} m_c={m:+.6f} <g>_c={gc:+.6f} h_c={h:+.7f} (nodes: {hn:+.7f}), r_c+K1={k1:+.3f}; predicted kappa_0={kap:.5f}   (dmax={dmax})')
    I = [i for i in range(16, len(L) - 8, 8)]; f = lambda a, fmt: ' '.join(fmt % v for v in a)
    print('   l ... 2l        ' + f(L[I], '%9.4g')); print('   <g>-<g>_c       ' + f(G[I] - gc, '%9.5f'))
    if dh == 0: print('   local exponent  ' + f([np.log((G[i] - gc) / (G[i + 8] - gc)) / np.log(2) if G[i + 8] > gc else np.nan for i in I], '%9.3f'))
    v = np.array([(G[i] - G[i + 8]) / (L[i + 8] - L[i]) for i in I]); print('   v               ' + f(v, '%9.2e')); print('   <g\'^2>/v        ' + f([(S2[i + 8] - S2[i]) / max(G[i] - G[i + 8], 1e-300) for i in I], '%9.5f'))
    # static force at the actual m and the friction coefficient F/v in the middle of each interval
    if p > 0:
        F, P = [], []
        for i in I:
            jm = i + 4; vv = (G[jm - 1] - G[jm + 1]) / (L[jm + 1] - L[jm - 1])
            if vv < 1e-7: F.append(np.nan); P.append(np.nan); continue            # relaxation complete
            Hs = field(r, p, M[jm], s0); a0, a1, _, _ = response(r, M[jm], h + dh, s0); qq = (1 - p) * K0 * a0 + p * K1 * a1; de = pdf(-2 * q ** 3 - (h + dh) - K1 * M[jm]); uu = vv / qq
            F.append((Hs - (h + dh)) / vv); P.append(p * K1 ** 2 * de * (uu / vv) * lag_area(uu, k1) / qq)
        print('   F/v measured    ' + f(F, '%9.4f')); print('   F/v predicted   ' + f(P, '%9.4f'))
    if dh < 0 and G[-1] < gc:
        t = np.arange(1.5, lmax, 0.02) if lmax < 2000 else np.geomspace(1.5, lmax, 200000); gi = np.interp(np.log(t), np.log(L), G); vv = -np.gradient(gi, t); k = int(np.argmin(np.abs(gi - gc))); B = vv[max(0, k - 50):k + 50].mean(); a = k
        while a > 0 and abs(vv[max(0, a - 25):a + 25].mean() / B - 1) < 0.2: a -= 1
        b = k
        while b < len(t) - 1 and abs(vv[max(0, b - 25):b + 25].mean() / B - 1) < 0.2: b += 1
        print(f'   straight part (slope within 20 % of its value at <g>_c): slope {B:.3e}, l = {t[a]:.1f} ... {t[b]:.1f}, width {t[b]-t[a]:.1f}, height {gi[a]-gi[b]:.4f}')
