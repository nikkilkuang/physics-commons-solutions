#!/usr/bin/env python3
"""Appendix C (Theorem 5 for the orders s >= 3): algebraic facts.

1. PARITY.  X = (X_E, X_H) symmetric trace-free on the half space y3 >= 0, frame e_1, e_2 tangential, e_3 = d_3.  Extend E_AB, E_33, H_3A as even and
   E_3A, H_AB, H_33 as odd functions of y3.  Then every component of curl H has the parity of the corresponding component of E, every component of curl E
   that of H, and the components of div E, div H have a parity; so P[X] = (curl H, curl E, div E, div H) of the extension is the extension of P[X].
   Control: with the parities of E and H exchanged for one component this fails.
2. SCHOUTEN TENSOR.  Initial values near scri: gamma'-gamma_0 = z a, K'-K_0 = z^2 b (orthonormal components).  First variation of
   Theta L(f_i, f_c) = s g(f_i,f_c) - (nabla_{f_i} zeta)(f_c) - kappa_i zeta_c for the gauge with Theta = z on the slice, f_0(Theta) = 0 and upsilon' of (B.12):
   the terms with a carry at least z^0, those with da and b at least z^1.  (So L itself loses nothing: z^-1 a, da, b.  General slices: indep_order_three.py.)
   Test: exact Laurent series; generic background metric with |dz|^2 = 1 + O(z^2) and generic K_0 = O(z).
3. TIME INTEGRAL.  Formula (C.1) for D_j X, X = int W dy^0, on the static gauge of Schwarzschild-AdS with a generic origin h(r,theta) (e_j^0 != 0 on the initial
   surface): quadrature and finite differences in 40 digits.
4. ILLUSTRATION (not used in the proof).  Linearised Bianchi equations between reflecting walls, exact solution by Fourier series, focusing waves: sup|W| grows
   relative to the H^1 norm like (frequency)^(1/2), sup|X| and |dX|_L6/(|W(t)|_L6 + |W(0)|_L6) stay bounded; the boundary conditions persist.
"""
from fractions import Fraction as Fr
import itertools, random
import sympy as sp, mpmath as mp
ok = True
def report(name, cond):
    global ok; ok &= bool(cond); print(f"  [{'ok' if cond else 'FAIL'}] {name}", flush=True)
N3 = range(3)
eps = lambda i, j, k: (i - j)*(j - k)*(k - i)//2

# ------------------------------------------------------------------------------------------------------------------------------------------------------------
print('1. parity at scri')
y = sp.symbols('y1 y2 y3', real=True); rnd = random.Random(3)
def gen(par):                                                          # generic polynomial, even (par=1) or odd (par=-1) in y3
    return sum(rnd.randint(-9, 9)*y[0]**i*y[1]**j*y[2]**k for i in range(3) for j in range(3) for k in range(5) if (-1)**k == par and i + j <= 3)
def field(parity):                                                     # symmetric trace-free; parity(i,j)
    T = sp.zeros(3, 3)
    for (i, j) in ((0, 0), (0, 1), (0, 2), (1, 2)): T[i, j] = T[j, i] = gen(parity(i, j))
    T[2, 2] = gen(parity(2, 2)); T[1, 1] = -T[0, 0] - T[2, 2]; return T
curl = lambda T: sp.Matrix(3, 3, lambda i, j: sum((eps(i, k, l)*sp.diff(T[l, j], y[k]) + eps(j, k, l)*sp.diff(T[l, i], y[k])) for k in N3 for l in N3)/2)
div = lambda T: [sum(sp.diff(T[k, j], y[k]) for k in N3) for j in N3]
def parity_of(f):
    f = sp.expand(f); r = sp.expand(f.subs(y[2], -y[2]))
    return 0 if f == 0 else (1 if sp.expand(f - r) == 0 else (-1 if sp.expand(f + r) == 0 else None))
