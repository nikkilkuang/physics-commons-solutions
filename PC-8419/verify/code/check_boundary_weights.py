#!/usr/bin/env python3
"""Lemma B.3: the initial values of the reduced system near scri, for data that are small in the conformal norm (1.3).

1. WEIGHTS.  Finite norms (1.3) mean  (gamma'-gamma_0)_phys = z a,  (K'-K_0)_phys = z^2 b.  The rescaled Weyl tensor is z^-3 N, where N is the electric or
   magnetic part of the physical Weyl tensor in orthonormal components.  Claim: in the first variation of N the terms with a, da, dda, b, db carry at least
   the powers z, z^2, z^3, z^2, z^3.  (With Hardy's inequality this gives H^(s-2) bounds for the initial values.)
   Test: exact Laurent series in z with rational coefficients; generic background gamma_0 = z^-2 G(x,y,z), K_0 = z k_0(x,y,z) (physical size).
2. QUANTITIES WITHOUT DERIVATIVES.  With the rules (B.12): the frame f_i' is orthonormal and changes by the same rotation as f_i; the formulas for zeta_0' and
   2z(s'-s) in the proof of Lemma B.3; s'-s, zeta_0', f_i'-f_i are O(z) and upsilon' is O(1).  Test: random numbers; control: without upsilon' s'-s is O(1).
"""
from fractions import Fraction as Fr
import random, itertools
import numpy as np
ok = True
def report(name, cond):
    global ok; ok &= bool(cond); print(f"  [{'ok' if cond else 'FAIL'}] {name}", flush=True)
N3 = range(3)

# ------------------------------------------------------------------------------------------------------------------------------------------------------------
print('1. weights of the initial values near scri')
P = 9                                                          # number of Laurent coefficients that are kept
class L:                                                       # truncated Laurent series sum c_n z^(v+n), n < P
    __slots__ = ('v', 'c')
    def __init__(s, v, c):
        c = list(c)[:P]; c += [Fr(0)]*(P - len(c)); n = 0
        while n < P and c[n] == 0: n += 1
        if n == P: s.v, s.c = 99, [Fr(0)]*P
        else: s.v, s.c = v + n, c[n:] + [Fr(0)]*n
    def __add__(s, o):
        if s.v == 99: return o
        if o.v == 99: return s
        v = min(s.v, o.v); c = [Fr(0)]*P
        for w in (s, o):
            for n in range(P):
                if 0 <= w.v - v + n < P: c[w.v - v + n] += w.c[n]
        return L(v, c)
    def __neg__(s): return L(s.v, [-x for x in s.c])
    def __sub__(s, o): return s + (-o)
    def __mul__(s, o):
        if not isinstance(o, L): return L(s.v, [x*o for x in s.c]) if o else ZERO
        if s.v == 99 or o.v == 99: return ZERO
        c = [Fr(0)]*P
        for i, x in enumerate(s.c):
            if x:
                for j in range(P - i): c[i + j] += x*o.c[j]
        return L(s.v + o.v, c)
    __rmul__ = __mul__
    def inv(s):
        c = [1/s.c[0]]
        for n in range(1, P): c.append(-sum(s.c[k]*c[n - k] for k in range(1, n + 1))/s.c[0])
        return L(-s.v, c)
ZERO = L(0, [Fr(0)]*P)
class D:                                                       # dual numbers u + d w  (d^2 = 0) over Laurent series
    __slots__ = ('u', 'w')
    def __init__(s, u, w=None): s.u, s.w = u, (w if w is not None else ZERO)
    def __add__(s, o): return D(s.u + o.u, s.w + o.w)
    def __sub__(s, o): return D(s.u - o.u, s.w - o.w)
    def __mul__(s, o):
        if not isinstance(o, D): return D(s.u*o, s.w*o)
        return D(s.u*o.u, s.u*o.w + s.w*o.u)
    __rmul__ = __mul__
    def inv(s): i = s.u.inv(); return D(i, -(i*i*s.w))
D0 = D(ZERO)
def tot(it):
    r = D0
    for x in it: r = r + x
    return r
