"""(I1) and (I2) on a local patch with generic (non-symmetric, non-DEC) one-sided data.
 a) collar change of (I1): R, J differences and the constant 16/27
 b) lambda(1-lambda) <= phi
 c) corner smoothing: E_0, E_1 relative to (sigma phi_sigma + sigma)  -> must stay bounded as sigma -> 0
Independent of the author's code: constraints are evaluated from coordinate components (constraints.py)."""
import numpy as np, sympy as sp
from constraints import constraints
rng = np.random.default_rng(12345)
y1, y2, s = sp.symbols('y1 y2 s'); Y = (y1, y2, s)

def rp(deg, amp=0.5, s_from=0):
    e = 0
    for a in range(deg + 1):
        for b in range(deg + 1 - a):
            for c in range(s_from, deg + 1 - a - b):
                e += sp.Float(rng.uniform(-amp, amp)) * y1 ** a * y2 ** b * s ** c
    return e

def fields(sym):
    """callable returning all needed one-sided jets"""
    return sp.lambdify(Y, sym, 'numpy')

# common traces at s=0
gam0 = sp.Matrix([[1.7 + rp(3), 0.3 + rp(3)], [0, 1.2 + rp(3)]]).subs(s, 0); gam0[1, 0] = gam0[0, 1]
P0 = rp(3).subs(s, 0); om0 = [rp(3).subs(s, 0) for _ in range(2)]

def side():
    c = [rp(3, 0.5, 1) for _ in range(3)]
    gam = gam0 + sp.Matrix([[c[0], c[1]], [c[1], c[2]]])
    P = P0 + rp(3, 0.5, 1); om = [om0[i] + rp(3, 0.5, 1) for i in range(2)]; k = rp(3)
    S = sp.Matrix([[rp(2), rp(2)], [0, rp(2)]]); S[1, 0] = S[0, 1]
    gi = gam.inv(); tr = sum(gi[i, j] * S[i, j] for i in range(2) for j in range(2))
    ko = S - tr / 2 * gam                                  # trace free part
    return dict(gam=gam, P=P, om=om, k=k, ko=ko)

def jet_functions(d):
    flat = [d['gam'][0, 0], d['gam'][0, 1], d['gam'][1, 1], d['P'], *d['om'], d['k'], d['ko'][0, 0], d['ko'][0, 1], d['ko'][1, 1]]
    v = sp.lambdify(Y, flat, 'numpy', cse=True)
    d1 = sp.lambdify(Y, [[sp.diff(e, x) for x in Y] for e in flat], 'numpy', cse=True)
    d2 = sp.lambdify(Y, [[[sp.diff(e, x, z) for z in Y] for x in Y] for e in flat[:3]], 'numpy', cse=True)
    return v, d1, d2

M, Pl = side(), side()
fM, fP = jet_functions(M), jet_functions(Pl)
idx = [(0, 0), (0, 1), (1, 1)]

def assemble(V, D1, D2):
    """V[10], D1[10][3], D2[3][3][3] of (gamma, P, om, k, ko)  ->  g,dg,ddg,K,dK; kappa = ko - 1/2 tr ko gamma + 1/2 P gamma"""
    g = np.zeros((3, 3)); dg = np.zeros((3, 3, 3)); ddg = np.zeros((3, 3, 3, 3)); K = np.zeros((3, 3)); dK = np.zeros((3, 3, 3))
    g[2, 2] = 1
    ga = np.zeros((2, 2)); dga = np.zeros((3, 2, 2)); ko = np.zeros((2, 2)); dko = np.zeros((3, 2, 2))
    for n, (a, b) in enumerate(idx):
        for (p, q) in {(a, b), (b, a)}:
            g[p, q] = ga[p, q] = V[n]; dg[:, p, q] = dga[:, p, q] = D1[n]; ddg[:, :, p, q] = D2[n]
            ko[p, q] = V[7 + n]; dko[:, p, q] = D1[7 + n]
    gi = np.linalg.inv(ga); tr = np.sum(gi * ko)
    dtr = np.array([np.sum(gi * dko[c]) - np.sum((gi @ dga[c] @ gi) * ko) for c in range(3)])
    P, dP = V[3], D1[3]
    ka = ko - 0.5 * tr * ga + 0.5 * P * ga
    dka = np.array([dko[c] - 0.5 * dtr[c] * ga - 0.5 * tr * dga[c] + 0.5 * dP[c] * ga + 0.5 * P * dga[c] for c in range(3)])
    K[:2, :2] = ka; dK[:, :2, :2] = dka
    for i in range(2):
        K[2, i] = K[i, 2] = V[4 + i]; dK[:, 2, i] = dK[:, i, 2] = D1[4 + i]
    K[2, 2] = V[6]; dK[:, 2, 2] = D1[6]
    return g, dg, ddg, K, dK