pE = lambda i, j: 1 if (i == 2) == (j == 2) else -1                     # E_AB, E_33 even, E_3A odd
pH = lambda i, j: -pE(i, j)                                             # H_AB, H_33 odd,  H_3A even
E, H = field(pE), field(pH); cH, cE = curl(H), curl(E)
report('E_3A, H_AB, H_33 are exactly the odd components', all((pE(i, j) == -1) == ((i == 2) != (j == 2)) and (pH(i, j) == -1) == ((i == 2) == (j == 2)) for i in N3 for j in N3))
report('curl H has the parities of E, curl E those of H', all(parity_of(cH[i, j]) == pE(i, j) and parity_of(cE[i, j]) == pH(i, j) for i in N3 for j in N3))
report('div E = (even, even, odd), div H = (odd, odd, even)', [parity_of(v) for v in div(E)] == [1, 1, -1] and [parity_of(v) for v in div(H)] == [-1, -1, 1])
bad = field(lambda i, j: 1 if (i, j) == (0, 1) or (i, j) == (1, 0) else pH(i, j))
report('control: H_12 even instead of odd: some components have no parity', any(parity_of(v) is None for v in list(curl(bad)) + div(bad)))

# ------------------------------------------------------------------------------------------------------------------------------------------------------------
print('2. weights of the Schouten tensor of the Weyl connection on the initial surface')
P = 7
class L:                                                               # truncated Laurent series sum c_n z^(v+n), n < P
    __slots__ = ('v', 'c')
    def __init__(s, v, c):
        c = list(c)[:P]; c += [Fr(0)]*(P - len(c)); n = 0
        while n < P and c[n] == 0: n += 1
        s.v, s.c = (99, [Fr(0)]*P) if n == P else (v + n, c[n:] + [Fr(0)]*n)
    def __add__(s, o):
        if s.v == 99: return o
        if o.v == 99: return s
        v = min(s.v, o.v); c = [Fr(0)]*P
        for w in (s, o):
            for n in range(P):
                if w.v - v + n < P: c[w.v - v + n] += w.c[n]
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
ZERO = L(0, [Fr(0)]*P); ONE = L(0, [Fr(1)]); Zp = lambda n: L(n, [Fr(1)])
class D:                                                               # dual numbers u + d w (d^2 = 0) over Laurent series
    __slots__ = ('u', 'w')
    def __init__(s, u, w=ZERO): s.u, s.w = u, w
    def __add__(s, o): return D(s.u + o.u, s.w + o.w)
    def __sub__(s, o): return D(s.u - o.u, s.w - o.w)
    def __neg__(s): return D(-s.u, -s.w)
    def __mul__(s, o):
        if not isinstance(o, D): return D(s.u*o, s.w*o)
        return D(s.u*o.u, s.u*o.w + s.w*o.u)
    __rmul__ = __mul__
    def inv(s): i = s.u.inv(); return D(i, -(i*i*s.w))
NUL = D(ZERO)
def tot(it):
    r = NUL
    for x in it: r = r + x
    return r
class J:                                                               # first-order jets (value, three derivatives) over D
    __slots__ = ('f', 'd')
    def __init__(s, f, d=None): s.f, s.d = f, (d if d is not None else [NUL]*3)
    def __add__(s, o): return J(s.f + o.f, [p + q for p, q in zip(s.d, o.d)])
    def __sub__(s, o): return J(s.f - o.f, [p - q for p, q in zip(s.d, o.d)])
    def __neg__(s): return J(-s.f, [-p for p in s.d])
    def __mul__(s, o):
        if not isinstance(o, J): return J(s.f*o, [p*o for p in s.d])
        return J(s.f*o.f, [p*o.f + s.f*q for p, q in zip(s.d, o.d)])
    __rmul__ = __mul__
    def inv(s): i = s.f.inv(); return J(i, [-(i*i*p) for p in s.d])
JN = J(NUL)
def jt(it):
    r = JN
    for x in it: r = r + x
    return r
