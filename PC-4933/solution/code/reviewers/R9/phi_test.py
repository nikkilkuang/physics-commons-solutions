"""R9: independent test of Proposition 12 (and of (6.1), (6.2), (P3)) from the definitions.  No Groebner bases: string operators are found by linear algebra
over Z_{p^k} in finite windows.  Laurent polynomials are dicts {(a,b,c): coefficient} in the lattice coordinates of T = Z^3 (eta = standard embedding).
Code: free stabilizer generators l_1..l_r in P = R^(2q), vectors of length 2q (X part, Z part).  Omega(u,v) = sum conj(u_X) v_Z - conj(u_Z) v_X.
y in L^* is given by the values y_j = y(l_j) in R;  y(sum c_j l_j) = sum conj(c_j) y_j."""
import sys, itertools, math, random, time
import numpy as np

def val(c, p, k):
    if c == 0: return k
    v = 0
    while c % p == 0: c //= p; v += 1
    return v
class Zn:
    def __init__(s, p, k): s.p, s.k, s.n = p, k, p**k
# ---------- polynomials
def pc(f, n): return {g: c % n for g, c in f.items() if c % n}
def padd(f, g, n, s=1):
    h = dict(f)
    for m, c in g.items(): h[m] = h.get(m, 0) + s*c
    return pc(h, n)
def pmul(f, g, n):
    h = {}
    for (a, b, c), u in f.items():
        for (d, e, i), v in g.items(): m = (a+d, b+e, c+i); h[m] = h.get(m, 0) + u*v
    return pc(h, n)
def bar(f): return {(-a, -b, -c): u for (a, b, c), u in f.items()}
def mon(g, c=1): return {tuple(g): c}
ONE = {(0, 0, 0): 1}
def one_minus(g, n): return padd(ONE, mon(g), n, -1)
def prod(fs, n):
    h = ONE
    for f in fs: h = pmul(h, f, n)
    return h
def vmul(f, v, n): return [pmul(f, w, n) for w in v]
def vadd(v, w, n, s=1): return [padd(a, b, n, s) for a, b in zip(v, w)]
def omega(u, v, n):
    q = len(u)//2; h = {}
    for i in range(q): h = padd(h, pmul(bar(u[i]), v[q+i], n), n); h = padd(h, pmul(bar(u[q+i]), v[i], n), n, -1)
    return h