def one_sided(f, p):
    V = np.array(f[0](*p), float); D1 = np.array(f[1](*p), float); D2 = np.array(f[2](*p), float)
    return V, D1, D2

def Jnorm(J, g): return np.sqrt(J @ np.linalg.inv(g) @ J)

# ------------------------------------------------------------------ b)
xs, ws = np.polynomial.legendre.leggauss(120)
raw = lambda t: np.where(np.abs(t) < 1, np.exp(-1 / np.maximum(1 - t ** 2, 1e-300)), 0.0)
c_phi = 1 / np.sum(ws * raw(xs))
phi = lambda t: c_phi * raw(np.asarray(t, float))
def lam(t):
    if t <= -1: return 0.0
    if t >= 1: return 1.0
    if t <= 0:
        x = -1 + (t + 1) * (xs + 1) / 2; return float(np.sum(ws * phi(x)) * (t + 1) / 2)
    x = t + (1 - t) * (xs + 1) / 2; return 1 - float(np.sum(ws * phi(x)) * (1 - t) / 2)
r = max(lam(t) * (1 - lam(t)) / phi(t) for t in np.linspace(-0.97, 0.97, 389))
print(f"b) max lambda(1-lambda)/phi on (-0.97,0.97) = {r:.4f}  (claim: <= 1)")

# ------------------------------------------------------------------ c)
def smoothed(p, sg, t):
    """jets of Q*phi_sigma at (p, s = sg t)"""
    s0 = sg * t; th = lam(t)
    def part(f, lo, hi):                    # s' in (lo,hi)
        x = lo + (hi - lo) * (xs + 1) / 2; w = ws * (hi - lo) / 2 * phi((s0 - x) / sg) / sg
        bc = lambda e: float(np.sum(w * np.broadcast_to(np.asarray(e, float), x.shape)))
        A = np.array([bc(e) for e in f[0](p[0], p[1], x)])
        B = np.array([[bc(e) for e in r_] for r_ in f[1](p[0], p[1], x)])
        C = np.array([[[bc(e) for e in q_] for q_ in r_] for r_ in f[2](p[0], p[1], x)])
        return A, B, C
    A1, B1, C1 = part(fM, s0 - sg, 0.0); A2, B2, C2 = part(fP, 0.0, s0 + sg)
    V, D1, D2 = A1 + A2, B1 + B2, C1 + C2
    ph = float(phi(t)) / sg
    vM, dM, _ = one_sided(fM, (*p, 0.0)); vP, dP, _ = one_sided(fP, (*p, 0.0))
    D1[:, 2] += (vP - vM) * ph                         # jump of Q
    for n in range(3):                                 # second s-derivative of gamma: jump of d_s gamma; mixed: jump of d_y gamma = 0
        D2[n, 2, 2] += (dP[n, 2] - dM[n, 2]) * ph
    return V, D1, D2, ph, th