def polyjet(p, x0, y0):                                                # jet at (x0,y0,z) of a polynomial {(i,j,k): c}, second derivatives are not needed
    def ser(dx, dy, dz):
        c = [Fr(0)]*P
        for (i, j, k), co in p.items():
            for (e, q) in ((i, dx), (j, dy), (k, dz)):
                for r in range(q): co = co*(e - r)
            if co and i >= dx and j >= dy and dz <= k < P + dz: c[k - dz] += co*x0**(i - dx)*y0**(j - dy)
        return D(L(0, c))
    return J(ser(0, 0, 0), [ser(1, 0, 0), ser(0, 1, 0), ser(0, 0, 1)])
def schouten_variation(active, seed):
    """lowest power of z in the first variation of Theta L(f_i, f_c), when only the jets named in `active` of the perturbation are switched on"""
    r = random.Random(seed); q = lambda n=9, m=11: Fr(r.randint(-n, n), m)
    x0, y0 = Fr(1, 3), Fr(-2, 5)
    mon = [m for m in itertools.product(range(3), repeat=3) if sum(m) <= 3]
    # background: conformal metric in an orthonormal coframe-free form: G_AB generic, G_A3 = z^2(..), G_33 = 1 + z^2(..), so |dz|^2 = 1 + O(z^2) (scri is umbilic only if
    # G_AB,z = lambda G_AB at z=0; this is used for the regularity of the background, not for the weights)
    G = [[None]*3 for _ in N3]
    for i in N3:
        for j in range(i, 3):
            p = {m: q() for m in mon}
            if j == 2: p = {(a, b, c + 2): v for (a, b, c), v in p.items()}
            if i == j: p[(0, 0, 0)] = Fr(3) if i < 2 else Fr(1)
            G[i][j] = G[j][i] = polyjet(p, x0, y0)
    k0 = [[None]*3 for _ in N3]
    for i in N3:
        for j in range(i, 3): k0[i][j] = k0[j][i] = polyjet({(a, b, c + 1): q() for (a, b, c) in mon}, x0, y0)       # K_0(F_i,F_j) = O(z) with respect to z d_i
    sy = lambda on: (lambda T: [[T[min(i, j)][max(i, j)] for j in N3] for i in N3])([[q() if on else Fr(0) for _ in N3] for _ in N3])
    a = sy('a' in active); da = [sy('da' in active) for _ in N3]; b = sy('b' in active)
    pert = lambda i, j: J(D(ZERO, Zp(1)*a[i][j]), [D(ZERO, (ONE*a[i][j] if k == 2 else ZERO) + Zp(1)*da[k][i][j]) for k in N3])                   # z a
    g = [[G[i][j] + pert(i, j) for j in N3] for i in N3]                                                               # z^2 gamma'
    # frame f'_i = rows of S d_j: Gram-Schmidt starting with the normal of scri (any smooth rule without derivatives has the same weights)
    def frame(g):
        cof = lambda i, j: g[(i + 1) % 3][(j + 1) % 3]*g[(i + 2) % 3][(j + 2) % 3] - g[(i + 1) % 3][(j + 2) % 3]*g[(i + 2) % 3][(j + 1) % 3]
        det = jt(g[0][j]*cof(0, j) for j in N3).inv(); gi = [[cof(j, i)*det for j in N3] for i in N3]
        return gi
    gi = frame(g); gi0 = frame(G)
    n2, n20 = gi[2][2], gi0[2][2]                                                                                      # |dz|^2 for gamma', gamma_0
    # work with covariant components: no frame is needed.  zeta = dTheta + Theta kappa, kappa|_{TS} = upsilon = -(1/2z)(|dz|'^2-|dz|_0^2) dz, kappa(f_0) = 0, zeta_0 = 0
    zinv = J(D(Zp(-1)), [NUL, NUL, D(-Zp(-2))]); z = J(D(Zp(1)), [NUL, NUL, D(ONE)]); one = J(D(ONE))
    A = n2 - n20; u3 = -(zinv*A)*Fr(1, 2); ups = [JN, JN, u3]
    ze = [JN, JN, one + z*u3]
    # Levi-Civita connection of z^2 gamma'
    Gam = [[[tot(gi[p][c].f*(g[c][m].d[n] + g[c][n].d[m] - g[m][n].d[c]) for c in N3)*Fr(1, 2) for n in N3] for m in N3] for p in N3]
    s2 = jt(gi[i][j]*ze[i]*ze[j] for i in N3 for j in N3) - one                                                        # |zeta|^2 - 1 = 2 z s
    s = zinv*s2*Fr(1, 2)
    kap2 = lambda i: tot(gi[i][j].f*ups[j].f for j in N3)                                                              # kappa^i
    low = {'TT': 99, 'T0': 99}
    for i in N3:
        for c in N3:
            # Weyl connection: nabla_i zeta_c = d_i zeta_c - Gam^p_ic zeta_p - (kappa_i zeta_c + kappa_c zeta_i - g_ic <kappa,zeta>)
            nz = ze[c].d[i] - tot(Gam[p][i][c]*ze[p].f for p in N3) - (ups[i].f*ze[c].f + ups[c].f*ze[i].f - g[i][c].f*tot(kap2(p)*ze[p].f for p in N3))
            v = s.f*g[i][c].f - nz - ups[i].f*ze[c].f
            low['TT'] = min(low['TT'], v.w.v)
        # L(f_i,f_0): -(nabla_i zeta)(f_0) = zeta(nabla_i f_0) = k(i, zeta^sharp), k = z^-1 K'(z d_i, z d_j)-components, K' = K_0 + z^2 b
        kk = lambda i, j: D(Zp(-1))*(k0[i][j].f + D(ZERO, Zp(2)*b[i][j]))
        v0 = tot(kk(i, p)*gi[p][m].f*ze[m].f for p in N3 for m in N3)
        low['T0'] = min(low['T0'], v0.w.v)
    return low
