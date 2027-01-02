"""Are the sixteen coils really unlinked?  A vanishing link number of every pair is necessary, not sufficient (Whitehead link).  This test removes vertices of the closed polygons one after the other whenever
the triangle spanned by a vertex and its two neighbours is pierced by no segment of any coil (Koniaris-Muthukumar-Taylor reduction; every step is an isotopy).  A coil that has been reduced to a triangle
that is pierced by nothing can be shrunk to a point and is taken out.  If all sixteen coils vanish in this way, the set is the trivial link: the coils can be pulled apart without cutting any of them.
If some remain, the test says nothing definite (they are linked, or the reduction got stuck; several random orders are tried).
usage: splittest.py FILE.json|FILE.npz [index] [NODES] [TRIES]"""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '1')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, coilbase as cb


def cross(u, v): return np.stack([u[..., 1] * v[..., 2] - u[..., 2] * v[..., 1], u[..., 2] * v[..., 0] - u[..., 0] * v[..., 2], u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]], -1)


def pierced(a, b, c, A, B, m=1e-9):
    """does a segment A[k]B[k] meet the triangle a b c (Moeller-Trumbore)"""
    lo, hi = np.minimum(np.minimum(a, b), c), np.maximum(np.maximum(a, b), c); k = ((np.minimum(A, B) <= hi) & (np.maximum(A, B) >= lo)).all(1)
    if not k.any(): return False
    A, B = A[k], B[k]; d = B - A; e1, e2 = b - a, c - a; s = A - a; h = cross(d, e2[None]); det = h @ e1; ok = np.abs(det) > 1e-14; f = 1 / np.where(ok, det, 1.0); u = f * (s * h).sum(1); q = cross(s, e1[None]); v = f * (d * q).sum(1); t = f * (q @ e2)
    return bool(np.any(ok & (u > -m) & (v > -m) & (u + v < 1 + m) & (t > -m) & (t < 1 + m)))


def reduce(P, rng, sweeps=60):
    """list of polygons [n,3] -> {index: nodes left} of the polygons that could not be taken out"""
    P = {i: p.copy() for i, p in enumerate(P)}
    for _ in range(sweeps):
        n0 = sum(len(p) for p in P.values())
        for i in rng.permutation(list(P)):
            p = P[i]; o = [q for j, q in P.items() if j != i]; A = np.concatenate(o) if o else np.zeros((0, 3)); B = np.concatenate([np.roll(q, -1, 0) for q in o]) if o else np.zeros((0, 3)); k = int(rng.integers(len(p))); miss = 0
            while len(p) > 3 and miss < len(p):
                n = len(p); k %= n; a, b, c = p[k - 1], p[k], p[(k + 1) % n]; j = (k + 2 + np.arange(n - 4)) % n                    # own segments without a common vertex: from vertex k+2 to k-2
                if pierced(a, b, c, A, B) or (n > 4 and pierced(a, b, c, p[(k + 2 + np.arange(n - 4)) % n], p[(k + 3 + np.arange(n - 4)) % n])): miss += 1; k += 1
                else: p = np.delete(p, k, 0); miss = 0; k = int(rng.integers(len(p)))
            P[i] = p
            if len(p) == 3 and not pierced(p[0], p[1], p[2], A, B): del P[i]
        if not P or sum(len(p) for p in P.values()) == n0: break
    return {int(i): len(p) for i, p in P.items()}


