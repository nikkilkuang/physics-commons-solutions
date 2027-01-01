"""R8: delta and W_1 = W_1^perp for non-CSS Pauli codes of my own, from their stabilizers.
Code: one Z_n qudit and one generator per cell, L = R (A,B)^T, A = prod_i (1-x^{g_i}), B = prod_j (1-x^{h_j}), sum g_i = sum h_j, k = l mod 2 (isotropic, not CSS).
Planons p_ij = prod_{i'!=i}(1-x^{g_i'}) prod_{j'!=j}(1-x^{h_j'}) of the plane <g_i,h_j>; string operators and closed loops are checked by polynomial arithmetic in R.
delta_a is the sum (8.2) of the braidings (6.1)."""
import sys, random, itertools, math
from collections import Counter
from flint import fmpz_mat
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))   # path changed, was the folder of abstract_theories.py
from abstract_theories import hnf, index, invariants, quotient_invariants, kernel_mod
def cl(f, n): return {k: v % n for k, v in f.items() if v % n}
def mulR(f, g, n):
    h = {}
    for a, c in f.items():
        for b, d in g.items(): e = tuple(x+y for x, y in zip(a, b)); h[e] = h.get(e, 0) + c*d
    return cl(h, n)
def addR(f, g, n, s=1):
    h = dict(f)
    for k, v in g.items(): h[k] = h.get(k, 0) + s*v
    return cl(h, n)
def barR(f): return {tuple(-x for x in k): v for k, v in f.items()}
def one(g): return {(0, 0, 0): 1, tuple(g): -1}
def prod(L, n):
    p = {(0, 0, 0): 1}
    for f in L: p = mulR(p, f, n)
    return p