need = {'a': 0, 'da': 1, 'b': 1}
for key in need:
    vs = [schouten_variation((key,), sd) for sd in (1, 2, 3)]
    got = {t: min(v[t] for v in vs) for t in ('TT', 'T0')}; m = min(got.values())
    print(f"     {key:3s} lowest power of z in Theta L(f_i,f_j): {got['TT'] if got['TT'] < 90 else '-'}, in Theta L(f_i,f_0): {got['T0'] if got['T0'] < 90 else '-'}   needed >= {need[key]}")
    report(f'weight of {key} as claimed, and attained', m == need[key])

# ------------------------------------------------------------------------------------------------------------------------------------------------------------
print('3. formula (C.1) on the static gauge of Schwarzschild-AdS with a generic origin')
mp.mp.dps = 40; M = mp.mpf(1)
f = lambda r: 1 - 2*M/r + r*r
phi = lambda r: (-1 + 4*M/r + M**2/r**4)/2
h = lambda r, th: mp.mpf('0.1') + mp.cos(th)/(5 + r) + mp.sin(r)/20
def tau_of(y0, r):                                                     # t - h as a function of y^0
    w = mp.sqrt(mp.mpc(-phi(r)/2)); return mp.re(mp.atan(w*y0)/w)
def T(r, tau): w = mp.sqrt(mp.mpc(-phi(r)/2)); return mp.re(mp.tan(w*tau)/w)
Q = lambda y0, r: 1 - phi(r)*y0**2/2                                   # T'
E0 = lambda r: mp.sqrt(f(r))*(-2*M/r**3)                               # Theta_N^-1 * (physical E_rr);  E = diag(-1/2,-1/2,1) E_33 / T'^3
def W(y0, r, th): e3 = E0(r)/Q(y0, r)**3; return [-e3/2, -e3/2, e3]    # E_11, E_22, E_33 (frame theta, phi, r)
dstep = mp.mpf(10)**(-12)
def pd(F, x, n): xp = list(x); xm = list(x); xp[n] += dstep; xm[n] -= dstep; return (F(*xp) - F(*xm))/(2*dstep)
def frame(y0, r, th):                                                  # e_j^mu, mu = (y0, r, theta), j = theta, r (the phi leg acts trivially on axisymmetric components)
    Th = Q(y0, r)/mp.sqrt(f(r)); tau = tau_of(y0, r)
    dT_r = pd(lambda rr: T(rr, tau), [r], 0)                           # at fixed t-h
    er = mp.sqrt(f(r))/Th; et = 1/(Th*r)
    return {'r': (er*(dT_r - Q(y0, r)*pd(lambda rr: h(rr, th), [r], 0)), er, mp.mpf(0)), 't': (et*(-Q(y0, r)*pd(lambda tt: h(r, tt), [th], 0)), mp.mpf(0), et)}
