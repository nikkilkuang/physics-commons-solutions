"""Independent metric-jet test of the PC-007992 D=5 identities (reviewer code).

Builds, from scratch, the 5D Myers-Perry metric in Carter coordinates (Zhao-Lyu eq. (1)),
the Zhao-Lyu null frame, the linearized covariant Riemann tensor on Fourier-mode metric jets
h = exp(i(-w T + kP P + kw w)) htilde(r,y), the extreme Weyl variation (S3) with the
frame-variation term, and then tests whether the run's equation (448) (and the reconstruction
rows (451)) lie in the span of the linearized Ricci rows on 2D (r,y) jets at fixed labels.

All arithmetic is in GF(p) with p = 1 mod 4. Truncated bivariate series in (u,v)=(r-r0,y-y0).
Nothing here imports or reads the run's code.
"""
import sys, itertools, random
import numpy as np
import sympy as sp
from flint import nmod_mat

# ---------------------------------------------------------------- parameters
def parse():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--a', default='3'); ap.add_argument('--b', default='1'); ap.add_argument('--mu', default='20')
    ap.add_argument('--r0', default='5'); ap.add_argument('--y0', default='2')
    ap.add_argument('--om', default='2/7'); ap.add_argument('--kP', default='5/3'); ap.add_argument('--kw', default='-3/11')
    ap.add_argument('--K', type=int, default=9)
    ap.add_argument('--p', type=int, default=0)
    ap.add_argument('--test', default='448')
    ap.add_argument('--variant', default='')
    return ap.parse_args()

args = parse()
Q = sp.Rational
a, b, mu = Q(args.a), Q(args.b), Q(args.mu)
r0, y0 = Q(args.r0), Q(args.y0)
om, kP, kw = Q(args.om), Q(args.kP), Q(args.kw)
K = args.K