rnd = random.Random(7); q = lambda: Fr(rnd.randint(-9, 9), rnd.choice((2, 3, 5)))
def poly(): return {m: q() for m in itertools.product(range(3), repeat=3) if sum(m) <= 3}                            # generic cubic polynomial in x,y,z
def jet(p, x0, y0, dx, dy, dz):                                                                                       # derivative of p at (x0,y0,z) as a series in z
    c = [Fr(0)]*P
    for (i, j, k), co in p.items():
        for (e, d_) in ((i, dx), (j, dy), (k, dz)):
            for r in range(d_): co *= (e - r)
        if co and i >= dx and j >= dy and k >= dz: c[k - dz] += co*x0**(i - dx)*y0**(j - dy)
    return L(0, c)
x0, y0 = Fr(2, 5), Fr(-1, 3)
Gp = [[None]*3 for _ in N3]; kp = [[None]*3 for _ in N3]
for i in N3:
    for j in range(i, 3):
        Gp[i][j] = Gp[j][i] = poly(); kp[i][j] = kp[j][i] = poly()
        if i == j: Gp[i][i][(0, 0, 0)] += 25
zp = lambda n: L(n, [Fr(1)])
cnt = lambda *idx: tuple(sum(1 for i in idx if i == m) for m in N3)
def variation(active, seed):
    """E_mn (covariant) times z^2 and curl K times z^3: dual part, when only the jets named in `active` of the perturbation are switched on"""
    r = random.Random(seed); qq = lambda: Fr(r.randint(-9, 9), 7)
    sy = lambda f: (lambda T: [[T[min(i, j)][max(i, j)] for j in N3] for i in N3])([[f() for _ in N3] for _ in N3])
    Z = [[Fr(0)]*3 for _ in N3]
    a = sy(qq) if 'a' in active else Z; da = [sy(qq) if 'da' in active else Z for _ in N3]
    dd = [[None]*3 for _ in N3]
    for k in N3:
        for l in range(k, 3): dd[k][l] = dd[l][k] = sy(qq) if 'dda' in active else Z
    b = sy(qq) if 'b' in active else Z; db = [sy(qq) if 'db' in active else Z for _ in N3]
    e3 = lambda k: Fr(1 if k == 2 else 0)
    # conformal covariant components: G + d z a ;  and their first and second derivatives at (x0,y0,z)
    H = [[D(jet(Gp[i][j], x0, y0, 0, 0, 0), zp(1)*a[i][j]) for j in N3] for i in N3]
    H1 = [[[D(jet(Gp[i][j], x0, y0, *cnt(k)), L(0, [e3(k)*a[i][j], da[k][i][j]])) for j in N3] for i in N3] for k in N3]
    H2 = [[[[D(jet(Gp[i][j], x0, y0, *cnt(k, l)), L(0, [e3(k)*da[l][i][j] + e3(l)*da[k][i][j], dd[k][l][i][j]])) for j in N3] for i in N3] for l in N3] for k in N3]
    w, w1, w2 = D(zp(-2)), D(L(-3, [Fr(-2)])), D(L(-4, [Fr(6)]))
    g = [[w*H[i][j] for j in N3] for i in N3]
    g1 = [[[w*H1[k][i][j] + e3(k)*(w1*H[i][j]) for j in N3] for i in N3] for k in N3]
    g2 = [[[[w*H2[k][l][i][j] + e3(k)*(w1*H1[l][i][j]) + e3(l)*(w1*H1[k][i][j]) + (e3(k)*e3(l))*(w2*H[i][j]) for j in N3] for i in N3] for l in N3] for k in N3]
    # inverse metric and its derivative
    cof = lambda i, j: g[(i + 1) % 3][(j + 1) % 3]*g[(i + 2) % 3][(j + 2) % 3] - g[(i + 1) % 3][(j + 2) % 3]*g[(i + 2) % 3][(j + 1) % 3]
    det = tot(g[0][j]*cof(0, j) for j in N3).inv(); gi = [[cof(j, i)*det for j in N3] for i in N3]
    gi1 = [[[D0 - tot(gi[i][p]*g1[k][p][m]*gi[m][j] for p in N3 for m in N3) for j in N3] for i in N3] for k in N3]
    half = Fr(1, 2)
    lo = [[[half*(g1[m][c][n] + g1[n][c][m] - g1[c][m][n]) for n in N3] for m in N3] for c in N3]
    lo1 = [[[[half*(g2[k][m][c][n] + g2[k][n][c][m] - g2[k][c][m][n]) for n in N3] for m in N3] for c in N3] for k in N3]
    Ga = [[[tot(gi[p][c]*lo[c][m][n] for c in N3) for n in N3] for m in N3] for p in N3]
    Ga1 = lambda k, p, m, n: tot(gi1[k][p][c]*lo[c][m][n] + gi[p][c]*lo1[k][c][m][n] for c in N3)
    # K_mn (covariant) = z^-2 (z k_0 + d z^2 b)
    k0 = [[jet(kp[i][j], x0, y0, 0, 0, 0) for j in N3] for i in N3]
    K = [[D(zp(-1)*k0[i][j], L(0, [b[i][j]])) for j in N3] for i in N3]
    K1 = [[[D(zp(-1)*jet(kp[i][j], x0, y0, *cnt(k)) - e3(k)*(zp(-2)*k0[i][j]), L(0, [db[k][i][j]])) for j in N3] for i in N3] for k in N3]
    trK = tot(gi[i][j]*K[i][j] for i in N3 for j in N3)
    vals = []
    for (m, n) in ((0, 0), (0, 1), (0, 2), (1, 1), (1, 2), (2, 2)):
        ric = tot(Ga1(p, p, m, n) - Ga1(n, p, m, p) for p in N3) + tot(Ga[p][p][c]*Ga[c][m][n] - Ga[p][n][c]*Ga[c][m][p] for p in N3 for c in N3)
        E = ric + g[m][n]*Fr(2) + trK*K[m][n] - tot(K[m][p]*gi[p][c]*K[c][n] for p in N3 for c in N3)
        vals.append(('E', (zp(2)*E.w).v))
    for (l, m, j) in ((0, 1, 0), (0, 1, 1), (0, 1, 2), (0, 2, 0), (0, 2, 1), (0, 2, 2), (1, 2, 0), (1, 2, 1), (1, 2, 2)):
        cu = K1[l][m][j] - K1[m][l][j] - tot(Ga[c][l][j]*K[m][c] - Ga[c][m][j]*K[l][c] for c in N3)
        vals.append(('H', (zp(3)*cu.w).v))
    return {p: min(v for t_, v in vals if t_ == p) for p in 'EH'}
