"""Reviewer's separate second-derivative check at D5 and D5* (finite differences, double precision).
Uses the reviewer's own exact sublattice enumeration from anchors.py and closed-form kernels."""
import sys, math, json
import numpy as np
from scipy.special import exp1, erfc
sys.argv = [sys.argv[0], '/dev/null'] + sys.argv[1:]
sys.path.insert(0, __file__.rsplit('/', 1)[0])
import anchors as A  # reviewer code
import mpmath as mp

def J(a, x):
    x = np.asarray(x, float)
    if a == 1: return np.exp(-x) / x
    if a == 0: return exp1(x)
    if a == -1: return np.exp(-x) - x * exp1(x)
    if a == 4: return np.exp(-x) * (x**3 + 3 * x**2 + 6 * x + 6) / x**4
    g32 = np.sqrt(x) * np.exp(-x) + math.sqrt(math.pi) / 2 * erfc(np.sqrt(x))
    if a == 1.5: return g32 * x**-1.5
    if a == 2.5: return (1.5 * g32 + x**1.5 * np.exp(-x)) * x**-2.5
    raise ValueError(a)

X5 = float(A.xi(5)); X54 = float(A.xi(5) * A.xi(4)); Z5 = float(mp.zeta(5))
c = float(A.c_xi); C3 = float((A.xi(2) * (-mp.mpf(1) / 5 - A.c_xi) - A.xi2p - mp.mpf(5) / 8) / (A.xi(5) * A.xi(4)))
C1 = float((-mp.mpf(1) / 5 - A.c_xi) / A.xi(5))

def planes(kind, Amax):
    """list of reduced integer bases (ambient, f-scaled) of all rank-2 sublattices, area<=Amax."""
    scale = 4 ** (-1 / 5) if kind == 'D5' else 4 ** (1 / 5)
    Aamb = Amax / scale; u_max = 2 * Aamb / math.sqrt(3); mmin = 2.0 if kind == 'D5' else 1.0
    v_max = Aamb**2 / mmin + u_max / 4
    X, f = A.vectors(kind, v_max + 1e-9); n2 = (X * X).sum(1)
    B = A.lattice_basis(kind); coords = np.rint(X @ np.linalg.inv(B.astype(float))).astype(np.int64)
    sel_u = n2 <= u_max * f * f + 1e-9; U = X[sel_u]; Uc = coords[sel_u]
    A2max = Aamb**2 * f**4
    seen = set(); out = []
    for ui in range(len(U)):
        u = U[ui]; a = int(u @ u); dots = X @ u
        sel = (n2 >= a) & (2 * np.abs(dots) <= a) & (a * n2 - dots * dots <= A2max + 1e-6) & (a * n2 - dots * dots > 0)
        for vi in np.nonzero(sel)[0]:
            key = A.hnf2((Uc[ui], coords[vi]))
            if key in seen: continue
            seen.add(key); out.append((u, X[vi]))
    P = np.array([p[0] for p in out], float) / f; Q = np.array([p[1] for p in out], float) / f
    return P, Q, scale

def vecs(kind, R2):
    scale = 4 ** (-1 / 5) if kind == 'D5' else 4 ** (1 / 5)
    X, f = A.vectors(kind, R2 / scale)
    return X.astype(float) / f, scale

def objective(h, g, VH, VG, PH, PG, Pm):
    """values (E1, E3, W) at physical H with ambient deformation Pm (vectors of H use Pm*scale)."""
    Pi = np.linalg.inv(Pm)
    XH, sH = VH; XG, sG = VG
    qH = sH * np.einsum('ij,jk,ik->i', XH, Pm, XH); qG = sG * np.einsum('ij,jk,ik->i', XG, Pi, XG)
    # each +- pair once: vectors() lists both signs -> factor 1/2
    e1 = C1 + 0.5 * (J(2.5, np.pi * qH).sum() + J(0, np.pi * qG).sum()) / X5
    v3 = 0.5 * ((J(1, np.pi * qH) - J(1.5, np.pi * qH) / 4).sum() + (J(1.5, np.pi * qG) - J(1, np.pi * qG) / 4).sum())
    def areas(PL, M, s):
        U, V, _ = PL
        a = np.einsum('ij,jk,ik->i', U, M, U); b = np.einsum('ij,jk,ik->i', V, M, V); d = np.einsum('ij,jk,ik->i', U, M, V)
        return s * np.sqrt(a * b - d * d)
    AH = areas(PH, Pm, sH); AG = areas(PG, Pi, sG)
    p3 = (2 / AH * J(-1, 2 * np.pi * AH)).sum() + (2 / AG * J(4, 2 * np.pi * AG)).sum()
    e3 = C3 + (v3 + p3) / X54
    return np.array([e1, e3, Z5 * (e1 + np.pi / 15 * e3)])

def expm_sym(S, u):
    w, V = np.linalg.eigh(S); return (V * np.exp(u * w)) @ V.T

def main():
    Amax, R2 = 6.6, 16.0
    V = {k: vecs(k, R2) for k in ('D5', 'D5s')}
    PL = {k: planes(k, Amax) for k in ('D5', 'D5s')}
    S1 = np.diag([1., -1, 0, 0, 0]) / math.sqrt(2)
    S2 = np.zeros((5, 5)); S2[0, 1] = S2[1, 0] = 1 / math.sqrt(2)
    S3 = np.diag([1., 1, 1, 1, -4]) / math.sqrt(20)  # check of isotropy within the 4-dim summand
    out = {}
    for name, (h, g) in {'D5': ('D5', 'D5s'), 'D5*': ('D5s', 'D5')}.items():
        f0 = objective(h, g, V[h], V[g], PL[h], PL[g], np.eye(5))
        row = dict(value=dict(zip(['E1', 'E3', 'W'], f0.tolist())))
        for sn, S in (('diag', S1), ('offdiag', S2), ('diag2', S3)):
            hs = 2e-3
            fp = objective(h, g, V[h], V[g], PL[h], PL[g], expm_sym(S, hs))
            fm = objective(h, g, V[h], V[g], PL[h], PL[g], expm_sym(S, -hs))
            row[sn] = dict(zip(['E1', 'E3', 'W'], ((fp - 2 * f0 + fm) / hs**2).tolist()))
            row[sn + '_grad'] = dict(zip(['E1', 'E3', 'W'], ((fp - fm) / (2 * hs)).tolist()))
        out[name] = row
        print(name, json.dumps(row, indent=1), flush=True)
    json.dump(out, open(sys.argv[2], 'w'), indent=1)

main()