x = (mp.mpf('0.6'), mp.mpf('1.7'), mp.mpf('0.9'))
nodes, wts = zip(*[((1 + n)/2, w_/2) for n, w_ in mp.calculus.quadrature.GaussLegendre(mp.mp).calc_nodes(4, 160)])
def Xc(y0, r, th, c): return y0*sum(w_*W(y0*n, r, th)[c] for n, w_ in zip(nodes, wts))                                 # X = int_0^y0 W
def apply(j, F, y0, r, th): e = frame(y0, r, th)[j]; return sum(e[n]*pd(F, [y0, r, th], n) for n in range(3))
def comm(j, y0, r, th):                                                # [e_0, e_j] = c^0 e_0 + c^j e_j  (+ other leg)
    d0 = [pd(lambda s_: frame(s_, r, th)[j][n], [y0], 0) for n in range(3)]; e = frame(y0, r, th)
    cr, ct = d0[1]/e['r'][1], d0[2]/e['t'][2]; return d0[0] - cr*e['r'][0] - ct*e['t'][0], cr, ct
worst = 0
for j in ('r', 't'):
    for c in (0, 2):
        lhs = apply(j, lambda *p: Xc(*p, c), *x)
        def integrand(s_):
            c0, cr, ct = comm(j, s_, x[1], x[2]); a_ = (s_, x[1], x[2])
            return apply(j, lambda *p: W(*p)[c], *a_) + c0*W(*a_)[c] + cr*apply('r', lambda *p: Xc(*p, c), *a_) + ct*apply('t', lambda *p: Xc(*p, c), *a_)
        rhs = x[0]*sum(w_*integrand(x[0]*n) for n, w_ in zip(nodes, wts)) + frame(0, x[1], x[2])[j][0]*W(0, x[1], x[2])[c]
        worst = max(worst, abs(lhs - rhs)/(1 + abs(lhs)))
        print(f"     D_{j} X, component {('E_11','','E_33')[c]}: {mp.nstr(lhs, 12)}   formula (C.1): {mp.nstr(rhs, 12)}   initial term: {mp.nstr(frame(0, x[1], x[2])[j][0]*W(0, x[1], x[2])[c], 5)}")
report(f'(C.1) holds (largest relative difference {mp.nstr(worst, 3)})', worst < 1e-18)