# ---------- linear algebra over Z_{p^k}
def solve(M, V, p, k):
    """solution U of M U = V over Z_{p^k} (columns of V), or None.  Pivots of minimal valuation."""
    n = p**k; M = M % n; V = V % n; m, N = M.shape; A = np.concatenate([M, V], axis=1).astype(np.int64); used = np.zeros(m, bool); piv = []
    vals = np.array([val(c, p, k) for c in range(n)])
    for v in range(k):
        for i in range(m):
            if used[i]: continue
            row = A[i, :N]; idx = np.nonzero(vals[row] == v)[0]
            if len(idx) == 0: continue
            c = idx[0]; a = int(A[i, c]) // p**v; ia = pow(a, -1, n); A[i] = A[i]*ia % n         # pivot entry p^v
            col = A[:, c].copy(); col[i] = 0; col[used] = 0; rows = np.nonzero(col)[0]
            if len(rows): A[rows] = (A[rows] - np.outer(col[rows] // p**v, A[i])) % n
            used[i] = True; piv.append((i, c, v))
    if A[~used][:, N:].any(): return None
    U = np.zeros((N, V.shape[1]), dtype=np.int64)
    for (i, c, v) in reversed(piv):
        r = (A[i, N:] - A[i, :N] @ U + A[i, c]*U[c]) % n
        if (r % p**v).any(): return None
        U[c] = r // p**v
    return U
def box(supports, m):
    pts = [g for f in supports for g in f]; lo = [min(g[i] for g in pts)-m for i in range(3)]; hi = [max(g[i] for g in pts)+m for i in range(3)]
    return list(itertools.product(*[range(a, b+1) for a, b in zip(lo, hi)]))
def solve_poly(cols, rhs, p, k, maxm=6, semi=None):
    """cols: list of vectors (length e) of polynomials; rhs: list of vectors of length e.  Finds for every rhs polynomials c_i with sum_i c_i cols_i = rhs."""
    n = p**k; e = len(cols[0]); sup = [f for v in rhs for f in v if f]
    if not sup: return [[{} for _ in cols] for _ in rhs]
    for m in range(0, maxm+1):
        W = box(sup, m); unk = [(i, g) for i in range(len(cols)) for g in W]; eq = {}; ent = []
        for u, (i, g) in enumerate(unk):
            for j in range(e):
                for h, c in cols[i][j].items(): key = (j, (g[0]+h[0], g[1]+h[1], g[2]+h[2])); ent.append((eq.setdefault(key, len(eq)), u, c))
        ok = all((j, h) in eq for v in rhs for j in range(e) for h in v[j])
        if not ok: continue
        M = np.zeros((len(eq), len(unk)), dtype=np.int64)
        for r, u, c in ent: M[r, u] += c
        V = np.zeros((len(eq), len(rhs)), dtype=np.int64)
        for q, v in enumerate(rhs):
            for j in range(e):
                for h, c in v[j].items(): V[eq[(j, h)], q] = c
        U = solve(M, V, p, k)
        if U is None: continue
        out = []
        for q in range(len(rhs)):
            c = [{} for _ in cols]
            for u, (i, g) in enumerate(unk):
                if U[u, q] % n: c[i][g] = int(U[u, q] % n)
            for j in range(e):                                                        # verification
                s = {}
                for i in range(len(cols)): s = padd(s, pmul(c[i], cols[i][j], n), n)
                assert s == pc(rhs[q][j], n)
            out.append(c)
        return out
    raise RuntimeError("no solution in the windows tried")
# ---------- the code
class Code:
    def __init__(s, p, k, gens, planes, t, e1, e2, name=''):
        s.p, s.k, s.n, s.gens, s.planes, s.t, s.e1, s.e2, s.name = p, k, p**k, gens, planes, t, e1, e2, name; n = s.n; s.r = len(gens); s.q = len(gens[0])//2
        for u in gens:
            for v in gens: assert omega(u, v, n) == {}, "not isotropic"
        assert det(e1, e2, t) == 1; assert all(det(a, b, t) != 0 for a, b in planes)
        s.planes = [(a, b) if det(a, b, t) > 0 else (b, a) for a, b in planes]         # positively oriented with respect to normals with n_a . t > 0
        # columns of P -> L^*: unit vectors of P
        unit = [[ONE if i == j else {} for i in range(2*s.q)] for j in range(2*s.q)]; s.syn = [[omega(l, v, n) for l in gens] for v in unit]
    def string(s, ys):  return solve_poly(s.syn, ys, s.p, s.k)                         # u in P with Omega(l_j, u) = y_j
    def stab(s, vs): return solve_poly(s.gens, vs, s.p, s.k)                           # c with sum c_j l_j = v
    def ev(s, x, c):                                                                    # x(sum c_j l_j)
        h = {}
        for j in range(s.r): h = padd(h, pmul(bar(c[j]), x[j], s.n), s.n)
        return h
    def h(s):
        """h_(a,i) = e_i^r t^m in T_a, smallest r >= 1"""
        out = []
        for (a, b) in s.planes:
            H = []
            for e in (s.e1, s.e2):
                r = 1
                while True:
                    ms = [m for m in range(-60, 61) if inplane([r*e[i]+m*s.t[i] for i in range(3)], a, b, s.t)]
                    if ms: H.append((r, ms[0], tuple(r*e[i]+ms[0]*s.t[i] for i in range(3)))); break
                    r += 1
            out.append(H)
        return out
def det(u, v, w): return u[0]*(v[1]*w[2]-v[2]*w[1]) - u[1]*(v[0]*w[2]-v[2]*w[0]) + u[2]*(v[0]*w[1]-v[1]*w[0])
def inplane(w, a, b, t):
    if det(a, b, w) != 0: return False
    d = det(a, b, t); return det(w, b, t) % d == 0 and det(a, w, t) % d == 0             # w = (det(w,b,t) a + det(a,w,t) b)/d
def series(rm, n, K):
    """Delta = expansion of 1/prod(1-e^-r t^-m) in powers of 1/e minus the one in powers of e: dict i -> dict k -> coefficient, |i| <= K"""
    def conv(A, B):
        C = {}
        for i, f in A.items():
            for j, g in B.items():
                if abs(i+j) <= K:
                    h = C.setdefault(i+j, {})
                    for a, u in f.items():
                        for b, v in g.items(): h[a+b] = (h.get(a+b, 0) + u*v) % n
        return C
    P = {0: {0: 1}}; M = {0: {0: 1}}
    for r, m in rm:
        P = conv(P, {-r*j: {-m*j: 1} for j in range(0, K//r+1)}); M = conv(M, {r*j: {m*j: n-1} for j in range(1, K//r+1)})
    D = {i: dict(P.get(i, {})) for i in range(-K, K+1)}
    for i, f in M.items():
        for a, u in f.items(): D[i][a] = (D[i].get(a, 0) - u) % n
    return {i: {a: u for a, u in f.items() if u} for i, f in D.items()}
class Phi:
    def __init__(s, code, xs, ys, K=90):
        """b(x,y) by (8.5) for all x in xs, y in ys (lists of elements of L^* = R^r)"""
        n = code.n; s.c = code; H = code.h(); s.H = H; s.K = K
        f1 = prod([one_minus(h[0][2], n) for h in H], n); f2 = prod([one_minus(h[1][2], n) for h in H], n)
        U = code.string([vmul(f1, y, n) for y in ys]); V = code.string([vmul(f2, y, n) for y in ys])
        Lam = [vadd(vmul(f2, u, n), vmul(f1, v, n), n, -1) for u, v in zip(U, V)]; C = code.stab(Lam)
        s.b = [[code.ev(x, c) for c in C] for x in xs]
        s.D1 = series([(h[0][0], h[0][1]) for h in H], n, K); s.D2 = series([(h[1][0], h[1][1]) for h in H], n, K); s.d1 = sum(h[0][0] for h in H); s.d2 = sum(h[1][0] for h in H)
        s.cache = {}
        e1, e2, t = code.e1, code.e2, code.t
        s.co = lambda g: (det(g, e2, t), det(e1, g, t), det(e1, e2, g))                    # g = e1^i e2^j t^k
        s.bc = [[{s.co(g): u for g, u in f.items()} for f in row] for row in s.b]
    def D12(s, i, j):
        if (i, j) not in s.cache:
            h = {}; n = s.c.n
            assert abs(i) <= s.K and abs(j) <= s.K, "series too short"
            for a, u in s.D1[i].items():
                for b, v in s.D2[j].items(): h[a+b] = (h.get(a+b, 0) + u*v) % n
            s.cache[(i, j)] = {a: u for a, u in h.items() if u}
        return s.cache[(i, j)]
    def line(s, a, b, i, j):
        """dict k -> Phi(x_a)(e1^i e2^j t^k y_b) = coefficient of e1^i e2^j t^k in b(x_a,y_b) Delta_1 Delta_2"""
        h = {}; n = s.c.n
        for (i1, j1, k1), u in s.bc[a][b].items():
            for k, v in s.D12(i-i1, j-j1).items(): h[k+k1] = (h.get(k+k1, 0) + u*v) % n
        return {k: v for k, v in h.items() if v}
    def at(s, a, b, g): i, j, k = s.co(g); return s.line(a, b, i, j).get(k, 0)
def loops(code, ps, h1, h2):
    """l_p = (1-h2) u_1 - (1-h1) u_2, with u_i"""
    n = code.n; u1 = code.string([vmul(one_minus(h1, n), p, n) for p in ps]); u2 = code.string([vmul(one_minus(h2, n), p, n) for p in ps])
    l = [vadd(vmul(one_minus(h2, n), a, n), vmul(one_minus(h1, n), b, n), n, -1) for a, b in zip(u1, u2)]
    return u1, u2, code.stab(l)
def eps(f, a, b, t, n, g=(0, 0, 0)):                                                    # sum of the coefficients of f at the elements of g T_a
    return sum(u for m, u in f.items() if inplane([m[i]-g[i] for i in range(3)], a, b, t)) % n
def is_zero(code, y):
    try: solve_poly(code.syn, [y], code.p, code.k, maxm=3); return True
    except RuntimeError: return False
def run(code, planons, seed=0, R=3, Ns=(1, 2, 3), verbose=True):
    """planons: list of (index of the plane, element of L^*)"""
    n = code.n; r = code.r; rnd = random.Random(seed); t0 = time.time()
    E = [[ONE if i == j else {} for i in range(r)] for j in range(r)]                    # generators of S
    ps = [p for _, p in planons]; F = Phi(code, E, E + ps); H = F.H
    print(f"{code.name}, n={n}: t={code.t} e1={code.e1} e2={code.e2}; (r,m): {[[h[0][:2], h[1][:2]] for h in H]}; index of <h_a1,h_a2> in T_a: "
          f"{[det(h[0][2], h[1][2], code.t)//det(a, b, code.t) for h, (a, b) in zip(H, code.planes)]}; dims {F.d1},{F.d2}", flush=True)
    cube = list(itertools.product(range(-R, R+1), repeat=3))
    # T1: Phi(x) vanishes on the relations of S, and Phi(relation) = 0   (relations: syndromes of the unit vectors of P)
    ok1 = ok2 = True; nz = 0
    for rel in code.syn:
        for a in range(r):
            for g in rnd.sample(cube, 60):
                v = sum(u*F.at(a, j, tuple(g[i]+m[i] for i in range(3))) for j in range(r) for m, u in rel[j].items()) % n; ok1 &= v == 0
                v = sum(u*F.at(j, a, tuple(g[i]-m[i] for i in range(3))) for j in range(r) for m, u in rel[j].items()) % n; ok2 &= v == 0
    # T2: planons: Phi(x)(g p) = (6.1), computed with a basis of T_a;  also linearity: Phi(x)(p) from b(x,p) and from b(x, generators)
    ok3 = ok4 = ok5 = ok6 = True
    for a in sorted({a for a, _ in planons}):
        h1, h2 = code.planes[a]; idx = [i for i, (c, _) in enumerate(planons) if c == a]; P = [ps[i] for i in idx]; u1, u2, l = loops(code, P, h1, h2)
        for q, i in enumerate(idx):
            for x in range(r):
                f = code.ev(E[x], l[q])
                for g in cube:
                    want = eps(f, h1, h2, code.t, n, g); nz += want != 0                 # <g p, x>_a = sum of the coefficients of x(g l_p) = g^-1 x(l_p) on T_a
                    ok3 &= F.at(x, r+i, g) == want
                    if rnd.random() < .1:
                        ok4 &= want == sum(u*F.at(x, j, tuple(g[c]+m[c] for c in range(3))) for j in range(r) for m, u in ps[i][j].items()) % n
            for q2 in range(len(idx)):                                                   # (6.2) and (P3) for all translates
                f = code.ev(P[q2], l[q]); f2 = code.ev(P[q], l[q2]); w = omega(u2[q], u1[q2], n); w2 = omega(u1[q], u2[q2], n)
                for g in cube:
                    v = eps(f, h1, h2, code.t, n, g)                                      # <p, g^-1 p'>
                    ok5 &= v == eps(w, h1, h2, code.t, n, g) and v == -eps(w2, h1, h2, code.t, n, g) % n
                    ok6 &= v == eps(f2, h1, h2, code.t, n, tuple(-c for c in g))
    print(f"   Phi(x) = 0 on relations {ok1}, Phi(relation) = 0 {ok2}; planons: Phi(x)(gp) = (6.1) {ok3} ({nz} nonzero values), linear in y {ok4}; (6.2) {ok5}, (P3) {ok6}   [{time.time()-t0:.1f} s]", flush=True)
    # T4: the pairing on S/(t^N-1)S is perfect: order of the image of the Gram matrix = |S/(t^N-1)S|
    res = []
    for N in Ns:
        B = [(j, i1, i2, k) for j in range(r) for i1 in range(F.d1) for i2 in range(F.d2) for k in range(N)]; pos = {b: i for i, b in enumerate(B)}
        G = np.zeros((len(B), len(B)), dtype=np.int64); memo = {}
        for (j, i1, i2, k), row in pos.items():
            for (j2, l1, l2, k2), col in pos.items():
                key = (j, j2, l1-i1, l2-i2)
                if key not in memo:
                    z = [0]*N
                    for kk, u in F.line(*key).items(): z[kk % N] = (z[kk % N] + u) % n
                    memo[key] = z
                G[row, col] = memo[key][(k2-k) % N]
        im = order_rows(G, code.p, code.k)
        # |S/(t^N-1)|: reduce the relations modulo f_1, f_2 (which kill S) and t^N-1
        f1 = prod([one_minus(h[0][2], n) for h in H], n); f2 = prod([one_minus(h[1][2], n) for h in H], n)
        red = Reducer(F, f1, f2, N); rel = []
        for s in code.syn:
            for i1 in range(F.d1):
                for i2 in range(F.d2):
                    for k in range(N):
                        v = np.zeros(len(B), dtype=np.int64)
                        for j in range(r):
                            for m, u in s[j].items():
                                a, b, c = F.co(m)
                                for (x1, x2, x3), w in red(a+i1, b+i2, c+k).items(): v[pos[(j, x1, x2, x3)]] += u*w
                        rel.append(v % n)
        size = n**len(B) // order_rows(np.array(rel), code.p, code.k); res.append((N, im == size, size))
    print(f"   pairing on S/(t^N-1)S perfect: {[(N, ok) for N, ok, _ in res]}, orders {[f'{code.p}^{round(math.log(s, code.p))}' for _, _, s in res]}   [{time.time()-t0:.1f} s]", flush=True)
    return ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and all(o for _, o, _ in res)
class Reducer:
    """normal form of e1^a e2^b t^c modulo f1, f2 (monic in e1, e2 up to units) and t^N-1: dict (i1,i2,k) -> coefficient"""
    def __init__(s, F, f1, f2, N):
        s.N, s.n = N, F.c.n; s.m = {}
        for w, f, d in ((0, f1, F.d1), (1, f2, F.d2)):
            co = {}
            for g, u in f.items(): c = F.co(g); assert c[1-w] == 0; co.setdefault(c[w], {})[c[2]] = u
            assert min(co) == 0 and max(co) == d and len(co[0]) == len(co[d]) == 1
            s.m[w] = (d, co)
    def one(s, w, a):                                                                    # e_w^a = sum over 0 <= i < d: dict (i,k) -> coefficient, k modulo N
        if not hasattr(s, 'memo'): s.memo = {}
        if (w, a) in s.memo: return s.memo[(w, a)]
        d, co = s.m[w]; n, N = s.n, s.N
        if 0 <= a < d: r = {(a, 0): 1}
        else:
            r = {}; lead = d if a >= d else 0; (kl, ul), = co[lead].items(); iu = pow(ul, -1, n)
            for i, f in co.items():
                if i == lead: continue
                for k, u in f.items():
                    for (i2, k2), v in s.one(w, a-lead+i).items(): m = (i2, (k-kl+k2) % N); r[m] = (r.get(m, 0) - iu*u*v) % n
        s.memo[(w, a)] = r; return r
    def __call__(s, a, b, c):
        out = {}
        for (i, k), u in s.one(0, a).items():
            for (j, l), v in s.one(1, b).items(): m = (i, j, (k+l+c) % s.N); out[m] = (out.get(m, 0) + u*v) % s.n
        return out
def order_rows(M, p, k):
    """order of the subgroup of (Z_{p^k})^c generated by the rows"""
    n = p**k; A = np.array(M, dtype=np.int64) % n; vals = np.array([val(c, p, k) for c in range(n)]); used = np.zeros(len(A), bool); o = 1
    for v in range(k):
        for i in range(len(A)):
            if used[i]: continue
            idx = np.nonzero(vals[A[i]] == v)[0]
            if len(idx) == 0: continue
            c = idx[0]; ia = pow(int(A[i, c]) // p**v, -1, n); A[i] = A[i]*ia % n; col = A[:, c].copy(); col[i] = 0; col[used] = 0; rows = np.nonzero(col)[0]
            if len(rows): A[rows] = (A[rows] - np.outer(col[rows] // p**v, A[i])) % n
            used[i] = True; o *= p**(k-v)
    return o
def xcube(p, k, t, e1, e2):
    n = p**k; X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); m = lambda g: one_minus(g, n); i = lambda g: tuple(-c for c in g); neg = lambda f: pc({a: -b for a, b in f.items()}, n)
    c = [pmul(m(Y), m(Z), n), pmul(m(Z), m(X), n), pmul(m(X), m(Y), n), {}, {}, {}]; v1 = [{}, {}, {}, m(i(X)), neg(m(i(Y))), {}]; v2 = [{}, {}, {}, {}, m(i(Y)), neg(m(i(Z)))]
    code = Code(p, k, [c, v1, v2], [(Y, Z), (Z, X), (X, Y)], t, e1, e2, 'X-cube')
    pl = []
    for a, g in enumerate((X, Y, Z)):                                                    # fracton dipoles; lineon dipoles alpha_a * generator
        pl.append((a, [m(g), {}, {}])); al = prod([m(h) for h in (X, Y, Z) if h != g], n)
        # alpha_a with g_ab in T_b transverse to a:  g_ab = translation g itself lies in the other two planes
        al = pmul(m(g), m(g), n); pl.append((a, [{}, al, {}])); pl.append((a, [{}, {}, al])); pl.append((a, [m(g), pmul(al, mon((1, 0, 1)), n), {}]))
    return code, pl
def onegen(p, k, As, Bs, t, e1, e2, name):
    n = p**k; m = lambda g: one_minus(g, n); add = lambda gs: tuple(sum(g[i] for g in gs) for i in range(3)); assert add(As) == add(Bs) and len(As) % 2 == len(Bs) % 2
    A, B = prod([m(a) for a in As], n), prod([m(b) for b in Bs], n); planes = [(a, b) for a in As for b in Bs]
    pl = []
    for i, a in enumerate(As):
        for j, b in enumerate(Bs):                                                      # S = R/(conj A, conj B); the planon (conj A/(1-conj a)) (conj B/(1-conj b))
            f = bar(pmul(prod([m(c) for q, c in enumerate(As) if q != i], n), prod([m(c) for q, c in enumerate(Bs) if q != j], n), n)); pl.append((i*len(Bs)+j, [f]))
    planes = [primitive(a, b) for a, b in planes]
    return Code(p, k, [[A, B]], planes, t, e1, e2, name), pl
def primitive(a, b):
    """basis of the saturation of <a,b> is not taken: T_a = <a,b> for R/(1-a,1-b)"""
    return (a, b)
def basis_for(planes, rnd=None, size=3):
    """smallest t transverse to all planes, and e1, e2 with det(e1,e2,t) = 1; with rnd: a random choice"""
    B = [g for g in itertools.product(range(-size, size+1), repeat=3) if g != (0, 0, 0)]; nor = lambda g: sum(c*c for c in g)
    ts = sorted((g for g in B if math.gcd(*g) == 1 and all(det(a, b, g) for a, b in planes)), key=nor); t = ts[0] if rnd is None else rnd.choice(ts[:12])
    S = sorted((g for g in B if nor(g) <= 3), key=nor); pr = [(e, f) for e in S for f in S if det(e, f, t) == 1]; pr.sort(key=lambda q: nor(q[0])+nor(q[1]))
    e = pr[0] if rnd is None else rnd.choice(pr[:12]); return t, e[0], e[1]
if __name__ == '__main__':
    X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1); what = sys.argv[1]; p, k = int(sys.argv[2]), int(sys.argv[3])
    if what == 'xcube':
        c, pl = xcube(p, k, (1, 1, 1), X, Y); print(run(c, pl))
    if what == 'xcube2':
        rnd = random.Random(int(sys.argv[4]))
        while True:
            t = tuple(rnd.choice((-3, -2, -1, 1, 2, 3)) for _ in range(3))
            if math.gcd(*t) != 1: continue
            S = [g for g in itertools.product((-1, 0, 1), repeat=3)]; pr = [(e, f) for e in S for f in S if det(e, f, t) == 1]
            if pr: break
        e1, e2 = rnd.choice(pr); c, pl = xcube(p, k, t, e1, e2); print(run(c, pl))
    if what == 'chamon':
        W = (1, 1, -1); pl0 = [(a, b) for a in (X, Y) for b in (Z, W)]; t, e1, e2 = basis_for(pl0); c, pl = onegen(p, k, [X, Y], [Z, W], t, e1, e2, 'one generator, (1-x)(1-y),(1-z)(1-w)'); print(run(c, pl))
    if what == 'random':
        rnd = random.Random(int(sys.argv[4]))
        while True:
            g = lambda: tuple(rnd.randint(-1, 1) for _ in range(3)); A1, A2, B1 = g(), g(), g(); B2 = tuple(A1[i]+A2[i]-B1[i] for i in range(3)); d = [A1, A2, B1, B2]
            if any(math.gcd(*v) != 1 for v in d): continue
            par = lambda u, v: all(u[i]*v[j] == u[j]*v[i] for i in range(3) for j in range(3))
            if any(par(d[i], d[j]) for i in range(4) for j in range(i)): continue
            pls = [(a, b) for a in (A1, A2) for b in (B1, B2)]; nv = [tuple(det(u, a, b) for u in (X, Y, Z)) for a, b in pls]
            if any(par(nv[i], nv[j]) for i in range(4) for j in range(i)): continue
            try: t, e1, e2 = basis_for(pls, rnd, 2)
            except IndexError: continue
            break
        c, pl = onegen(p, k, [A1, A2], [B1, B2], t, e1, e2, f'one generator, a={A1},{A2} b={B1},{B2}'); print(run(c, pl))