def nullity(P, seed=0, p=2147483647):
    """certificate for the opposite: nullity of the Fox (Alexander) matrix of the link at random values of the variables, modulo a prime.  For n closed curves that can all be pulled apart it is at least n at
    every point, so a smaller value PROVES that some of them are linked."""
    rng = np.random.default_rng([seed, 5]); Q, _ = np.linalg.qr(rng.normal(size=(3, 3))); P = [q @ Q for q in P]; n = [len(q) for q in P]; off = np.r_[0, np.cumsum(n)]; A = np.concatenate(P); B = np.concatenate([np.roll(q, -1, 0) for q in P]); comp = np.repeat(np.arange(len(P)), n); X = []
    d = B - A
    for i in range(len(A)):                                                 # crossings of segment i with the later ones in the projection along the third axis
        j = np.arange(i + 1, len(A)); den = d[i, 0] * d[j, 1] - d[i, 1] * d[j, 0]; r = A[j] - A[i]
        with np.errstate(divide='ignore', invalid='ignore'): s = (r[:, 0] * d[j, 1] - r[:, 1] * d[j, 0]) / den; u = (r[:, 0] * d[i, 1] - r[:, 1] * d[i, 0]) / den
        for k in np.where((s > 0) & (s < 1) & (u > 0) & (u < 1))[0]:
            zi, zj = A[i, 2] + s[k] * d[i, 2], A[j[k], 2] + u[k] * d[j[k], 2]; a, b = (i + s[k], j[k] + u[k]) if zi > zj else (j[k] + u[k], i + s[k])          # a: position on the upper strand, b: on the lower one
            X.append((a, b, np.sign(d[int(a), 0] * d[int(b), 1] - d[int(a), 1] * d[int(b), 0])))
    und = [sorted(x[1] for x in X if comp[int(x[1])] == c) for c in range(len(P))]; start = np.r_[0, np.cumsum([max(len(u), 1) for u in und])]; t = [int(v) for v in rng.integers(2, p - 1, len(P))]
    arc = lambda pos: (lambda c: start[c] + (np.searchsorted(und[c], pos) % max(len(und[c]), 1)))(comp[int(pos)]); M = np.zeros((len(X), start[-1]), np.int64)          # arc k of a component ends at its undercrossing k
    for r, (a, b, sg) in enumerate(X):
        k = arc(a); c = comp[int(b)]; m = und[c].index(b); i, j = start[c] + m, start[c] + (m + 1) % len(und[c]); tk, ti = t[comp[int(a)]], t[c]
        if sg < 0: i, j = j, i                                                # x_j = x_k x_i x_k^-1 with i on one fixed side of the upper strand
        M[r, k] = (M[r, k] + 1 - ti) % p; M[r, i] = (M[r, i] + tk) % p; M[r, j] = (M[r, j] - 1) % p
    rank = 0
    for col in range(M.shape[1]):
        piv = np.nonzero(M[rank:, col])[0]
        if not len(piv): continue
        q = rank + piv[0]; M[[rank, q]] = M[[q, rank]]; M[rank] = M[rank] * pow(int(M[rank, col]), p - 2, p) % p; h = np.nonzero(M[:, col])[0]; h = h[h != rank]
        M[h] = (M[h] - M[h, col][:, None] * M[rank][None] % p) % p; rank += 1
        if rank == len(M): break
    return int(start[-1] - rank)


def sixteen(x, n):
    g = np.einsum('iak,qk->iqa', np.asarray(x)[:396].reshape(4, 3, 33), cb.basis(n)[0]); return [g[i] * cb.T_GROUP[G] for i in range(4) for G in range(4)]


def test(x, n=192, tries=6, seed=0):
    """{} : all coils can be pulled apart; otherwise {4 * coil + image: nodes left} of the best try"""
    best = None
    for t in range(tries):
        r = reduce(sixteen(x, n), np.random.default_rng([seed, t]))
        if best is None or len(r) < len(best): best = r
        if not best: break
    return best


if __name__ == '__main__':
    f = sys.argv[1]; k = int(sys.argv[2]) if len(sys.argv) > 2 else 0; n = int(sys.argv[3]) if len(sys.argv) > 3 else 192; m = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    if f.endswith('.json'): c, cur = cb.load_coils(f); x = np.r_[np.asarray(c).ravel(), np.asarray(cur)[1:]]
    else: x = np.load(f)['x'][k]
    r = test(x, n, m); print('coils that remain:', r if r else 'none - the sixteen coils can be pulled apart')