need = {'a': 1, 'da': 2, 'dda': 3, 'b': 2, 'db': 3}; got = {}
for key in need:
    vs = [variation((key,), s) for s in (1, 2)]
    got[key] = {p: min(v[p] for v in vs) for p in 'EH'}
    print(f"     {key:4s} lowest power of z in E: {got[key]['E'] if got[key]['E'] < 90 else '-'}   in H: {got[key]['H'] if got[key]['H'] < 90 else '-'}    needed >= {need[key]}")
report('all weights are at least as large as needed', all(got[k][p] >= need[k] for k in need for p in 'EH'))
report('a, da, dda in E and b, db in H attain the bound (the test is not empty)', all(got[k]['E'] == need[k] for k in ('a', 'da', 'dda')) and all(got[k]['H'] == need[k] for k in ('b', 'db')))

# ------------------------------------------------------------------------------------------------------------------------------------------------------------
print('2. quantities without derivatives')
R2 = np.random.default_rng(5)
def msqrt_inv(M): w_, V_ = np.linalg.eigh(M); return V_ @ np.diag(w_**-0.5) @ V_.T
def rot(seed): Q_, _ = np.linalg.qr(np.random.default_rng(seed).normal(size=(3, 3))); return Q_*np.sign(np.linalg.det(Q_))
As = R2.normal(size=(3, 3)); As = As + As.T; p2 = R2.normal(size=3); vA = np.array([0.31, -0.22]); v3 = 0.4; chi = 1.0
def values(z, chi_, with_ups=True, rotation=None):
    """background: Theta_N^2 gamma_0 = 1 in the frame f_i, d Theta_N = p with |p|^2 = 1 + O(z^2); e_0 = L00 (f_0 + v^i f_i), v^3 = O(z);  gamma' = 1 + z a"""
    p = np.array([0, 0, 1.0]) + z**2*p2; v = np.array([*vA, z*v3]); L00 = 1/np.sqrt(1 - v @ v); L0 = L00*v; a_ = As.copy()
    if rotation is not None: p, L0, a_ = rotation @ p, rotation @ L0, rotation @ a_ @ rotation.T          # the same objects in the frame rotated by `rotation`
    G = np.eye(3) + z*a_; F = msqrt_inv(G)                                                               # row i of F: components of f_i' with respect to f_j
    nu = -(L0 @ p)/L00                                                                                   # f_0(Theta_N), from e_0(Theta_N) = 0
    A_ = p @ np.linalg.inv(G) @ p - p @ p; ups = -chi_/(2*z)*A_*p if with_ups else 0*p
    k0 = -(L0 @ (F @ ups))/L00                                                                           # kappa'(f_0') from kappa'(e_0') = 0
    zi, z0 = z*(F @ ups) + F @ p, z*k0 + nu                                                              # zeta' = Theta' kappa' + d Theta' on f_i', f_0'
    lhs = (zi @ zi - z0**2) - (p @ p - nu**2)                                                            # |zeta'|^2 - |zeta|^2 = 2 z (s' - s)
    n2 = p @ np.linalg.inv(G) @ p
    rhs = A_*(1 - chi_*n2) + z**2*(ups @ np.linalg.inv(G) @ ups) - 2*z*nu*k0 - z**2*k0**2
    zeta0 = L00*z0 + L0 @ zi; zeta0_f = L0 @ ((F - np.eye(3)) @ p)
    e0 = L0 @ F                                                                                          # tangential part of e_0' in the basis f_j
    return dict(orth=np.abs(F @ G @ F.T - np.eye(3)).max(), id=abs(lhs - rhs), z0=abs(zeta0 - zeta0_f), ds=abs(lhs/(2*z)), zeta0=abs(zeta0), ups=np.abs(ups).max(),
                df=np.abs(F - np.eye(3)).max(), e0=e0 if rotation is None else e0 @ rotation)
