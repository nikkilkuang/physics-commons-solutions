"""Own lattice tools (float, proposal only) and the split formulas (A),(B),(C) of solution.md.
Nothing here is trusted for rigour: enumeration only proposes which charges to include."""
import numpy as np, math
from math import gcd
from itertools import combinations

def short_vectors(G, R):
    """All nonzero integer v (one per +-pair) with v^T G v <= R (Fincke-Pohst, float)."""
    n = G.shape[0]
    L = np.linalg.cholesky(G)          # G = L L^T ; use upper R = L^T
    U = L.T                              # G = U^T U, U upper
    q = np.diag(U) ** 2
    mu = U / np.diag(U)[:, None]         # row-normalised
    out = []
    x = [0] * n
    def rec(i, rem):
        # coordinate i, components i+1.. fixed
        c = -sum(mu[i, j] * x[j] for j in range(i + 1, n))
        r = math.sqrt(max(rem, 0) / q[i]) + 1e-9
        for xi in range(math.ceil(c - r), math.floor(c + r) + 1):
            x[i] = xi
            d = q[i] * (xi - c) ** 2
            if d > rem + 1e-12: continue
            if i == 0:
                out.append(tuple(x))
            else:
                rec(i - 1, rem - d)
        x[i] = 0
    rec(n - 1, R)
    res = []
    for v in out:
        if all(t == 0 for t in v): continue
        # keep first nonzero coordinate positive
        f = next(t for t in v if t != 0)
        if f > 0: res.append(v)
    return res

PAIRS = list(combinations(range(5), 2))

def plucker(a, b):
    return tuple(a[i] * b[j] - a[j] * b[i] for i, j in PAIRS)

def canon(p):
    g = 0
    for t in p: g = gcd(g, abs(t))
    p = tuple(t // g for t in p)
    f = next(t for t in p if t != 0)
    if f < 0: p = tuple(-t for t in p)
    return p, g

def saturated_planes(G, Amax, vecs=None):
    """Saturated rank-2 sublattices with area <= Amax (float proposal), as dict canon_plucker -> (a, b, area)."""
    bu = 2 * Amax / math.sqrt(3) + 1e-9
    V = short_vectors(G, Amax * Amax / 0.5 + 1) if vecs is None else vecs
    V = [v for v in V if gcd(*v) == 1]
    Gv = {v: float(np.array(v) @ G @ np.array(v)) for v in V}
    U = [v for v in V if Gv[v] <= bu]
    Vs = sorted(V, key=lambda v: Gv[v])
    out = {}
    for u in U:
        a = Gv[u]; bmax = Amax * Amax / a + a / 4 + 1e-9
        ua = np.array(u)
        Gu = G @ ua
        for v in Vs:
            b = Gv[v]
            if b > bmax: break
            if b < a - 1e-12 or v == u: continue
            ab = float(Gu @ np.array(v))
            ar2 = a * b - ab * ab
            if ar2 <= 1e-12 or ar2 > Amax * Amax + 1e-9: continue
            p, g = canon(plucker(u, v))
            if g != 1: continue
            if p not in out: out[p] = (u, v, math.sqrt(ar2))
    return out

D5_CARTAN = np.array([[2,-1,0,0,0],[-1,2,-1,0,0],[0,-1,2,-1,-1],[0,0,-1,2,0],[0,0,-1,0,2]], dtype=float)
def H_D5(): return D5_CARTAN / 4 ** 0.2
def H_D5s(): return np.linalg.inv(H_D5())