def det3(a, b, c): return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
def cross(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def quotient_map(g, h):
    """unimodular U (rows) with U g, U h spanning f1 Z e1 + f2 Z e2 :  T/<g,h> = Z_f1 x Z_f2 x Z, v -> U v"""
    M = [[g[i], h[i]] for i in range(3)]; U = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
    def swap(i, j): M[i], M[j] = M[j], M[i]; U[i], U[j] = U[j], U[i]
    def addrow(i, j, c): M[i] = [x + c*y for x, y in zip(M[i], M[j])]; U[i] = [x + c*y for x, y in zip(U[i], U[j])]
    def addcol(i, j, c):
        for r in M: r[i] += c*r[j]
    def swapcol():
        for r in M: r[0], r[1] = r[1], r[0]
    s = 0
    for s in range(2):
        while True:
            nz = [(abs(M[i][j]), i, j) for i in range(s, 3) for j in range(s, 2) if M[i][j]]
            _, i, j = min(nz); 
            if i != s: swap(i, s)
            if j != s: swapcol()
            done = True
            for i in range(s+1, 3):
                c = M[i][s] // M[s][s]
                if c: addrow(i, s, -c)
                if M[i][s]: done = False
            for j in range(s+1, 2):
                c = M[s][j] // M[s][s]
                if c: addcol(j, s, -c)
                if M[s][j]: done = False
            if done: break
    f = (abs(M[0][0]), abs(M[1][1])); assert M[2] == [0, 0] and M[0][1] == 0 and M[1][0] == 0
    return U, f
class Plane:
    def __init__(s, n, g, h, others):
        s.n, s.g, s.h = n, g, h; s.U, s.f = quotient_map(g, h)
        p = {(0, 0, 0): 1}
        s.p = {s.q((0, 0, 0)): 1}
        for o in others: s.p = s.mul(s.p, {s.q((0, 0, 0)): 1, s.q(o): -1})
        hi, lo = max(e[2] for e in s.p), min(e[2] for e in s.p); s.lo, s.d = lo, hi - lo
        top = [e for e in s.p if e[2] == hi]; bot = [e for e in s.p if e[2] == lo]; assert len(top) == len(bot) == 1 and s.p[top[0]] in (1, n-1) and s.p[bot[0]] in (1, n-1)
        s.top, s.bot = top[0], bot[0]
        s.basis = [(a, b, e) for a in range(s.f[0]) for b in range(s.f[1]) for e in range(s.d)]; s.ix = {b: i for i, b in enumerate(s.basis)}
    def q(s, v):
        w = [sum(x*y for x, y in zip(r, v)) for r in s.U]; return (w[0] % s.f[0], w[1] % s.f[1], w[2])
    def m(s, a, b): return ((a[0]+b[0]) % s.f[0], (a[1]+b[1]) % s.f[1], a[2]+b[2])
    def inv(s, a): return (-a[0] % s.f[0], -a[1] % s.f[1], -a[2])
    def mul(s, f, g):
        h = {}
        for a, c in f.items():
            for b, d in g.items(): e = s.m(a, b); h[e] = h.get(e, 0) + c*d
        return cl(h, s.n)
    def proj(s, f):
        h = {}
        for a, c in f.items(): e = s.q(a); h[e] = h.get(e, 0) + c
        return cl(h, s.n)
    def divrem(s, f):                    # f = c p + r, r supported in 0 <= e < d
        f = dict(f); c = {}
        while f:
            e = max(f, key=lambda a: a[2])
            if e[2] >= s.d: lead = s.top
            else:
                e = min(f, key=lambda a: a[2])
                if e[2] < 0: lead = s.bot
                else: break
            m = s.m(e, s.inv(lead)); v = f[e]*s.p[lead] % s.n; c[m] = (c.get(m, 0) + v) % s.n
            f = cl({**f, **{s.m(m, b): f.get(s.m(m, b), 0) - v*w for b, w in s.p.items()}}, s.n)
        return cl(c, s.n), f
    def vec(s, f):
        r = s.divrem(f)[1]; v = [0]*len(s.basis)
        for e, c in r.items(): v[s.ix[e]] = c
        return v
def analyse(n, gs, hs, verbose=True, flip=None):
    k, l = len(gs), len(hs); assert tuple(map(sum, zip(*gs))) == tuple(map(sum, zip(*hs))) and (k - l) % 2 == 0
    A, B = prod([one(g) for g in gs], n), prod([one(h) for h in hs], n)
    assert addR(mulR(barR(A), B, n), mulR(barR(B), A, n), n, -1) == {}                                        # isotropic
    tot = tuple(-x for x in map(sum, zip(*gs))); u = {tot: (-1)**k}; assert barR(A) == mulR(u, A, n) and barR(B) == mulR(u, B, n)
    ubar = barR(u); eps = lambda pX, pZ: addR(mulR(barR(A), pZ, n), mulR(barR(B), pX, n), n, -1)                 # Omega(sigma, p)
    nor = lambda v: tuple(x // math.gcd(*v) for x in v)
    normals = {}
    for i, j in itertools.product(range(k), range(l)):
        c = cross(gs[i], hs[j]); assert any(c); c = nor(c); c = max(c, tuple(-x for x in c)); assert c not in normals, "planes coincide"; normals[c] = (i, j)
    P = []
    for i, j in itertools.product(range(k), range(l)):
        oth = [g for a, g in enumerate(gs) if a != i] + [h for b, h in enumerate(hs) if b != j]
        G, Hh = prod([one(g) for a, g in enumerate(gs) if a != i], n), prod([one(h) for b, h in enumerate(hs) if b != j], n); p = mulR(G, Hh, n)
        U1 = ({}, mulR(ubar, Hh, n)); U2 = (mulR({tot2: -c for tot2, c in ubar.items()}, G, n), {})
        assert eps(*U1) == mulR(one(gs[i]), p, n) and eps(*U2) == mulR(one(hs[j]), p, n)                       # string operators of the planon p
        loop = tuple(addR(mulR(one(hs[j]), a, n), mulR(one(gs[i]), b, n), n, -1) for a, b in zip(U1, U2)); lam = ubar
        assert loop == (mulR(lam, A, n), mulR(lam, B, n))                                                       # closed loop = sigma(lambda)
        E = Plane(n, gs[i], hs[j], oth); E.lam = lam
        # transverse translation g0 with (g_i, h_j, g0) positively oriented, power M that acts trivially on D_a
        g0 = next(e for s in (1, -1) for e in ((s, 0, 0), (0, s, 0), (0, 0, s)) if det3(gs[i], hs[j], e) > 0)
        unit = {E.q((0, 0, 0)): 1}; M = 1
        while E.divrem({E.q(tuple(M*x for x in g0)): 1})[1] != E.divrem(unit)[1]: M += 1
        gM = E.q(tuple(M*x for x in g0)); c, r = E.divrem(cl({gM: 1, E.q((0, 0, 0)): -1}, n)); assert r == {}      # (g-1) 1 = c p in Q_a
        # value on x': coefficient of g^k in  conj(c lam) x'   (c is represented by lifts; only its class in Z_n[T/T_a] matters)
        W = E.mul({E.inv(e): v for e, v in c.items()}, E.proj(barR(lam)))
        def val(x, E=E, W=W, gM=gM):                                                                             # delta_a(1, x), x a group element of T/T_a
            s = 0
            for e, v in W.items():
                y = E.m(e, x); q_, r_ = divmod(y[2], gM[2]) if gM[2] else (0, 1)
                if r_ == 0 and all((y[t] - q_*gM[t]) % E.f[t] == 0 for t in (0, 1)): s += v
            return s % n
        E.val = val; P.append(E)
    dims = [len(E.basis) for E in P]; dim = sum(dims); off = [sum(dims[:a]) for a in range(len(P))]
    J = [[0]*dim for _ in range(dim)]
    for a, E in enumerate(P):
        sg = -1 if flip == a else 1
        for x, bx in enumerate(E.basis):
            for y, by in enumerate(E.basis): J[off[a]+x][off[a]+y] = sg*E.val(E.m(by, E.inv(bx))) % n
    alt = all(J[i][i] == 0 and all((J[i][j] + J[j][i]) % n == 0 for j in range(i)) for i in range(dim))
    Lam = [[n if i == j else 0 for j in range(dim)] for i in range(dim)]
    # W_1: closure of the image of 1 under translations
    def tr(v, g):
        w = []
        for a, E in enumerate(P): w += E.vec(cl({E.m(b, E.q(g)): c for b, c in zip(E.basis, v[off[a]:off[a]+dims[a]]) if c}, n))
        return w
    v1 = sum((E.vec({E.q((0, 0, 0)): 1}) for E in P), []); L = hnf([v1] + Lam, dim)
    while True:
        new = hnf(L + [tr(v, g) for v in L for g in ((1, 0, 0), (0, 1, 0), (0, 0, 1))], dim)
        if new == L: break
        L = new
    # delta is well defined on D_a: check invariance of the form under translations (the basis elements are reduced mod p)
    inv = True
    for a, E in enumerate(P):
        for g in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            Tm = [E.vec({E.m(b, E.q(g)): 1}) for b in E.basis]; Ja = [r[off[a]:off[a]+dims[a]] for r in J[off[a]:off[a]+dims[a]]]
            for x in range(dims[a]):
                for y in range(dims[a]):
                    inv &= (sum(Tm[x][i]*Ja[i][j]*Tm[y][j] for i in range(dims[a]) if Tm[x][i] for j in range(dims[a]) if Tm[y][j]) - Ja[x][y]) % n == 0
    # S_a = R p_a is all of the a-oriented planons  <=>  W_1 meets D_a trivially (see the report)
    meet = True
    for a in range(len(P)):
        idx = [i for i in range(dim) if not off[a] <= i < off[a]+dims[a]] + list(range(off[a], off[a]+dims[a])); Hh = hnf([[r[i] for i in idx] for r in L], dim); m = dim - dims[a]
        meet &= all(all(x % n == 0 for x in r) for r in Hh if not any(r[:m]))
    iso = all(sum(p[i]*J[i][j]*q[j] for i in range(dim) if p[i] for j in range(dim) if J[i][j] and q[j]) % n == 0 for p in L for q in L)
    perp = hnf(kernel_mod([[sum(J[i][j]*v[j] for j in range(dim)) % n for i in range(dim)] for v in L], n, dim), dim); rad = hnf(kernel_mod([[J[i][j] for i in range(dim)] for j in range(dim)], n, dim), dim)
    nondeg = rad == hnf(Lam, dim); C = invariants(L, dim); W = quotient_invariants(L, Lam, dim)
    res = dict(alt=alt, inv=inv, meet=meet, iso=iso, nondeg=nondeg, eq=perp == L, C=dict(sorted(C.items())), W=dict(sorted(W.items())), Dim=dim)
    if verbose: print(n, gs, hs, res, flush=True)
    return res
if __name__ == '__main__':
    analyse(2, [(1,0,0),(0,1,0)], [(0,0,1),(1,1,-1)])
    analyse(4, [(1,0,0),(0,1,0)], [(0,0,1),(1,1,-1)])
    analyse(4, [(1,0,0),(0,1,1)], [(2,0,1),(-1,1,0)])
    analyse(9, [(1,0,0),(0,1,1)], [(2,0,1),(-1,1,0)])
    r = analyse(4, [(1,0,0),(0,1,1)], [(2,0,1),(-1,1,0)], flip=1)