p = (0.11, -0.07)
for name, f in (('M_-', fM), ('M_+', fP)): pass
JM = assemble(*one_sided(fM, (*p, 0.0))); JP = assemble(*one_sided(fP, (*p, 0.0)))
muM, jM, *_ = constraints(*JM); muP, jP, *_ = constraints(*JP)
gi0 = np.linalg.inv(JM[0][:2, :2]); HM = 0.5 * np.sum(gi0 * JM[1][2, :2, :2]); HP = 0.5 * np.sum(gi0 * JP[1][2, :2, :2])
print(f"c) generic data: H_- = {HM:.4f}, H_+ = {HP:.4f}, 16 pi mu_-+ = {muM:.3f}, {muP:.3f}")
for sg in (0.1, 0.03, 0.01, 0.003, 0.001):
    m0 = m1 = m2 = 0.0
    for t in np.linspace(-0.985, 0.985, 41):
        V, D1, D2, ph, th = smoothed(p, sg, t)
        a = assemble(V, D1, D2); mu, J, *_ = constraints(*a)
        E0 = mu - 2 * (HM - HP) * ph - ((1 - th) * muM + th * muP)
        E1 = J - ((1 - th) * jM + th * jP)
        den = sg * ph + sg
        m0 = max(m0, abs(E0) / den); m1 = max(m1, Jnorm(E1, a[0]) / den)
        m2 = max(m2, abs(E0) / sg)
    print(f"   sigma = {sg:6.3f}:  sup|E_0|/(sigma phi_sigma+sigma) = {m0:8.3f}   sup|E_1|/(..) = {m1:8.3f}   [sup|E_0|/sigma = {m2:9.1f}]")

# ------------------------------------------------------------------ a)
print("a) collar change of (I1), generic data on s<=0 (outward normal d_s), H made positive by scaling")
def collar(p, s0, eta, s2):
    V, D1, D2 = one_sided(fM, (*p, s0))
    x = s0 + s2
    N = 1 + eta * np.exp(-1 / x) if x > 0 else 1.0
    N1 = eta * np.exp(-1 / x) / x ** 2 if x > 0 else 0.0
    N2 = eta * np.exp(-1 / x) * (1 / x ** 4 - 2 / x ** 3) if x > 0 else 0.0
    g, dg, ddg, K, dK = assemble(V, D1, D2)
    base = constraints(g, dg, ddg, K, dK); base = (*base[:3], g)
    g2, dg2, ddg2, K2, dK2 = [np.array(z) for z in (g, dg, ddg, K, dK)]
    g2[2, 2] = N ** 2; dg2[2, 2, 2] = 2 * N * N1; ddg2[2, 2, 2, 2] = 2 * N1 ** 2 + 2 * N * N2
    K2[2, 2] = K[2, 2] * N ** 2; dK2[:, 2, 2] = dK[:, 2, 2] * N ** 2; dK2[2, 2, 2] += K[2, 2] * 2 * N * N1
    for i in range(2):
        K2[2, i] = K2[i, 2] = N * K[2, i]; dK2[:, 2, i] = N * dK[:, 2, i]; dK2[2, 2, i] += N1 * K[2, i]; dK2[:, i, 2] = dK2[:, 2, i]
    new = constraints(g2, dg2, ddg2, K2, dK2)
    ga = g[:2, :2]; H = 0.5 * np.sum(np.linalg.inv(ga) * dg[2, :2, :2])
    return base, new, N, N1, H, g2
worst = 0; wj = 0
for eta in (0.4, 0.1, 0.01):
    for s2 in (0.3, 0.2, 0.1):
        for q in np.linspace(0.05, 1, 12):
            s0 = -s2 + q * s2
            b, n, N, N1, H, g2 = collar(p, s0, eta, s2)
            # frame components of J: (J_s/N, J_A) versus (J_s, J_A)
            dJ = np.array([n[1][0] - b[1][0], n[1][1] - b[1][1], n[1][2] / N - b[1][2]])
            if N - 1 > 1e-13:
                worst = max(worst, abs(n[0] - b[0] - 2 * N1 * H / N ** 3) / (N - 1)); wj = max(wj, np.abs(dJ).max() / (N - 1))
print(f"   sup |16pi(mu~-mu) - 2N^-3 N'H|/(N-1) = {worst:.3f},  sup |J~-J|/(N-1) = {wj:.3f}   (must be bounded, independent of eta and s2)")
print(f"   2 (2/3)^3 = {2*(2/3)**3:.4f} = 16/27 = {16/27:.4f} >= 1/2")
