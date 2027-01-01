"""(I4): exact (non-linearised) data of the slices T = tau(X) in isotropic Schwarzschild, mp-arithmetic.
 K = g(D n, .) with n future:  for the static metric -N^2 dT^2 + G,  graph T = tau:
   n_flat = W^{-1}( -dT + dtau )*N ... computed here from the general formula K = (1/2 alpha)(d_t g - L_beta g) in coordinates (t, x), T = t + tau(X)
   (the metric is independent of t, so K = -(1/2 alpha) L_beta g).
Checks: vacuum constraints for the unbent and the bent slice; flux integrals -> gamma m (1, v) in the chart x, X = L_v x;
        metric lower bound 3/4 (1-|v|) |dX|^2 also on the bend; 2/log(s2/s1) = (1-|v|)/2 at the threshold."""
import mpmath as mp, random
mp.mp.dps = 40
m0 = mp.mpf(1); v = [mp.mpf('0.42'), mp.mpf('-0.33'), mp.mpf('0.51')]
v2 = sum(c * c for c in v); absv = mp.sqrt(v2); ga = 1 / mp.sqrt(1 - v2)
s1 = 10 * m0; s2 = s1 * mp.exp(4 / (1 - absv))
def theta0(z):                      # smooth step with slope <= 2
    if z <= 0: return mp.mpf(0)
    if z >= 1: return mp.mpf(1)
    a, b = mp.exp(-1 / z), mp.exp(-1 / (1 - z)); return a / (a + b)
print("max slope of the sample step:", mp.nstr(max(mp.diff(theta0, z) for z in mp.linspace(0.05, 0.95, 37)), 6), "(needs <= 2)")
tau_plain = lambda X: sum(a * b for a, b in zip(v, X))
nrm = lambda X: mp.sqrt(sum(c * c for c in X))
def tau_bent(X):
    r = nrm(X); return (1 - theta0(mp.log(r / s1) / mp.log(s2 / s1))) * tau_plain(X)

def data(tau):
    """metric components, shift, lapse in coordinates X on the slice family T = t + tau(X)"""
    def fields(X):
        r = nrm(X); ps = 1 + m0 / (2 * r); N = (2 - ps) / ps
        dt_ = [mp.diff(tau, tuple(X), tuple(1 if a == i else 0 for a in range(3))) if False else D(tau, X, i) for i in range(3)]
        g = mp.matrix(3, 3)
        for i in range(3):
            for j in range(3): g[i, j] = (ps ** 4 if i == j else 0) - N ** 2 * dt_[i] * dt_[j]
        be = [-N ** 2 * dt_[i] for i in range(3)]; g00 = -N ** 2
        return g, be, g00
    return fields
h1 = mp.mpf(10) ** -9
def D(f, X, i):                      # 6th order central difference, 40 digits
    c = {1: mp.mpf(3) / 4, 2: -mp.mpf(3) / 20, 3: mp.mpf(1) / 60}; s = 0; hh = h1 * nrm(X) * mp.mpf(10) ** 3
    for k, w in c.items():
        A = list(X); B = list(X); A[i] += k * hh; B[i] -= k * hh; s += w * (f(A) - f(B))
    return s / hh
def DM(F, X, i):                     # difference of a matrix/list valued function
    c = {1: mp.mpf(3) / 4, 2: -mp.mpf(3) / 20, 3: mp.mpf(1) / 60}; hh = h1 * nrm(X) * mp.mpf(10) ** 4; s = None
    for k, w in c.items():
        A = list(X); B = list(X); A[i] += k * hh; B[i] -= k * hh; d = (F(A) - F(B)) * w
        s = d if s is None else s + d
    return s / hh
def gK(tau):
    F = data(tau)
    G = lambda X: F(X)[0]
    B = lambda X: mp.matrix(F(X)[1])
    def K(X):
        g, be, g00 = F(X); gi = g ** -1; dg = [DM(G, X, c) for c in range(3)]; db = [DM(B, X, c) for c in range(3)]
        bu = gi * mp.matrix(be); al = mp.sqrt(sum(bu[i] * be[i] for i in range(3)) - g00); k = mp.matrix(3, 3)
        for i in range(3):
            for j in range(3):
                low = sum(bu[d] * (dg[i][d, j] + dg[j][d, i] - dg[d][i, j]) / 2 for d in range(3))
                k[i, j] = -(db[i][j] + db[j][i] - 2 * low) / (2 * al)
        return k
    return G, K