V1, V2 = values(1e-2, chi), values(5e-3, chi); V3 = values(1e-2, 0.37)
report("f_i' is orthonormal", max(V1['orth'], V2['orth']) < 1e-13)
report('identities for 2z(s\'-s) and zeta_0\' (also with 0 < chi < 1)', max(V[k] for V in (V1, V2, V3) for k in ('id', 'z0')) < 1e-13)
ratio = {k: V1[k]/V2[k] for k in ('ds', 'zeta0', 'ups', 'df')}
print('     ratios of the values at z = 0.01 and 0.005:', {k: round(float(x), 3) for k, x in ratio.items()})
report("s'-s, zeta_0', f_i'-f_i are O(z), and upsilon' is O(1)", all(1.8 < ratio[k] < 2.2 for k in ('ds', 'zeta0', 'df')) and 0.9 < ratio['ups'] < 1.1)
W1, W2 = values(1e-2, chi, False), values(5e-3, chi, False)
report(f"control: without upsilon' the change of s is O(1) ({W1['ds']:.3f}, {W2['ds']:.3f})", W2['ds'] > 0.1 and abs(W1['ds']/W2['ds'] - 1) < 0.1)
Vr = values(1e-2, chi, True, rot(11))
report("e_0' does not depend on the frame f_i of the patch", np.abs(Vr['e0'] - V1['e0']).max() < 1e-13)
def gs(G):                                                                                               # Gram-Schmidt instead of the rule (B.12)
    F = np.linalg.inv(np.linalg.cholesky(G)); return F
Q = rot(11); z = 1e-2; v = np.array([*vA, z*v3]); L0 = v/np.sqrt(1 - v @ v); G = np.eye(3) + z*As
report("control: with the Gram-Schmidt process it does", np.abs(L0 @ gs(G) - (Q @ L0) @ gs(Q @ G @ Q.T) @ Q).max() > 1e-4)
print('PASS' if ok else 'FAIL'); raise SystemExit(0 if ok else 1)
