"""Separately computed anchor values for PC-3690 (reviewer code, not from the run).

Lattices are handled in ambient R^5 coordinates:
  D5  = {x in Z^5 : sum x even},          det Gram 4   -> scale norms by 4^(-1/5)
  D5* = Z^5 u (Z^5 + (1/2,...,1/2)),       det Gram 1/4 -> scale norms by 4^(+1/5)
E_1(H) = Epstein of lattice with Gram H;  E_3(H) = rank-2 Epstein of dual lattice (Gram H^{-1}).
So E_3(D5) uses planes of D5*, E_3(D5*) uses planes of D5.

Method 1 (Ê_1): theta-function Mellin integrals with Jacobi theta functions (no enumeration),
  split at an arbitrary t = lam.
Method 2 (Ê_3): unfolded binary-theta representation, all rank-2 sublattices enumerated
  exactly (Gauss-reduced pairs, canonical key = Hermite normal form of the integer basis),
  grouped by exact integer area^2, kernels with mpmath, split at arbitrary lam.
Check A: lam-independence.  Check B: direct large-s sum vs representation (s=6).
"""
import itertools, json, math, sys
from fractions import Fraction
import numpy as np
import mpmath as mp

mp.mp.dps = 30
OUT = sys.argv[1]

# ---------------- lattice vectors in ambient coordinates (scaled by 2 for D5*) -------------
def vectors(kind, R2):
    """Return integer array X (ambient coords times f) and the factor f, all nonzero lattice
    vectors with |x|^2 <= R2 (ambient, unnormalized)."""
    K = int(math.isqrt(int(R2))) + 1
    rng = np.arange(-K, K + 1)
    G = np.array(np.meshgrid(*([rng] * 5), indexing='ij')).reshape(5, -1).T
    if kind == 'D5':
        X = G[(G.sum(1) % 2) == 0]
        f = 1
    else:  # D5*: work in doubled coords: 2x with all coords same parity
        G2 = np.array(np.meshgrid(*([np.arange(-2 * K - 1, 2 * K + 2)] * 5), indexing='ij')).reshape(5, -1).T
        par = G2 % 2
        X = G2[(par == par[:, :1]).all(1)]
        f = 2
    n2 = (X * X).sum(1)
    X = X[(n2 > 0) & (n2 <= R2 * f * f)]
    return X, f

def lattice_basis(kind):
    if kind == 'D5':
        B = np.array([[1, -1, 0, 0, 0], [0, 1, -1, 0, 0], [0, 0, 1, -1, 0], [0, 0, 0, 1, -1], [0, 0, 0, 1, 1]])
    else:  # doubled coordinates of D5*: e1..e4 doubled, h doubled
        B = np.array([[2, 0, 0, 0, 0], [0, 2, 0, 0, 0], [0, 0, 2, 0, 0], [0, 0, 0, 2, 0], [1, 1, 1, 1, 1]])
    return B

def hnf2(rows):
    """Row Hermite normal form of a 2x5 integer matrix of rank 2 (tuple key)."""
    a = [list(map(int, rows[0])), list(map(int, rows[1]))]
    out = []
    col = 0
    r = 0
    while r < 2 and col < 5:
        # bring gcd of column col (rows r..1) to row r
        while True:
            nz = [i for i in range(r, 2) if a[i][col] != 0]
            if not nz:
                break
            i0 = min(nz, key=lambda i: abs(a[i][col]))
            a[r], a[i0] = a[i0], a[r]
            done = True
            for i in range(r + 1, 2):
                if a[i][col]:
                    q = a[i][col] // a[r][col]
                    a[i] = [x - q * y for x, y in zip(a[i], a[r])]
                    if a[i][col]:
                        done = False
            if done:
                break
        if any(a[i][col] for i in range(r, 2)):
            if a[r][col] < 0:
                a[r] = [-x for x in a[r]]
            for i in range(r):
                q = a[i][col] // a[r][col]
                a[i] = [x - q * y for x, y in zip(a[i], a[r])]
            r += 1
        col += 1
    return tuple(a[0] + a[1])