# ------------------------------------------------------------------------------------------------------------------------------------------------------------
print('4. illustration: linearised Bianchi equations in a slab with reflecting walls, focusing waves of increasing frequency')
import numpy as np
def experiment(kmax, n=48, t=0.7):
    """d_t E = curl H, d_t H = -curl E, div E = div H = 0 on the torus, data with the parities of part 1 (walls y3 = 0, pi); exact solution in Fourier space"""
    k1 = np.fft.fftfreq(n, 1/n); K = np.array(np.meshgrid(k1, k1, k1, indexing='ij')); kk = np.sqrt((K**2).sum(0)); inv = np.where(kk > 0, 1/np.where(kk > 0, kk, 1), 0)
    kh = K*inv; Pr = np.eye(3)[:, :, None, None, None] - kh[:, None]*kh[None]                                          # projection orthogonal to k
    lev = np.array([[[eps(i, j, l) for l in N3] for j in N3] for i in N3])
    def TT(S): A = np.einsum('ip...,jq...,pq...->ij...', Pr, Pr, S); return A - Pr*np.einsum('ii...->...', A)/2
    cu = lambda S: 1j*np.einsum('ikl,k...,lj...->ij...', lev, K, S)                                                    # curl of a TT tensor is symmetric
    amp = np.where((kk >= 1) & (kk <= kmax), inv**2.5, 0)
    S0 = np.array([[1., .4, .7], [.4, -.3, .2], [.7, .2, -.7]]); S1 = np.array([[.2, -.5, .3], [-.5, .6, .8], [.3, .8, -.8]])
    phase = np.exp(-1j*(K[0]*np.pi + K[1]*np.pi + K[2]*0.9))                                                           # focus at distance 0.9 from the wall
    def par(S, sg):                                                                                                   # S -> (S + sg R^*S)/2, R the reflection y3 -> -y3
        ix = (-np.arange(n)) % n; T_ = S[:, :, :, :, ix].copy(); T_[2, :2] *= -1; T_[:2, 2] *= -1; return (S + sg*T_)/2
    E_, H_ = par(TT(S0[:, :, None, None, None]*amp*phase), 1), par(TT(S1[:, :, None, None, None]*amp*phase), -1)
    c, s_ = np.cos(kk*t), np.sin(kk*t)
    Et, Ht = c*E_ + s_*inv*cu(H_), c*H_ - s_*inv*cu(E_)                                                               # curl curl = |k|^2 on TT tensors
    XE, XH = s_*inv*E_ + (1 - c)*inv**2*cu(H_), s_*inv*H_ - (1 - c)*inv**2*cu(E_)
    real = lambda S: np.fft.ifftn(S, axes=(2, 3, 4)).real*n**3
    et, ht, xe, xh = map(real, (Et, Ht, XE, XH)); nrm = lambda a, q_: (np.mean((np.sum(a**2, axis=(0, 1)))**(q_/2)))**(1/q_)
    h1 = np.sqrt(sum(nrm(real(1j*K[m]*S), 2)**2 for m in N3 for S in (Et, Ht, E_, H_)) + nrm(et, 2)**2 + nrm(ht, 2)**2)
    dX = (np.mean(sum(np.sum(real(1j*K[m]*S)**2, axis=(0, 1)) for m in N3 for S in (XE, XH))**3))**(1/6)
    wall = max(np.abs(et[2, :2, :, :, 0]).max(), np.abs(ht[:2, :2, :, :, 0]).max(), np.abs(ht[2, 2, :, :, 0]).max())/np.abs(ht[2, :2, :, :, 0]).max()
    six = nrm(et, 6) + nrm(ht, 6) + nrm(real(E_), 6) + nrm(real(H_), 6)
    sup = lambda *a: max(np.sqrt((q_**2).sum(axis=(0, 1))).max() for q_ in a)
    return sup(et, ht, real(E_), real(H_))/h1, sup(xe, xh)/h1, dX/six, wall
rows = []
for kmax in (3, 6, 12, 22):
    rows.append(experiment(kmax)); r_ = rows[-1]
    print(f"     |k|<={kmax:2d}: sup|W|/|W|_H1 = {r_[0]:.3f}   sup|X|/|W|_H1 = {r_[1]:.3f}   |dX|_L6/(|W(t)|_L6+|W(0)|_L6) = {r_[2]:.3f}   E_3A,H_AB,H_33 at the wall (relative): {r_[3]:.0e}")
report('sup|W| is not controlled by the H^1 norm, sup|X| and |dX|_L6 are', rows[-1][0] > 1.5*rows[0][0] and max(r_[1] for r_ in rows) < 1.5*rows[0][1] and max(r_[2] for r_ in rows) < 1.5*rows[0][2])
report('the conditions E_3A = H_AB = H_33 = 0 persist at the wall', max(r_[3] for r_ in rows) < 1e-10)
print('PASS' if ok else 'FAIL'); raise SystemExit(0 if ok else 1)
