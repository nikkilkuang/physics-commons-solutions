"""check_section9.py : the abstract planon-modular p-theories of solution.md, Section 9.
Input: the pairings and the subgroups W only.  Elements of B = Z_n[T,1/T] are dicts {exponent: coefficient}.
(a) axioms (P1), (P3) and Lemma 11 on random elements, delta_a by the sum (8.2) for g = T, T^2, T^3;
(b) D, W_1, W_1^perp, C by enumeration of the finite group D; comparison with the numbers in the text and with Theorem B."""
import random, itertools, sys
import numpy as np
from flint import fmpz_mat
from collections import Counter
rnd = random.Random(1)
def clean(f, n): return {k: c % n for k, c in f.items() if c % n}
def add(f, g, n, s=1): return clean({k: f.get(k, 0) + s*g.get(k, 0) for k in set(f) | set(g)}, n)
def sh(f, i): return {k+i: c for k, c in f.items()}
def eps(f, n): return sum(f.values()) % n
def c0(f, g, n, i=0): return sum(c*g.get(k-i, 0) for k, c in f.items()) % n        # coefficient of 1 in  conj(f) T^i g
def ran(n): return clean({rnd.randint(-4, 4): rnd.randint(0, n-1) for _ in range(5)}, n)
def div(p, n):                                   # h with (T-1) h = p   (p with sum of coefficients 0)
    assert eps(p, n) == 0; h = {}; s = 0
    if p:
        for k in range(min(p), max(p)+1): s += p.get(k, 0); h[k] = -s
    return clean(h, n)
# pairings <p,x>_a on S_a x Q_a; p, x are tuples of elements of B (one or two components), p in ((T-1)B)^r
def pair1(p, x, n): return c0(p[0], x[0], n)                                            # lineon-type sector paired with itself: coefficient of 1 in p conj(x)
def bet(f, g, n):                                # sum_i f_i sum_{l<=i} g_l, finite if f(1) = 0 or g(1) = 0 ; the sums over i are taken up to a height where they are constant
    lo, hi = min([*f, *g, 0]) - 1, max([*f, *g, 0]) + 1; s = r = 0
    for i in range(lo, hi+1): r += g.get(i, 0); s += f.get(i, 0)*r
    return s % n
def pair2(p, x, n):                              # X-cube: beta_a(f,g') + beta_a(f',g);  the same by hand with p = ((T-1)h, (T-1)k): sum h_i g'_(i+1) - sum k_i f'_i
    v = (bet(p[0], x[1], n) + bet(x[0], p[1], n)) % n; h, k = div(p[0], n), div(p[1], n)
    assert v == (c0(h, x[1], n, -1) - c0(k, x[0], n)) % n; return v
def delta(pair, q, q1, n, m):                    # (8.2) with g = T^m
    p = tuple(add(sh(f, m), f, n, -1) for f in q)
    return sum(pair(tuple(sh(f, m*k) for f in p), q1, n) for k in range(-40, 41)) % n
def axioms(pair, r, n, trials=60):
    ok = True
    for _ in range(trials):
        q, q1 = tuple(ran(n) for _ in range(r)), tuple(ran(n) for _ in range(r))
        p, p1 = (tuple(add(sh(f, 1), f, n, -1) for f in z) for z in (q, q1))
        ok &= pair(p, p1, n) == pair(p1, p, n)                                             # (P3)
        ok &= pair(tuple(sh(f, 1) for f in p), tuple(sh(f, 1) for f in q1), n) == pair(p, q1, n)       # (P1)
        want = 0 if r == 1 else (eps(q[0], n)*eps(q1[1], n) - eps(q[1], n)*eps(q1[0], n)) % n
        ok &= all(delta(pair, q, q1, n, m) == want for m in (1, 2, 3))                     # independent of g, value on D_a = B^r/((T-1)B)^r
        ok &= delta(pair, q, q, n, 1) == 0                                                  # alternating
    return ok
def gtype(gens, r, n):                           # Z_n^r / <gens>
    M = fmpz_mat([list(g) for g in gens] + [[n if i == j else 0 for j in range(r)] for i in range(r)]); d = M.snf(); c = Counter(abs(int(d[i, i])) for i in range(r)); c.pop(1, None)
    return ' x '.join(f'Z_{k}^{e}' for k, e in sorted(c.items())) or '0'
def finite(name, n, k, r, gens):                 # k orientations, D = Z_n^(k r) (coordinates: component 1 of all a, then component 2), W_1 = <gens>
    dim = k*r; D = np.array(list(itertools.product(range(n), repeat=dim)), dtype=np.int64)
    J = np.zeros((dim, dim), dtype=np.int64)
    if r == 2:
        for a in range(k): J[a, k+a] = 1; J[k+a, a] = -1
    G = np.array(gens, dtype=np.int64); perp = ((D @ J @ G.T) % n == 0).all(axis=1); nperp = int(perp.sum())
    W = {tuple(v) for v in (np.array(list(itertools.product(range(n), repeat=len(gens)))) @ G) % n}; nW, nD = len(W), len(D)
    iso = ((G @ J @ G.T) % n == 0).all(); nondeg = int(((D @ J) % n == 0).all(axis=1).sum()) == 1
    # planon-modular theory with S_a = ((T-1)B)^r, Q_a = B^r:  W_1 meets no D_a, and W_1 -> D_a is onto
    coord = [[a + k*c for c in range(r)] for a in range(k)]
    good = all(not any(any(v) and all(v[i] == 0 for i in range(dim) if i not in coord[a]) for v in W) and len({tuple(v[i] for i in coord[a]) for v in W}) == n**r for a in range(k))
    inside = all(tuple(v) in W for v in D[perp])
    print(f"{name}, n={n}: S_a, Q_a as stated {good}; |D|={nD}, |W1|={nW}, |C|={nD//nW}, C = {gtype(gens, dim, n)}, |W1^perp|={nperp}; W1 isotropic {iso}, delta nondegenerate {nondeg}, W1^perp in W1 {inside}, |C|/|W1| = {nD/nW**2:g}")
def two(A, B, k): return [tuple(v) + (0,)*k for v in A] + [(0,)*k + tuple(v) for v in B]
for n in (2, 3, 4, 5, 6, 8, 9): print(f"axioms and Lemma 11, n={n}: self-paired sector {axioms(pair1, 1, n)}, X-cube pairing {axioms(pair2, 2, n)}")
for n in (2, 3, 4, 6): finite("lineon-type sector paired with itself (3 planes)", n, 3, 1, [(1, -1, 0), (0, 1, -1)])
for n in (2, 3, 4, 6): finite("the same with 2 planes: C = W1 although W1 != W1^perp", n, 2, 1, [(1, 1)])
for n in (2, 3, 4, 6): finite("X-cube (3 planes)", n, 3, 2, two([(1, 1, 1)], [(1, -1, 0), (0, 1, -1)], 3))
for n in (2, 3, 4, 5): finite("(A) without (B) (4 planes)", n, 4, 2, two([(1, 1, 1, 1)], [(1, -1, 1, -1)], 4))
for n in (3, 5, 9): finite("(A) without (B) (3 planes, n odd)", n, 3, 2, two([(1, 1, 1)], [(1, 1, -2)], 3))
finite("(B) without (A) (3 planes)", 3, 3, 2, two([(1, -1, 0), (0, 1, -1)], [(1, -1, 0), (0, 1, -1)], 3))