def plane_counts(kind, Amax):
    """Exact counts of ALL rank-2 sublattices by ambient area^2 (times f^4)."""
    X, f = vectors(kind, 0)[0:0], 1  # placeholder
    # bounds in normalized units: area A (normalized) <= Amax; ambient area = A / scale
    scale = 4 ** (-1 / 5) if kind == 'D5' else 4 ** (1 / 5)  # normalized norm = scale * ambient norm
    Aamb = Amax / scale  # ambient area bound
    u_max = 2 * Aamb / math.sqrt(3)
    # smallest ambient norm: D5 -> 2, D5* -> 1
    mmin = 2.0 if kind == 'D5' else 1.0
    v_max = Aamb ** 2 / mmin + u_max / 4
    X, f = vectors(kind, v_max + 1e-9)
    n2 = (X * X).sum(1)
    f2 = f * f
    B = lattice_basis(kind).astype(float)
    Binv = np.linalg.inv(B)
    coords = np.rint(X @ Binv).astype(np.int64)
    assert (coords @ lattice_basis(kind) == X).all()
    U = X[n2 <= u_max * f2 + 1e-9]
    Uc = coords[n2 <= u_max * f2 + 1e-9]
    counts = {}
    seen = set()
    A2max = (Aamb ** 2) * f2 * f2
    for ui in range(len(U)):
        u = U[ui]; a = int(u @ u)
        dots = X @ u
        sel = (n2 >= a) & (2 * np.abs(dots) <= a) & (a * n2 - dots * dots <= A2max + 1e-6) & (a * n2 - dots * dots > 0)
        for vi in np.nonzero(sel)[0]:
            key = hnf2((Uc[ui], coords[vi]))
            if key in seen:
                continue
            seen.add(key)
            A2 = int(a * n2[vi] - dots[vi] * dots[vi])
            counts[A2] = counts.get(A2, 0) + 1
    return counts, f, scale

def vector_counts(kind, R2norm):
    scale = 4 ** (-1 / 5) if kind == 'D5' else 4 ** (1 / 5)
    X, f = vectors(kind, R2norm / scale)
    n2 = (X * X).sum(1)
    c = {}
    for k in n2.tolist():
        c[k] = c.get(k, 0) + 1
    return c, f, scale

# ---------------- kernels ----------------
def J(u, x):
    u = mp.mpf(u); x = mp.mpf(x)
    return mp.gammainc(u, x) * x ** (-u)  # upper incomplete gamma Gamma(u,x) x^-u

xi = lambda z: mp.pi ** (-mp.mpf(z) / 2) * mp.gamma(mp.mpf(z) / 2) * mp.zeta(z)
c_xi = (mp.euler - mp.log(4 * mp.pi)) / 2
xi2p = mp.diff(xi, 2)

def vec_sum(counts, f, scale, fn):
    """sum over v/± of fn(normalized norm)."""
    s = mp.mpf(0)
    for k, m in counts.items():
        q = mp.mpf(k) / (f * f) * mp.mpf(scale)
        s += mp.mpf(m) / 2 * fn(q)
    return s

def pl_sum(counts, f, scale, fn):
    s = mp.mpf(0)
    for k, m in counts.items():
        A = mp.sqrt(mp.mpf(k)) / (f * f) * mp.mpf(scale)
        s += m * fn(A)
    return s

def F1(vc_M, vc_Mi, lam):
    """F(M,1) = xi(2) E^1_5(M,1) via split at lam (s=1, d=5/2)."""
    lam = mp.mpf(lam); s = 1; d = mp.mpf(5) / 2
    r = (lam ** (s - d) / (s - d) - lam ** s / s) / 2
    r += vec_sum(*vc_M, lambda q: lam ** s * J(s, mp.pi * lam * q))
    r += vec_sum(*vc_Mi, lambda q: lam ** (s - d) * J(d - s, mp.pi * q / lam))
    return r

def E1hat(vc_H, vc_G, lam):
    lam = mp.mpf(lam)
    r = mp.log(lam) / 2 - lam ** mp.mpf(2.5) / 5 - c_xi
    r += vec_sum(*vc_H, lambda q: lam ** mp.mpf(2.5) * J(2.5, mp.pi * lam * q))
    r += vec_sum(*vc_G, lambda q: J(0, mp.pi * q / lam))
    return r / xi(5)

def E3hat(vc_H, vc_G, pc_H, pc_G, lam, lamF=1):
    """Planes: pc_G = sublattices of G (the E_3 metric), pc_H = sublattices of H."""
    lam = mp.mpf(lam)
    FH = F1(vc_H, vc_G, lamF); FG = F1(vc_G, vc_H, lamF)
    r = xi(2) * (mp.log(lam) - lam ** 5 / 5 - c_xi) - xi2p + lam * FH - lam ** 4 / 4 * FG
    r += pl_sum(*pc_G, lambda A: 2 / A * lam ** 4 * J(4, 2 * mp.pi * lam * A))
    r += pl_sum(*pc_H, lambda A: 2 * lam / A * J(-1, 2 * mp.pi * A / lam))
    return r / (xi(5) * xi(4)), FH, FG

# ---------------- Method 1 for E1: Jacobi theta Mellin ----------------
def theta_lat(kind, t):
    """Sum over lattice (normalized det 1) of exp(-pi t |v|^2)."""
    t = mp.mpf(t)
    if kind == 'D5':
        tt = t * mp.mpf(4) ** (-mp.mpf(1) / 5)
        q = mp.exp(-mp.pi * tt)
        return (mp.jtheta(3, 0, q) ** 5 + mp.jtheta(4, 0, q) ** 5) / 2
    else:
        tt = t * mp.mpf(4) ** (mp.mpf(1) / 5)
        q = mp.exp(-mp.pi * tt)
        return mp.jtheta(3, 0, q) ** 5 + mp.jtheta(2, 0, q) ** 5