# ---------------------------------------------------------------- prime with needed square roots
def legendre(n, p):
    return pow(n % p, (p - 1) // 2, p)
def sqrtmod(n, p):
    n %= p
    if n == 0: return 0
    for x in range(1, p):
        if x * x % p == n: return x
    raise ValueError
def ratmod(q, p):
    q = sp.Rational(q)
    return int(q.p) % p * pow(int(q.q) % p, -1, p) % p

Y0 = (a**2 - y0**2) * (y0**2 - b**2) / y0**2
X0 = ((r0**2 + a**2) * (r0**2 + b**2) - mu * r0**2) / r0**2
assert Y0 > 0 and X0 > 0, (Y0, X0)
p = args.p
if not p:
    p = 20011
    while True:
        if sp.isprime(p) and p % 4 == 1 and legendre(ratmod(2 * Y0, p), p) == 1 and legendre(ratmod(2 * X0, p), p) == 1:
            break
        p += 1
IM = sqrtmod(p - 1, p)
print(f'p={p} i={IM} params a={a} b={b} mu={mu} r0={r0} y0={y0} labels om={om} kP={kP} kw={kw} K={K}', flush=True)

# ---------------------------------------------------------------- truncated bivariate series
MON = [(i, n - i) for n in range(K + 1) for i in range(n, -1, -1)]
IDX = {m: j for j, m in enumerate(MON)}
NM = len(MON)

def conv_matrix(s):
    C = np.zeros((NM, NM), dtype=np.int64)
    for n, (i, j) in enumerate(MON):
        for m, (k, l) in enumerate(MON):
            if k <= i and l <= j:
                C[n, m] = s[IDX[(i - k, j - l)]]
    return C

def smul(s, t):  # background x background
    return (conv_matrix(s) @ t) % p

def lmul(s, L):  # background series times linear series (NM x nunk)
    C = conv_matrix(s).astype(np.float64)
    return np.fmod(C @ L.astype(np.float64), p).astype(np.int64)

def sinv(s):
    s0 = int(s[0]) % p
    assert s0 != 0
    inv0 = pow(s0, -1, p)
    out = np.zeros(NM, dtype=np.int64)
    out[0] = inv0
    # solve s*out = 1 degree by degree
    for n, (i, j) in enumerate(MON):
        if n == 0: continue
        acc = 0
        for m, (k, l) in enumerate(MON):
            if k <= i and l <= j and (k, l) != (0, 0):
                acc += int(s[m]) * int(out[IDX[(i - k, j - l)]])
        out[n] = (-acc * inv0) % p
    return out

def ssqrt(s):
    s0 = int(s[0]) % p
    r = sqrtmod(s0, p)
    out = np.zeros(NM, dtype=np.int64); out[0] = r
    inv2r = pow(2 * r, -1, p)
    for n, (i, j) in enumerate(MON):
        if n == 0: continue
        acc = 0
        for m, (k, l) in enumerate(MON):
            if k <= i and l <= j and (k, l) != (0, 0) and (k, l) != (i, j):
                acc += int(out[m]) * int(out[IDX[(i - k, j - l)]])
        out[n] = ((int(s[n]) - acc) * inv2r) % p
    return out

def d_r(s):  # works for background (1D) and linear (2D) arrays
    out = np.zeros_like(s)
    for n, (i, j) in enumerate(MON):
        if i + 1 + j <= K:
            out[n] = (i + 1) * s[IDX[(i + 1, j)]]
    return out % p
def d_y(s):
    out = np.zeros_like(s)
    for n, (i, j) in enumerate(MON):
        if i + j + 1 <= K:
            out[n] = (j + 1) * s[IDX[(i, j + 1)]]
    return out % p

def const(c):
    s = np.zeros(NM, dtype=np.int64); s[0] = ratmod(c, p) if not isinstance(c, (int, np.integer)) else c % p
    return s

uS, vS = sp.symbols('u v')
rS, yS = sp.symbols('r y', positive=True)
def series_of(expr):
    """exact series of a rational function of r,y (sympy, rational coefficients) at (r0,y0)."""
    e = sp.together(sp.sympify(expr).subs({rS: r0 + uS, yS: y0 + vS}))
    num, den = sp.fraction(e)
    def poly_series(P):
        P = sp.Poly(sp.expand(P), uS, vS)
        s = np.zeros(NM, dtype=np.int64)
        for (i, j), c in P.terms():
            if i + j <= K:
                s[IDX[(i, j)]] = (s[IDX[(i, j)]] + ratmod(c, p)) % p
        return s
    return smul(poly_series(num), sinv(poly_series(den)))

# ---------------------------------------------------------------- background geometry
S2 = a**2 + b**2; c = a * b
Sig = rS**2 + yS**2
Xr = ((rS**2 + a**2) * (rS**2 + b**2) - mu * rS**2) / rS**2
Yy = (a**2 - yS**2) * (yS**2 - b**2) / yS**2
# coordinates (T, r, y, P, w); one-forms as coefficient lists
A1 = [1, 0, 0, yS**2, 0]
B1f = [1, 0, 0, -rS**2, 0]
Cf = [-(c / Sig) * (A1[k] / rS**2 + B1f[k] / yS**2) for k in range(5)]
Cf[4] += 1
dr_ = [0, 1, 0, 0, 0]; dy_ = [0, 0, 1, 0, 0]
gsym = sp.zeros(5, 5)
for i in range(5):
    for j in range(5):
        gsym[i, j] = (-(Xr / Sig) * A1[i] * A1[j] + Sig * (dr_[i] * dr_[j] / Xr + dy_[i] * dy_[j] / Yy)
                      + (Yy / Sig) * B1f[i] * B1f[j] + rS**2 * yS**2 * Cf[i] * Cf[j])
g = [[series_of(gsym[i, j]) for j in range(5)] for i in range(5)]

# inverse metric by Gauss-Jordan over series ring
def series_matrix_inverse(M):
    n = len(M)
    Aug = [[M[i][j].copy() for j in range(n)] + [const(int(i == j)) for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if int(Aug[r][col][0]) % p != 0)
        Aug[col], Aug[piv] = Aug[piv], Aug[col]
        inv = sinv(Aug[col][col])
        Aug[col] = [smul(inv, e) for e in Aug[col]]
        for r in range(n):
            if r != col:
                f = Aug[r][col].copy()
                Aug[r] = [(Aug[r][k] - smul(f, Aug[col][k])) % p for k in range(2 * n)]
    return [row[n:] for row in Aug]
ginv = series_matrix_inverse(g)
# check
for i in range(5):
    for j in range(5):
        s = sum(smul(g[i][k], ginv[k][j]) for k in range(5)) % p
        assert np.all(s[:NM] == const(int(i == j))), 'inverse'

def dcoord(s, k):  # background coordinate derivative (only r,y)
    if k == 1: return d_r(s)
    if k == 2: return d_y(s)
    return np.zeros_like(s)

dg = [[[dcoord(g[i][j], k) for k in range(5)] for j in range(5)] for i in range(5)]
Gam_low = [[[(dg[e][c_][bb] + dg[e][bb][c_] - dg[bb][c_][e]) * ratmod(Q(1, 2), p) % p
             for c_ in range(5)] for bb in range(5)] for e in range(5)]  # Gamma_{e b c}
Gam = [[[sum(smul(ginv[aa][e], Gam_low[e][bb][c_]) for e in range(5)) % p
         for c_ in range(5)] for bb in range(5)] for aa in range(5)]  # Gamma^a_{bc}

def riem_up(aa, bb, c_, d_):
    s = dcoord(Gam[aa][d_][bb], c_) - dcoord(Gam[aa][c_][bb], d_)
    for e in range(5):
        s = s + smul(Gam[aa][c_][e], Gam[e][d_][bb]) - smul(Gam[aa][d_][e], Gam[e][c_][bb])
    return s % p
Rup = {}
for aa, bb, c_, d_ in itertools.product(range(5), repeat=4):
    if c_ < d_:
        Rup[(aa, bb, c_, d_)] = riem_up(aa, bb, c_, d_)
def Rupf(aa, bb, c_, d_):
    if c_ == d_: return np.zeros(NM, dtype=np.int64)
    if c_ < d_: return Rup[(aa, bb, c_, d_)]
    return (-Rup[(aa, bb, d_, c_)]) % p
Rlow = {}
for aa, bb, c_, d_ in itertools.product(range(5), repeat=4):
    Rlow[(aa, bb, c_, d_)] = sum(smul(g[aa][e], Rupf(e, bb, c_, d_)) for e in range(5)) % p
# background Ricci check (valid to order K-2)
VALID = [n for n, (i, j) in enumerate(MON) if i + j <= K - 2]
for bb in range(5):
    for d_ in range(5):
        ric = sum(Rupf(aa, bb, aa, d_) for aa in range(5)) % p
        assert np.all(ric[VALID] == 0), ('background not Ricci flat', bb, d_)
print('background Ricci-flat to order', K - 2, flush=True)

# ---------------------------------------------------------------- frame
iM = IM
def cplx(re, im):  # series re + i im
    return (re + iM * im) % p
sq2Y = ssqrt((2 * series_of(Yy)) % p)
rs = series_of(rS); ys = series_of(yS)
Xs = series_of(Xr); Ys = series_of(Yy); Sigs = series_of(Sig)
inv = sinv
Lv = [smul(series_of(rS**2), inv(Xs)), const(-1), const(0), inv(Xs), series_of(c / (rS**2 * Xr))]
Nv = [smul(series_of(rS**2), inv(2 * Sigs % p)), smul(Xs, inv(2 * Sigs % p)), const(0), inv(2 * Sigs % p),
      series_of(c / (2 * rS**2 * Sig))]
def Epm(sign):
    ppm = cplx(rs, sign * ys)
    pref = inv(smul(ppm, sq2Y))
    comps = [series_of(-yS**2), const(0), (-sign * iM * Ys) % p, const(1), series_of(-c / yS**2)]
    return [smul(pref, x) for x in comps]
Ep, Em = Epm(1), Epm(-1)
E3 = [const(0), const(0), const(0), const(0), inv(smul(rs, ys))]
frame = {'L': Lv, 'N': Nv, '+': Ep, '-': Em, '3': E3}
def gdot(U, V):
    return sum(smul(smul(g[i][j], U[i]), V[j]) for i in range(5) for j in range(5)) % p
norms = {('L', 'N'): -1, ('+', '-'): 1, ('3', '3'): 1}
for x_, y_ in itertools.combinations_with_replacement('LN+-3', 2):
    val = gdot(frame[x_], frame[y_])
    want = norms.get((x_, y_), norms.get((y_, x_), 0))
    assert np.all(val == const(want)), ('frame', x_, y_)
print('frame normalized', flush=True)

def Rframe(A, B, C, Dd):
    s = np.zeros(NM, dtype=np.int64)
    for i, j, k, l in itertools.product(range(5), repeat=4):
        coef = smul(smul(A[i], B[j]), smul(C[k], Dd[l]))
        if np.any(coef):
            s = (s + smul(coef, Rlow[(i, j, k, l)])) % p
    return s
# alignment: boost weight 2 and 1 components vanish
for i_, j_ in itertools.product('+-3', repeat=2):
    assert np.all(Rframe(Lv, frame[i_], Lv, frame[j_])[VALID] == 0), 'bw2'
    for k_ in '+-3':
        assert np.all(Rframe(Lv, frame[i_], frame[j_], frame[k_])[VALID] == 0), 'bw1'
print('L aligned: boost weights +2,+1 vanish', flush=True)

# ---------------------------------------------------------------- perturbation
HDEG = K
HMON = [m for m in MON if m[0] + m[1] <= HDEG]
PAIRS = [(i, j) for i in range(5) for j in range(i, 5)]
NUNK = len(PAIRS) * len(HMON)
print('unknowns', NUNK, flush=True)
def unk(pair, m): return PAIRS.index(pair) * len(HMON) + HMON.index(m)
h = [[None] * 5 for _ in range(5)]
for (i, j) in PAIRS:
    L_ = np.zeros((NM, NUNK), dtype=np.int64)
    for m in HMON:
        L_[IDX[m], unk((i, j), m)] = 1
    h[i][j] = L_; h[j][i] = L_
phase = [ratmod(-om, p) * iM % p, 0, 0, ratmod(kP, p) * iM % p, ratmod(kw, p) * iM % p]  # i*phi_mu
def Dlin(L_, k):  # derivative of phase-carrying linear series
    out = phase[k] * L_ % p
    if k == 1: out = (out + d_r(L_)) % p
    if k == 2: out = (out + d_y(L_)) % p
    return out
Z0 = np.zeros((NM, NUNK), dtype=np.int64)

def linearized(hh):
    dh = [[[Dlin(hh[i][j], k) for k in range(5)] for j in range(5)] for i in range(5)]
    half = ratmod(Q(1, 2), p)
    dGl = [[[(dh[e][c_][bb] + dh[e][bb][c_] - dh[bb][c_][e]) * half % p for c_ in range(5)] for bb in range(5)] for e in range(5)]
    dG = [[[None] * 5 for _ in range(5)] for _ in range(5)]
    for aa in range(5):
        for bb in range(5):
            for c_ in range(bb, 5):
                s = Z0.copy()
                for e in range(5):
                    s = s + lmul(ginv[aa][e], dGl[e][bb][c_])
                    # - g^{af} h_{fe} Gamma^e_{bc}
                    for f in range(5):
                        coef = smul(ginv[aa][f], Gam[e][bb][c_])
                        if np.any(coef):
                            s = s - lmul(coef, hh[f][e])
                dG[aa][bb][c_] = s % p; dG[aa][c_][bb] = dG[aa][bb][c_]
    dRup = {}
    for aa, bb in itertools.product(range(5), repeat=2):
        for c_, d_ in itertools.combinations(range(5), 2):
            s = Dlin(dG[aa][d_][bb], c_) - Dlin(dG[aa][c_][bb], d_)
            for e in range(5):
                s = s + lmul(Gam[e][d_][bb], dG[aa][c_][e]) + lmul(Gam[aa][c_][e], dG[e][d_][bb]) \
                      - lmul(Gam[e][c_][bb], dG[aa][d_][e]) - lmul(Gam[aa][d_][e], dG[e][c_][bb])
            dRup[(aa, bb, c_, d_)] = s % p
    def dRupf(aa, bb, c_, d_):
        if c_ == d_: return Z0
        if c_ < d_: return dRup[(aa, bb, c_, d_)]
        return (-dRup[(aa, bb, d_, c_)]) % p
    ric = {}
    for bb in range(5):
        for d_ in range(bb, 5):
            ric[(bb, d_)] = sum(dRupf(aa, bb, aa, d_) for aa in range(5)) % p
    return dRupf, ric

def omega_components(hh, dRupf, Lvec, Nvec):
    # Omega_ij = dR_abcd L^a E_i^b L^c E_j^d + 1/2 h_LL [R(N,Ei,L,Ej)+R(L,Ei,N,Ej)]  (Zhao-Lyu (S3))
    # dR_abcd = h_ae R^e_bcd + g_ae dR^e_bcd
    hL = [sum(lmul(Lvec[aa], hh[aa][e]) for aa in range(5)) % p for e in range(5)]
    Lflat = [sum(smul(Lvec[aa], g[aa][e]) for aa in range(5)) % p for e in range(5)]
    hLL = sum(lmul(Lvec[e], hL[e]) for e in range(5)) % p
    Xb = {}
    for bb, c_, d_ in itertools.product(range(5), repeat=3):
        s = Z0.copy()
        if c_ != d_:
            for e in range(5):
                s = s + lmul(Rupf(e, bb, c_, d_), hL[e]) + lmul(Lflat[e], dRupf(e, bb, c_, d_))
        Xb[(bb, c_, d_)] = s % p
    Yb = {}
    for bb, d_ in itertools.product(range(5), repeat=2):
        Yb[(bb, d_)] = sum(lmul(Lvec[c_], Xb[(bb, c_, d_)]) for c_ in range(5)) % p
    out = {}
    for (I_, J_) in [('+', '+'), ('-', '-'), ('+', '3'), ('-', '3'), ('3', '3')]:
        Ei, Ej = frame[I_], frame[J_]
        s = Z0.copy()
        for bb, d_ in itertools.product(range(5), repeat=2):
            coef = smul(Ei[bb], Ej[d_])
            if np.any(coef):
                s = s + lmul(coef, Yb[(bb, d_)])
        bgc = (Rframe(Nvec, Ei, Lvec, Ej) + Rframe(Lvec, Ei, Nvec, Ej)) * ratmod(Q(1, 2), p) % p
        s = s + lmul(bgc, hLL)
        out[I_ + J_] = s % p
    return out


def cseries(expr):
    e = sp.together(sp.expand(sp.sympify(expr)))
    re, im = e.as_real_imag()
    return cplx(series_of(sp.together(re)), series_of(sp.together(im)))

# ---------------------------------------------------------------- angular operators (Zhao-Lyu (S6)-(S11))
I5 = sp.eye(5)
Xi = sp.diag(2, -2, 1, -1, 0)
M0 = sp.Matrix([[0, 0, 2, 0, 0], [0, 0, 0, 2, 0], [-1, 0, 0, 0, Q(3, 2)], [0, -1, 0, 0, Q(3, 2)], [0, 0, -2, -2, 0]])
def comm(A_, B_): return A_ * B_ - B_ * A_
SS = a**2 + b**2
Ya = Yy; Yap = sp.diff(Ya, yS)
Wy = -om * yS**2 - kP + c * kw / yS**2
d33 = -Wy**2 / Ya - SS * om**2 - 2 * kP * om - (kw**2 + 3 * SS) / yS**2 - 3 * c**2 / yS**4
if 'd33alt' in args.variant:
    d33 = -Wy**2 / Ya - SS * om**2 - 2 * kP * om - kw**2 / yS**2 + 3 * SS / yS**2 - 3 * c**2 / yS**4
G0a = Ya / (2 * yS**2) - Yap**2 / (4 * Ya)
G1a = Wy * Yap / Ya + 2 * c * kw / yS**3 + 4 * om * yS
sY2 = sq2Y * ratmod(Q(1, 2), p) % p   # sqrt(Y/2)
# alpha1 = s*M0 ; terms: list of (scalar expr, matrix, power of s)
alpha1_t = [(1, M0, 1)]
alpha0_t = [(c / yS**2, 6 * I5 - 2 * Xi**2, 0), (kw / yS, Xi, 0),
            (Q(1, 2) * (1 / yS + Yap / (2 * Ya)), M0, 1),
            (Q(1, 2) * (1 / yS - Yap / (2 * Ya)), comm(Xi**2, M0), 1),
            (Wy / Ya, comm(Xi, M0), 1)]
beta1_t = [(Yap + Ya / yS, I5, 0), (-2 * c / yS**2, M0, 1)]
beta0_t = [(d33 - 3 * Ya / yS**2, I5, 0), (G0a + Ya / (2 * yS**2), Xi**2, 0), (G1a, Xi, 0),
           (-Ya / 2 / yS**2, M0 * M0, 0),
           (c / yS**2 * (1 / yS - Yap / (2 * Ya)), M0, 1), (c / yS**2 * (1 / yS + Yap / (2 * Ya)), comm(Xi**2, M0), 1),
           (-2 / yS**2 * (c * Wy / Ya + kw), comm(Xi, M0), 1)]
def build(terms):
    Mx = [[np.zeros(NM, dtype=np.int64) for _ in range(5)] for _ in range(5)]
    for expr, mat, spow in terms:
        ser = series_of(sp.together(sp.sympify(expr)))
        if spow: ser = smul(ser, sY2)
        for i in range(5):
            for j in range(5):
                if mat[i, j] != 0:
                    Mx[i][j] = (Mx[i][j] + smul(const(sp.Rational(mat[i, j])), ser)) % p
    return Mx
alpha1 = build(alpha1_t); alpha0 = build(alpha0_t); beta1 = build(beta1_t); beta0 = build(beta0_t)
YaS = series_of(Ya)

def vadd(*Vs):
    return [sum(V[i] for V in Vs) % p for i in range(5)]
def vscale(cst, V):
    cc = ratmod(cst, p) if not isinstance(cst, (int, np.integer)) else cst % p
    return [cc * Vi % p for Vi in V]
def radmul(f, V): return [lmul(f, Vi) for Vi in V]
def matop(Mx, V): return [sum(lmul(Mx[i][j], V[j]) for j in range(5)) % p for i in range(5)]
def dyv(V): return [d_y(Vi) for Vi in V]
def Dx(V): return [(p - IM) * d_r(Vi) % p for Vi in V]   # D_x = -i d/dr
def Fop(V): return vadd(matop(alpha1, dyv(V)), matop(alpha0, V))
def J1op(V): return vadd(radmul(YaS, dyv(dyv(V))), matop(beta1, dyv(V)), matop(beta0, V))

# ---------------------------------------------------------------- radial coefficients of (448), x = i r
xs = sp.I * rS
Sst = a**2 + b**2 - mu
Yr = Sst - xs**2 - c**2 / xs**2
Yrp = -2 * xs + 2 * c**2 / xs**3          # dY/dx
Br = -om * xs**2 - kP + c * kw / xs**2
f0 = -2 * c / xs**2 + 2 * kw / xs
B1r = -2 / xs - Br / Yr
zr = Q(4, 3) * (4 * c / xs - kw)
c12 = 11 if 'G11' in args.variant else 12
Grad = -3 * kw / xs + c12 * c / xs**2
Gpr = sp.diff(Grad, rS) / sp.I            # d/dx = (1/i) d/dr
b0 = (-Sst * om**2 - 2 * kP * om - (Br - Yrp)**2 / Yr + (2 * Yr - kw**2 - 3 * Sst) / xs**2
      - 3 * c**2 / xs**4 + 4 * c * kw / xs**3 + 8 * om * xs)
R = {name: cseries(e) for name, e in dict(x=xs, invx=1 / xs, Y=Yr, Yp=Yrp, B=Br, f0=f0, B1=B1r, z=zr, Grad=Grad, Gp=Gpr,
                                         b0=b0, pre2=2 * xs**2 / (3 * Yr), invY=1 / Yr, YpYx=Yrp + Yr / xs,
                                         twoc_x2=2 * c / xs**2, P3c=1 / xs - Yrp / Yr + Br / Yr, P3d=1 / xs + Br / Yr,
                                         Yhalf=Yr / 2).items()}

def Aop(V): return radmul(R['invY'], vadd(Fop(V), vscale(-1, radmul(R['f0'], V))))
def Gop(V): return vadd(Fop(V), radmul(R['Grad'], V))
def P2op(V):
    inner = vadd(radmul(R['Y'], Dx(Dx(V))), radmul(R['YpYx'], Dx(V)), radmul(R['b0'], V),
                 vscale(-1, J1op(V)), vscale(-(mu * om**2), V),
                 vscale(-1, radmul(R['twoc_x2'], vadd(Fop(V), vscale(-1, radmul(R['f0'], V))))))
    return radmul(R['pre2'], inner)
def P3op(V, P2V=None):
    if P2V is None: P2V = P2op(V)
    return vadd(vscale(-1, Dx(V)), vscale(Q(3, 2), Dx(P2V)), radmul(R['P3c'], V),
                vscale(Q(3, 2), radmul(R['z'], Aop(V))), vscale(Q(3, 2), radmul(R['P3d'], P2V)))
def E448(U):
    P3U = P3op(U)
    t1 = Gop(vadd(Dx(P3U), vscale(-1, radmul(R['B1'], P3U))))
    t2 = radmul(R['Gp'], P3U)
    t3 = Gop(Gop(Aop(U)))
    return vadd(t1, vscale(-1, t2), vscale(-1, t3))

def rank(rows):
    if len(rows) == 0: return 0
    M_ = np.array(rows, dtype=np.int64) % p
    return nmod_mat(M_.tolist(), p).rank()

def rows_at(L_, maxorder):
    return [L_[n] for n, (i, j) in enumerate(MON) if i + j <= maxorder]

DGEX = {}
for A_, B_ in PAIRS:
    for cc, var in ((1, rS), (2, yS)):
        DGEX[(A_, B_, cc)] = series_of(sp.together(sp.diff(gsym[A_, B_], var)))

def gauge_vector(seed=1):
    rng = random.Random(seed)
    xi = []
    for cc in range(5):
        s = np.zeros(NM, dtype=np.int64)
        for n, (i, j) in enumerate(MON):
            if i + j <= K: s[n] = rng.randrange(p)
        xi.append(s)
    hg = [[None] * 5 for _ in range(5)]
    for A_, B_ in PAIRS:
        s = np.zeros(NM, dtype=np.int64)
        for cc in range(5):
            if cc in (1, 2):
                s = s + smul(xi[cc], DGEX[(A_, B_, cc)])
            Da = (phase[A_] * xi[cc] + dcoord(xi[cc], A_)) % p
            Db = (phase[B_] * xi[cc] + dcoord(xi[cc], B_)) % p
            s = s + smul(g[cc][B_], Da) + smul(g[A_][cc], Db)
        hg[A_][B_] = s % p
    vec = np.zeros(NUNK, dtype=np.int64)
    for (A_, B_) in PAIRS:
        for m in HMON:
            vec[unk((A_, B_), m)] = hg[A_][B_][IDX[m]]
    return vec

if __name__ == '__main__':
    import time
    t0 = time.time()
    dRupf, ric = linearized(h)
    print('linearized done', round(time.time() - t0, 1), 's', flush=True)
    ricrows = []
    for key in ric:
        ricrows += rows_at(ric[key], K - 2)
    rR = rank(ricrows)
    print('Ricci rows', len(ricrows), 'rank', rR, flush=True)
    Lvec, Nvec = (Nv, Lv) if 'opposite' in args.variant else (Lv, Nv)
    if 'opposite' in args.variant:
        # use the other principal direction with rescaled N so that L.N=-1 still holds; frame E unchanged
        pass
    Om = omega_components(h, dRupf, Lvec, Nvec)
    print('Omega done', round(time.time() - t0, 1), 's', flush=True)
    gv = gauge_vector()
    for kname, L_ in Om.items():
        vals = (np.array(rows_at(L_, K - 2)) @ gv) % p
        assert np.all(vals == 0), ('Omega not gauge invariant', kname)
    for key in ric:
        assert np.all((np.array(rows_at(ric[key], K - 2)) @ gv) % p == 0), 'Ricci on gauge'
    print('gauge invariance of Omega and Ricci verified on a random gauge jet', flush=True)
    # Omega itself is not in the Ricci span (sanity)
    omrows = []
    for kname in ['++', '--', '+3', '-3', '33']:
        omrows += rows_at(Om[kname], 0)
    print('Omega values at p: rank gain over Ricci', rank(ricrows + omrows) - rR, '(expect 5)', flush=True)
    U = [lmul(R['Yhalf'], Om[kname]) for kname in ['++', '--', '+3', '-3', '33']]
    if args.test in ('448', 'all'):
        E = E448(U)
        print('E448 done', round(time.time() - t0, 1), 's', flush=True)
        trows = []
        for comp in E:
            trows += rows_at(comp, K - 7)
        gain = rank(ricrows + trows) - rR
        print(f'(448) rows: {len(trows)} (orders<= {K-7}); rank gain over Ricci span = {gain}  (0 means (448) holds on all vacuum jets)', flush=True)
        print('(448) rows on gauge jet zero:', bool(np.all((np.array(trows) @ gv) % p == 0)), flush=True)
        print('(448) rows nonzero as functionals:', rank(trows), flush=True)

# ---------------------------------------------------------------- Theorem 104 rows (451)-(452)
def radial_carter():
    Yx = Yr; Ypx = Yrp
    sx = sp.sqrt(Yx / 2)  # placeholder symbolic; we use series below
    d33x = -Br**2 / Yx - Sst * om**2 - 2 * kP * om - (kw**2 + 3 * Sst) / xs**2 - 3 * c**2 / xs**4
    G0x = Yx / (2 * xs**2) - Ypx**2 / (4 * Yx)
    G1x = Br * Ypx / Yx + 2 * c * kw / xs**3 + 4 * om * xs
    b1_t = [(Ypx + Yx / xs, I5, 0), (-2 * c / xs**2, M0, 1)]
    b0_t = [(d33x - 3 * Yx / xs**2, I5, 0), (G0x + Yx / (2 * xs**2), Xi**2, 0), (G1x, Xi, 0),
            (-Yx / 2 / xs**2, M0 * M0, 0),
            (c / xs**2 * (1 / xs - Ypx / (2 * Yx)), M0, 1), (c / xs**2 * (1 / xs + Ypx / (2 * Yx)), comm(Xi**2, M0), 1),
            (-2 / xs**2 * (c * Br / Yx + kw), comm(Xi, M0), 1)]
    # sqrt(Y/2) with Y = X(r) real positive: series
    sYr = ssqrt(smul(cseries(Yx), const(Q(1, 2))))
    def buildc(terms):
        Mx = [[np.zeros(NM, dtype=np.int64) for _ in range(5)] for _ in range(5)]
        for expr, mat, spow in terms:
            ser = cseries(expr)
            if spow: ser = smul(ser, sYr)
            for i in range(5):
                for j in range(5):
                    if mat[i, j] != 0:
                        Mx[i][j] = (Mx[i][j] + smul(const(sp.Rational(mat[i, j])), ser)) % p
        return Mx
    return buildc(b1_t), buildc(b0_t), sYr
RB1, RB0, sYr = radial_carter()
D0 = [const(1), const(1), sYr, sYr, const(1)]
D0inv = [const(1), const(1), sinv(sYr), sinv(sYr), const(1)]

def slot_apply(f):
    """calJ f = D0^{-1}(J_x - lambda) D0 f ; f = list of 5 slots, each an angular 5-vector."""
    g_ = [radmul(D0[s], f[s]) for s in range(5)]
    dg_ = [Dx(g_[s]) for s in range(5)]
    ddg = [Dx(dg_[s]) for s in range(5)]
    out = []
    for s in range(5):
        acc = radmul(R['Y'], ddg[s])
        for t in range(5):
            if np.any(RB1[s][t]): acc = vadd(acc, radmul(RB1[s][t], dg_[t]))
            if np.any(RB0[s][t]): acc = vadd(acc, radmul(RB0[s][t], g_[t]))
        acc = radmul(D0inv[s], acc)
        lam = vadd(J1op(f[s]), vscale(mu * om**2, f[s]))
        out.append(vadd(acc, vscale(-1, lam)))
    return out

def SW_rows(U):
    zero = [np.zeros_like(U[0]) for _ in range(5)]
    P2U = P2op(U)
    P3U = P3op(U, P2U)
    H1 = vadd(Dx(P3U), vscale(-1, radmul(R['B1'], P3U)), vscale(-1, Gop(Aop(U))))
    x4 = cseries(xs**4 / (24 * c))
    inner = vadd(Dx(H1), vscale(-1, radmul(R['B1'], H1)), radmul(cseries(2 / xs), H1), vscale(-1, radmul(R['Gp'], Aop(U))))
    v = radmul(x4, inner)
    Z = vadd(P2U, radmul(R['z'], v))
    Jf = slot_apply([U, zero, v, zero, Z])
    vm = radmul(cseries(-2 * xs**2 / (3 * Yr)), Jf[2])
    Jf2 = slot_apply([U, zero, v, vm, Z])
    um = radmul(cseries(xs**2 / Yr), Jf2[4])
    return dict(u=U, um=um, v=v, vm=vm, Z=Z)

if __name__ == '__main__' and args.test in ('104', 'all'):
    # structural checks quoted in Sec. 104: +3 row has no -- term and coefficient 3Y/(2x^2) on -3; 33 row coefficient -Y/x^2 on --
    print('struct: RB0[+3][--]==0', not np.any(RB0[2][1]), ' RB1[+3][-3]==0', not np.any(RB1[2][3]), ' RB1[33][--]==0', not np.any(RB1[4][1]), flush=True)
    SW = SW_rows(U)
    print('SW done', round(time.time() - t0, 1), 's', flush=True)
    E2 = []
    for (A_, B_) in PAIRS:
        for m in HMON:
            if m[0] + m[1] <= 2:
                e = np.zeros(NUNK, dtype=np.int64); e[unk((A_, B_), m)] = 1; E2.append(e)
    base2 = rank(ricrows + E2)
    allrows = []
    for name in ['u', 'um', 'v', 'vm', 'Z']:
        rows = [comp[0] for comp in SW[name]]   # value at the point
        allrows += rows
        g_ = rank(ricrows + E2 + rows) - base2
        gz = bool(np.all((np.array(rows) @ gv) % p == 0))
        print(f'slot {name}: rank gain over Ricci+2-jets = {g_} (0 = order two on vacuum); zero on gauge: {gz}', flush=True)
    print('25 SW rows: rank on vacuum jets (gain over Ricci) =', rank(ricrows + allrows) - rR, '(25 = C invertible)', flush=True)
    # gauge-invariant order-2 content available: rank of 2-jet functionals modulo Ricci, minus gauge 2-jet directions
    print('done', round(time.time() - t0, 1), 's', flush=True)

def T_rows(dRupf):
    """corrected curvature quotient at p: phi(dR_c) with dR_c = dR_abcd - 1/2 sum_slots h_x^e R_..e.. ,
    phi annihilating the orbit generated by translations X^e d_e R and Lorentz rotations."""
    comps = list(itertools.product(range(5), repeat=4))
    R0 = {cc: int(Rlow[cc][0]) for cc in comps}
    G0 = [[int(g[i][j][0]) for j in range(5)] for i in range(5)]
    Gi0 = [[int(ginv[i][j][0]) for j in range(5)] for i in range(5)]
    gens = []
    half_ = ratmod(Q(1, 2), p)
    for f_ in range(5):
        dG = [[int(dcoord(g[x][y], f_)[0]) for y in range(5)] for x in range(5)]
        Mu = [[sum(dG[x][y] * Gi0[y][e] for y in range(5)) % p for e in range(5)] for x in range(5)]  # (d_f g g^-1)_x^e
        vec = []
        for (i, j, k, l) in comps:
            s = int(dcoord(Rlow[(i, j, k, l)], f_)[0])
            corr = 0
            for e in range(5):
                corr += Mu[i][e] * R0[(e, j, k, l)] + Mu[j][e] * R0[(i, e, k, l)] + Mu[k][e] * R0[(i, j, e, l)] + Mu[l][e] * R0[(i, j, k, e)]
            vec.append((s - half_ * corr) % p)
        gens.append(vec)
    # rotation with lowered antisymmetric generator A_{xf} = delta.. ; A_x^e = A_{xf} g^{fe}
    for s_, t_ in itertools.combinations(range(5), 2):
        Al = [[0] * 5 for _ in range(5)]; Al[s_][t_] = 1; Al[t_][s_] = -1
        Au = [[sum(Al[x][f] * Gi0[f][e] for f in range(5)) % p for e in range(5)] for x in range(5)]
        vec = []
        for (i, j, k, l) in comps:
            s = 0
            for e in range(5):
                s += Au[i][e] * R0[(e, j, k, l)] + Au[j][e] * R0[(i, e, k, l)] + Au[k][e] * R0[(i, j, e, l)] + Au[l][e] * R0[(i, j, k, e)]
            vec.append(s % p)
        gens.append(vec)
    Gm = nmod_mat(gens, p)
    print('orbit rank (translations + rotations)', Gm.rank(), flush=True)
    X_, nullity = Gm.nullspace()
    phis = [[int(X_[i, j]) for i in range(625)] for j in range(nullity)]
    half = ratmod(Q(1, 2), p)
    # h_x^e at p as linear rows: hup[x][e] = sum_f h_{xf} g^{fe}
    hup = [[sum(Gi0[f][e] * h[x][f][0] for f in range(5)) % p for e in range(5)] for x in range(5)]
    base = []
    for (i, j, k, l) in comps:
        s = np.zeros(NUNK, dtype=np.int64)
        if k != l:
            for e in range(5):
                s = s + int(Rupf(e, j, k, l)[0]) * h[i][e][0] + G0[i][e] * dRupf(e, j, k, l)[0]
        corr = np.zeros(NUNK, dtype=np.int64)
        for e in range(5):
            corr = corr + hup[i][e] * R0[(e, j, k, l)] + hup[j][e] * R0[(i, e, k, l)] + hup[k][e] * R0[(i, j, e, l)] + hup[l][e] * R0[(i, j, k, e)]
        base.append((s - half * (corr % p)) % p)
    B = np.array(base, dtype=np.int64)
    T_rows.base = B; T_rows.gens = np.array(gens, dtype=np.int64)
    return [(np.array(ph, dtype=np.int64) @ B) % p for ph in phis]

if __name__ == '__main__' and args.test in ('104', 'all'):
    Tr = T_rows(dRupf)
    print('T rows', len(Tr), 'rank on vacuum jets =', rank(ricrows + Tr) - rR, flush=True)
    print('SW+T joint rank on vacuum =', rank(ricrows + allrows + Tr) - rR, flush=True)
    print('T rows zero on gauge:', bool(np.all((np.array(Tr) @ gv) % p == 0)), flush=True)

if __name__ == '__main__' and args.test in ('104', 'all') and args.variant.startswith('save:'):
    out = args.variant.split(':', 1)[1]
    Rm = nmod_mat((np.array(ricrows) % p).tolist(), p)
    Nsp, nul = Rm.nullspace()
    Nn = np.array([[int(Nsp[i, j]) for j in range(nul)] for i in range(NUNK)], dtype=np.int64)
    Tc = np.fmod(T_rows.base.astype(np.float64) @ Nn.astype(np.float64), p).astype(np.int64) if False else (T_rows.base % p).dot(Nn) % p
    SWv = (np.array(allrows, dtype=np.int64) % p).dot(Nn) % p
    np.savez(out, Tc=Tc, SW=SWv, gens=T_rows.gens, p=p)
    print('saved', out, Tc.shape, SWv.shape, flush=True)

def gauge_matrix():
    """columns: K-jets of L_xi g for xi = e^{i phi} * monomial e_cc (all monomials deg <= K)."""
    cols = []
    for cc in range(5):
        for m in MON:
            xi = [np.zeros(NM, dtype=np.int64) for _ in range(5)]
            xi[cc][IDX[m]] = 1
            vec = np.zeros(NUNK, dtype=np.int64)
            for A_, B_ in PAIRS:
                s = np.zeros(NM, dtype=np.int64)
                if cc in (1, 2):
                    s = s + smul(xi[cc], DGEX[(A_, B_, cc)])
                Da = (phase[A_] * xi[cc] + dcoord(xi[cc], A_)) % p
                Db = (phase[B_] * xi[cc] + dcoord(xi[cc], B_)) % p
                s = (s + smul(g[cc][B_], Da) + smul(g[A_][cc], Db)) % p
                for mm in HMON:
                    vec[unk((A_, B_), mm)] = s[IDX[mm]]
            cols.append(vec)
    return np.array(cols, dtype=np.int64).T

def param_matrix():
    cols = []
    aS, bS, muS = sp.symbols('aS bS muS')
    Xg = ((rS**2 + aS**2) * (rS**2 + bS**2) - muS * rS**2) / rS**2
    Yg = (aS**2 - yS**2) * (yS**2 - bS**2) / yS**2
    Ag = [1, 0, 0, yS**2, 0]; Bg = [1, 0, 0, -rS**2, 0]
    Cg = [-(aS * bS / Sig) * (Ag[k] / rS**2 + Bg[k] / yS**2) for k in range(5)]; Cg[4] += 1
    gg = sp.zeros(5, 5)
    for i in range(5):
        for j in range(5):
            gg[i, j] = (-(Xg / Sig) * Ag[i] * Ag[j] + Sig * (dr_[i] * dr_[j] / Xg + dy_[i] * dy_[j] / Yg)
                        + (Yg / Sig) * Bg[i] * Bg[j] + rS**2 * yS**2 * Cg[i] * Cg[j])
    for par in (muS, aS, bS):
        vec = np.zeros(NUNK, dtype=np.int64)
        for A_, B_ in PAIRS:
            s = series_of(sp.together(sp.diff(gg[A_, B_], par).subs({aS: a, bS: b, muS: mu})))
            for mm in HMON:
                vec[unk((A_, B_), mm)] = s[IDX[mm]]
        cols.append(vec)
    return np.array(cols, dtype=np.int64).T

if __name__ == '__main__' and args.test == '450':
    wrows = []
    for kname in ['++', '--', '+3', '-3', '33']:
        wrows += rows_at(Om[kname], K - 2)
    Mrows = nmod_mat((np.array(ricrows + wrows) % p).tolist(), p)
    Nsp, nul = Mrows.nullspace()
    NW = np.array([[int(Nsp[i, j]) for j in range(nul)] for i in range(NUNK)], dtype=np.int64)
    print('vacuum jets with W-jets(<=K-2)=0: dim', nul, flush=True)
    Gm = gauge_matrix(); Pm = param_matrix()
    print('param jets: W rows vanish:', bool(np.all((np.array(wrows) @ Pm) % p == 0)), ' Ricci vanish:', bool(np.all((np.array(ricrows) @ Pm) % p == 0)), flush=True)
    for dproj in (2, 3, 4, 5):
        sel = [unk(pr, m) for pr in PAIRS for m in HMON if m[0] + m[1] <= dproj]
        def rk(M): return rank(M[sel, :].T) if M.shape[1] else 0
        rG = rk(Gm); rKW = rk(NW); rsum = rk(np.hstack([NW, Gm])); rGP = rk(np.hstack([Gm, Pm])); rall = rk(np.hstack([NW, Gm, Pm]))
        print(f'proj to {dproj}-jets: dim gauge={rG}, dim kerW={rKW}, excess of kerW over gauge={rsum - rG}, over gauge+params={rall - rGP} (params add {rGP - rG})', flush=True)

if __name__ == '__main__' and args.test == '450':
    # zero labels: gauges xi = x^alpha K_beta (alpha, beta cyclic) give stationary h = dx^alpha (.) K_beta^flat
    extra = []
    for al in (0, 3, 4):
        for be in (0, 3, 4):
            vec = np.zeros(NUNK, dtype=np.int64)
            for A_, B_ in PAIRS:
                s = np.zeros(NM, dtype=np.int64)
                if A_ == al: s = s + g[B_][be]
                if B_ == al: s = s + g[A_][be]
                for mm in HMON:
                    vec[unk((A_, B_), mm)] = s[IDX[mm]] % p
            extra.append(vec)
    Em_ = np.array(extra, dtype=np.int64).T
    print('linear-cyclic gauges: Ricci vanish', bool(np.all((np.array(ricrows) @ Em_) % p == 0)), ' W vanish', bool(np.all((np.array(wrows) @ Em_) % p == 0)), flush=True)
    for dproj in (2, 3, 4, 5):
        sel = [unk(pr, m) for pr in PAIRS for m in HMON if m[0] + m[1] <= dproj]
        def rk(M): return rank(M[sel, :].T)
        base_ = np.hstack([Gm, Pm, Em_]) if not any(phase) else Gm
        print(f'proj {dproj}: excess of kerW over gauge(+params+linear-cyclic gauges if labels 0) = {rk(np.hstack([NW, base_])) - rk(base_)}', flush=True)

if __name__ == '__main__' and args.test == '466':
    import json
    terms = json.load(open(args.variant))
    xser = R['x']; xinv = R['invx']; Yser = R['Y']; Yinv = R['invY']
    def spow(base, inv_, n):
        s = const(1)
        for _ in range(abs(n)): s = smul(s, base if n > 0 else inv_)
        return s
    cache_x = {}; cache_Y = {}
    groups = {}
    cm, km, omm, pm = ratmod(c, p), ratmod(kw, p), ratmod(om, p), ratmod(kP, p)
    for j, ix, num, den in terms:
        ax, aY, ac, ak, anu, aell, aom, ap = ix
        sc = num % p * pow(den % p, -1, p) % p
        sc = sc * pow(cm, ac, p) * pow(km, ak, p) * pow(omm, aom, p) * pow(pm, ap, p) % p
        if ax not in cache_x: cache_x[ax] = spow(xser, xinv, ax)
        if aY not in cache_Y: cache_Y[aY] = spow(Yser, Yinv, aY)
        ser = smul(cache_x[ax], cache_Y[aY]) * sc % p
        key = (j, anu, aell)
        groups[key] = (groups.get(key, 0) + ser) % p
    print('operator groups (j,nu-power,ell-power):', len(groups), flush=True)
    ellshift = (a**2 + b**2) * om**2 + 2 * kP * om
    def ellop(V): return vadd(J1op(V), vscale(ellshift, V))
    DxU = [U]
    for j in range(1, 11): DxU.append(Dx(DxU[-1]))
    cacheL = {}
    def Lpow(j, h):
        if (j, h) not in cacheL:
            cacheL[(j, h)] = DxU[j] if h == 0 else ellop(Lpow(j, h - 1))
        return cacheL[(j, h)]
    cacheF = {}
    def FL(j, g, h):
        if (j, g, h) not in cacheF:
            cacheF[(j, g, h)] = Lpow(j, h) if g == 0 else Fop(FL(j, g - 1, h))
        return cacheF[(j, g, h)]
    E = [np.zeros_like(U[0]) for _ in range(5)]
    for (j, g_, hh), ser in sorted(groups.items()):
        V = FL(j, g_, hh)
        E = vadd(E, radmul(ser, V))
    print('E466 done', round(time.time() - t0, 1), 's', flush=True)
    trows = []
    for comp in E: trows += rows_at(comp, K - 12)
    print(f'(466) rows {len(trows)}; rank gain over Ricci span = {rank(ricrows + trows) - rR} (0 = holds on all vacuum jets); nonzero functionals rank {rank(trows)}', flush=True)
    print('(466) zero on gauge:', bool(np.all((np.array(trows) @ gv) % p == 0)), flush=True)