def constraint(G, K, X):
    import numpy as np
    from constraints import constraints
    g = G(X); k = K(X); hh = nrm(X) * mp.mpf(10) ** -5
    def fd2(F):
        d1 = []; d2 = [[None] * 3 for _ in range(3)]
        for i in range(3):
            A = list(X); B = list(X); A[i] += hh; B[i] -= hh; FA, FB = F(A), F(B); F0 = F(X)
            d1.append((FA - FB) / (2 * hh)); d2[i][i] = (FA + FB - 2 * F0) / hh ** 2
        for i in range(3):
            for j in range(i):
                s = None
                for a in (1, -1):
                    for b in (1, -1):
                        A = list(X); A[i] += a * hh; A[j] += b * hh; t = F(A) * (a * b); s = t if s is None else s + t
                d2[i][j] = d2[j][i] = s / (4 * hh ** 2)
        return d1, d2
    d1, d2 = fd2(G); dk = [(K([X[a] + (hh if a == i else 0) for a in range(3)]) - K([X[a] - (hh if a == i else 0) for a in range(3)])) / (2 * hh) for i in range(3)]
    A = lambda M: np.array([[float(M[i, j]) for j in range(3)] for i in range(3)])
    r = float(nrm(X))                    # scale to unit length to keep double precision meaningful
    mu, J, R, tr, K2, *_ = constraints(A(g), np.array([A(d) for d in d1]) * r, np.array([[A(d2[i][j]) for j in range(3)] for i in range(3)]) * r ** 2, A(k) * r, np.array([A(d) for d in dk]) * r ** 2)
    return mu, max(abs(J)), R, K2
random.seed(3)
def rdir():
    u = [mp.mpf(random.gauss(0, 1)) for _ in range(3)]; n = nrm(u); return [c / n for c in u]
for name, tau, radii in (("plain slice", tau_plain, (12, 40)), ("bent slice", tau_bent, (s1 * mp.mpf('1.8'), mp.sqrt(s1 * s2), s2 * mp.mpf('0.6')))):
    G, K = gK(tau)
    for r in radii:
        X = [mp.mpf(r) * c for c in rdir()]
        mu, J, R, K2 = constraint(G, K, X)
        print(f"{name}: |X| = {mp.nstr(mp.mpf(r),5):>8}: |X|^2(16 pi mu) = {mu:9.1e}, |X|^2 |8 pi J| = {J:9.1e}   (|X|^2 R = {R:9.2e}, |X|^2|K|^2 = {K2:9.2e})")
# eigenvalue bound on the bend
low = mp.inf
for a in range(60):
    r = s1 * (s2 / s1) ** (mp.mpf(a) / 59)
    for _ in range(4):
        X = [r * c for c in rdir()]; g = data(tau_bent)(X)[0]
        low = min(low, min(mp.eigsy(g, eigvals_only=True)))
print("smallest eigenvalue of the bent metric w.r.t. |dX|^2:", mp.nstr(low, 6), " bound 3/4(1-|v|) =", mp.nstr(mp.mpf(3) / 4 * (1 - absv), 6))
# ADM fluxes in the chart x (X = L_v x), exact data, Richardson over two radii
L = mp.matrix(3, 3)
for i in range(3):
    for j in range(3): L[i, j] = (1 if i == j else 0) + (ga - 1) / v2 * v[i] * v[j]
G, K = gK(tau_plain)
Gx = lambda x: L.T * G([sum(L[i, j] * x[j] for j in range(3)) for i in range(3)]) * L
Kx = lambda x: L.T * K([sum(L[i, j] * x[j] for j in range(3)) for i in range(3)]) * L
import numpy as np
ct, cw = np.polynomial.legendre.leggauss(12)
def flux(rho):
    E = mp.mpf(0); P = [mp.mpf(0)] * 3
    for u, w in zip(ct, cw):
        for f in range(12):
            ph = 2 * mp.pi * f / 12; st = mp.sqrt(1 - mp.mpf(u) ** 2); n = [st * mp.cos(ph), st * mp.sin(ph), mp.mpf(u)]; x = [rho * c for c in n]
            dg = [DM(Gx, x, c) for c in range(3)]; k = Kx(x); tr = k[0, 0] + k[1, 1] + k[2, 2]; W = w * 2 * mp.pi / 12 * rho ** 2
            E += W * sum((dg[j][i, j] - dg[i][j, j]) * n[i] for i in range(3) for j in range(3))
            for i in range(3): P[i] += W * (sum(k[i, j] * n[j] for j in range(3)) - tr * n[i])
    return [E / (16 * mp.pi)] + [p / (8 * mp.pi) for p in P]
A, B = flux(mp.mpf(10) ** 5), flux(mp.mpf(2) * 10 ** 5)
print("(E,P) extrapolated:", [mp.nstr(2 * b - a, 9) for a, b in zip(A, B)]); print("gamma m (1,v)     :", [mp.nstr(ga * m0 * c, 9) for c in [1] + v])