def E1hat_theta(kind, lam):
    dual = 'D5s' if kind == 'D5' else 'D5'
    lam = mp.mpf(lam)
    I1 = mp.quad(lambda t: (theta_lat(kind, t) - 1) * t ** mp.mpf(2.5) / t, [lam, 2 * lam, 5 * lam, 20 * lam, mp.inf])
    # small t: theta_H(t) = t^{-5/2} theta_G(1/t); contribution (1/2)int_0^lam t^{s-d}(theta_G(1/t)-1) dt/t
    # = (1/2) int_{1/lam}^inf (theta_G(u)-1) u^{0} du/u
    I2 = mp.quad(lambda u: (theta_lat(dual, u) - 1) / u, [1 / lam, 2 / lam, 5 / lam, 20 / lam, mp.inf])
    r = mp.log(lam) / 2 - lam ** mp.mpf(2.5) / 5 - c_xi + I1 / 2 + I2 / 2
    return r / xi(5)

def main():
    res = {}
    Amax = 6.6
    R2 = 16.0
    vc = {k: vector_counts(k, R2) for k in ('D5', 'D5s')}
    pc = {k: plane_counts(k, Amax) for k in ('D5', 'D5s')}
    res['plane_classes'] = {k: len(pc[k][0]) for k in pc}
    res['plane_total'] = {k: sum(pc[k][0].values()) for k in pc}
    res['first_plane_shells'] = {k: sorted(pc[k][0].items())[:4] for k in pc}
    res['first_vector_shells'] = {k: sorted(vc[k][0].items())[:4] for k in vc}
    # H = D5: vectors of H = D5, vectors of G = D5*; planes of G (E3 metric) = D5*, planes of H = D5
    cases = {'D5': ('D5', 'D5s'), 'D5*': ('D5s', 'D5')}
    for name, (h, g) in cases.items():
        row = {}
        for lam in (1, 0.9, 1.15):
            e1 = E1hat(vc[h], vc[g], lam)
            e3, FH, FG = E3hat(vc[h], vc[g], pc[h], pc[g], lam, lamF=lam)
            row[f'lam{lam}'] = dict(E1=mp.nstr(e1, 20), E3=mp.nstr(e3, 20), FH=mp.nstr(FH, 20), FG=mp.nstr(FG, 20),
                                    W=mp.nstr(mp.zeta(5) * (e1 + mp.pi / 15 * e3), 20))
        row['E1_theta_lam1'] = mp.nstr(E1hat_theta(h, 1), 20)
        row['E1_theta_lam0.7'] = mp.nstr(E1hat_theta(h, 0.7), 20)
        res[name] = row
        print(name, json.dumps(row, indent=1), flush=True)
    # Check B: direct sum of all rank-2 sublattices at s=6 vs representation, for D5 planes (G=D5)
    s = 6
    for g, h in (('D5', 'D5s'), ('D5s', 'D5')):
        cnt, f, scale = pc[g]
        direct = mp.mpf(0)
        for k, m in cnt.items():
            A = mp.sqrt(mp.mpf(k)) / (f * f) * mp.mpf(scale)
            direct += m * A ** (-2 * s)
        # tail estimate: fit N(<=X) ~ kappa X^5 on upper half of range
        items = sorted((float(mp.sqrt(mp.mpf(k)) / (f * f) * scale), m) for k, m in cnt.items())
        cum = np.cumsum([m for _, m in items]); As = np.array([a for a, _ in items])
        sel = As > 0.7 * Amax
        kappa = float(np.median(cum[sel] / As[sel] ** 5))
        tail = kappa * 5 / (2 * s - 5) * Amax ** (5 - 2 * s)
        lhs_direct = 2 * mp.gamma(2 * s - 1) * (2 * mp.pi) ** (1 - 2 * s) * (direct + tail)
        FM = F1(vc[g], vc[h], 1); FMi = F1(vc[h], vc[g], 1)
        rep = xi(2) * (mp.mpf(1) / (2 * s - 5) - mp.mpf(1) / (2 * s)) + FMi / (2 * s - 4) - FM / (2 * s - 1)
        rep += pl_sum(*pc[g], lambda A: 2 / A * J(2 * s - 1, 2 * mp.pi * A))
        rep += pl_sum(*pc[h], lambda A: 2 / A * J(5 - 2 * s - 1, 2 * mp.pi * A))
        res[f'largeS_{g}'] = dict(direct_plus_tail=mp.nstr(lhs_direct, 15), tail_part=mp.nstr(2 * mp.gamma(2 * s - 1) * (2 * mp.pi) ** (1 - 2 * s) * tail, 5),
                                  representation=mp.nstr(rep, 15), kappa=kappa)
        print(g, res[f'largeS_{g}'], flush=True)
    json.dump(res, open(OUT, 'w'), indent=1, default=str)

if __name__ == '__main__':
    main()
