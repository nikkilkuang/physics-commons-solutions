"""R8: random planon-modular p-theories of my own design; tests of Lemma 11 and Theorem B.
A theory: orientations a with primitive covectors nu_a (T_a = ker nu_a), Q_a = sum_i Z_{d_i}[t^+-], a T-invariant subgroup V of G = sum_a Q_a/(t^M-1)Q_a
with full projections, S = preimage of V, and Hermitian forms H_a = c^a/(t^M-1) on Q_a with H_a(S_a,Q_a) in B; <p,x>_a = constant term of H_a(p,x_a).
Every alternating invariant form on D_a = Q_a/S_a is realized this way, so I can prescribe it (y) and then recompute it by the sums (8.2) of the text."""
import random, itertools, sys, math
from collections import Counter
from flint import fmpz_mat
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
NCASES = int(sys.argv[2]) if len(sys.argv) > 2 else 40

# ---------- integer lattices containing diag(d)
def hnf(rows, dim):
    if not rows: return []
    H = fmpz_mat([list(map(int, r)) for r in rows]).hnf(); out = []
    for i in range(H.nrows()):
        r = [int(H[i, j]) for j in range(dim)]
        if any(r): out.append(r)
    return out
def index(L, dim):                      # [Z^dim : L]
    H = hnf(L, dim); assert len(H) == dim; o = 1
    for i in range(dim): o *= abs(H[i][i])
    return o
def invariants(L, dim):                 # elementary divisors > 1 of Z^dim / L, as p-power multiset
    if dim == 0: return Counter()
    D = fmpz_mat(L).snf(); c = Counter()
    for i in range(dim):
        x = abs(int(D[i, i])); assert x; p = 2
        while x > 1:
            e = 1
            while x % p == 0: x //= p; e *= p
            if e > 1: c[e] += 1
            p += 1
    return c
def quotient_invariants(big, small, dim):    # big/small, both full rank lattices, small in big
    B = hnf(big, dim); X = fmpz_mat(B).inv(); S = fmpz_mat(hnf(small, dim)); R = S * X      # rational matrix with integer entries
    M = [[R[i, j] for j in range(dim)] for i in range(dim)]
    assert all(e.q == 1 for r in M for e in r)
    return invariants([[int(e.p) for e in r] for r in M], dim)
def kernel_mod(A, n, N):                # { y in Z^N : A y = 0 mod n }, A list of rows ; lattice basis
    m = len(A)
    if m == 0: return [[1 if i == j else 0 for j in range(N)] for i in range(N)]
    # reduce A first
    A = [r for r in hnf(list(A) + [[n if i == j else 0 for j in range(N)] for i in range(N)], N)]; m = len(A)
    rows = [[A[k][j] for k in range(m)] + [1 if i == j else 0 for i in range(N)] for j in range(N)] + [[n if k == l else 0 for k in range(m)] + [0]*N for l in range(m)]
    H = hnf(rows, m + N)
    return [r[m:] for r in H if not any(r[:m])]

# ---------- Laurent polynomials mod n
def cl(f, n): return {k: v % n for k, v in f.items() if v % n}
def add(f, g, n, s=1):
    h = dict(f)
    for k, v in g.items(): h[k] = h.get(k, 0) + s*v
    return cl(h, n)
def mul(f, g, n):
    h = {}
    for i, a in f.items():
        for j, b in g.items(): h[i+j] = h.get(i+j, 0) + a*b
    return cl(h, n)
def bar(f): return {-k: v for k, v in f.items()}
def sh(f, i): return {k+i: v for k, v in f.items()}
def divtm(f, m, n):                     # f/(t^m-1), must be exact
    f = dict(f); q = {}
    while f:
        k = max(f); v = f.pop(k) % n
        if v: q[k-m] = v; f[k-m] = (f.get(k-m, 0) + v) % n
        if k < -10**4: raise ValueError
        if f and max(f) < min(q, default=0) - 5*m - 400: raise ValueError("not divisible")
        f = {a: b for a, b in f.items() if b}
    return q
def primes(n): return [p for p in range(2, n+1) if n % p == 0 and all(p % q for q in range(2, p))]

class Theory: pass
def make(n, nus, ds, M, ngen, iso, spread=2, degbias=False, tries=200, plain=False):
    """returns a Theory or None"""
    T = Theory(); T.n, T.nus, T.ds, T.M = n, nus, ds, M; k = len(nus); T.k = k
    T.coord = [(a, i, l) for a in range(k) for i in range(len(ds[a])) for l in range(M)]; T.ix = {c: j for j, c in enumerate(T.coord)}; dim = len(T.coord); T.dim = dim
    mod = [ds[a][i] for (a, i, l) in T.coord]; T.mod = mod; Lam = [[mod[j] if i == j else 0 for j in range(dim)] for i in range(dim)]
    def act(g, v):
        w = [0]*dim
        for j, (a, i, l) in enumerate(T.coord):
            if v[j]: w[T.ix[(a, i, (l + sum(x*y for x, y in zip(nus[a], g))) % M)]] += v[j]
        return w
    T.act = act
    for _ in range(tries):
        gens = []
        for _ in range(ngen):
            v = [rnd.randrange(mod[j]) if rnd.random() < .5 else 0 for j in range(dim)]; gens.append(v)
        rows = [act(g, v) for v in gens for g in itertools.product(range(M), repeat=3)]
        V = hnf(rows + Lam, dim)
        # projections onto every G_a are onto?
        ok = True; Va = []
        for a in range(k):
            A = [j for j in range(dim) if T.coord[j][0] == a]; o = [j for j in range(dim) if T.coord[j][0] != a]
            if index([[r[j] for j in A] for r in V], len(A)) != 1: ok = False; break
            H = hnf([[r[j] for j in o] + [r[j] for j in A] for r in V], dim); Va.append([r[len(o):] for r in H if not any(r[:len(o)])])
        if ok: break
    else: return None
    T.V, T.Va, T.gens = V, Va, gens
    # unknowns y^a_{ijl} = delta_a(e_i, t^l e_j)
    U = [(a, i, j, l) for a in range(k) for i in range(len(ds[a])) for j in range(len(ds[a])) for l in range(M)]; ux = {u: s for s, u in enumerate(U)}; N = len(U)
    A = []
    def row(terms):
        r = [0]*N
        for u, c in terms: r[ux[u]] += c
        A.append(r)
    for (a, i, j, l) in U:
        row([((a, i, j, l), 1), ((a, j, i, (-l) % M), 1)])
        if i == j and l == 0: row([((a, i, i, 0), 1)])
        row([((a, i, j, l), math.gcd(ds[a][i], ds[a][j]))])
    def dl(v, w, a):                    # terms of delta_a(v_a, w_a)
        t = []
        for i in range(len(ds[a])):
            for l in range(M):
                c = v[T.ix[(a, i, l)]]
                if c:
                    for j in range(len(ds[a])):
                        for l2 in range(M):
                            c2 = w[T.ix[(a, j, l2)]]
                            if c2: t.append(((a, i, j, (l2-l) % M), c*c2))
        return t
    for a in range(k):
        idx = [j for j in range(dim) if T.coord[j][0] == a]
        for s in Va[a]:
            full = [0]*dim
            for q, j in enumerate(idx): full[j] = s[q]
            for j in range(len(ds[a])):
                e = [0]*dim; e[T.ix[(a, j, 0)]] = 1; row(dl(full, e, a)); 
    if iso:
        G = [act(g, v) for v in gens for g in itertools.product(range(M), repeat=3)]
        for v in gens:
            for w in G: row(sum((dl(v, w, a) for a in range(k)), []))
    K = kernel_mod(A, n, N)
    y = [0]*N
    for b in K:
        c = rnd.randrange(n)
        if degbias and rnd.random() < .5: c = 0
        y = [(p + c*q) % n for p, q in zip(y, b)]
    T.y = {u: y[ux[u]] for u in U}
    # Hermitian forms
    T.c = []
    for a in range(k):
        r = len(ds[a])
        for _ in range(50):
            c = [[None]*r for _ in range(r)]
            for i in range(r):
                for j in range(i, r):
                    f0 = n // math.gcd(ds[a][i], ds[a][j]); f = {rnd.randint(-spread, spread): f0*rnd.randrange(n) for _ in range(rnd.randint(1, 3))}
                    if plain and rnd.random() < .95: f = {}
                    base = {l: T.y[(a, i, j, l)] for l in range(M)}
                    if i < j:
                        c[i][j] = add(base, add(sh(f, M), f, n, -1), n); c[j][i] = cl({M-e: -v for e, v in c[i][j].items()}, n)
                    else:
                        g = add(f, bar(f), n); 
                        c[i][i] = add(base, add(sh(g, M), g, n, -1), n); assert c[i][i] == cl({M-e: -v for e, v in c[i][i].items()}, n), (c[i][i],)
            if all(det_nonzero(c, ds[a], n, p) for p in primes(n) if any(d % p == 0 for d in ds[a])): break
        else: return None
        T.c.append(c)
    return T
def det_nonzero(c, d, n, p):            # nondegenerate on the p-socle of Q_a
    I = [i for i in range(len(d)) if d[i] % p == 0]
    def vp(x):
        e = 0
        while x % p == 0: x //= p; e += 1
        return e
    M = []
    for i in I:
        r = []
        for j in I:
            g = math.gcd(d[i], d[j]); f0 = n // g; hat = {e: v // f0 for e, v in c[i][j].items()}; assert all(v % f0 == 0 for v in c[i][j].values())
            r.append(cl({e: v*(d[i]//g) for e, v in hat.items()}, p))
        M.append(r)
    def det(M):
        if len(M) == 1: return M[0][0]
        s = {}
        for j in range(len(M)): s = add(s, mul(M[0][j], det([[x for q, x in enumerate(r) if q != j] for r in M[1:]]), p), p, (-1)**j)
        return s
    return bool(det(M))

# ---------- elements of Q: x[a][i] = Laurent polynomial mod d_{a,i}
def H(T, a, q, q1):                     # numerator of H_a(q,q') over (t^M-1): sum q_i c_ij conj(q'_j)
    s = {}
    for i in range(len(q)):
        for j in range(len(q1)):
            if q[i] and q1[j]: s = add(s, mul(mul(q[i], T.c[a][i][j], T.n), bar(q1[j]), T.n), T.n)
    return s
def pair(T, a, p, xa):                  # <p,x>_a, p in S_a
    return divtm(H(T, a, p, xa), T.M, T.n).get(0, 0)
def red(q, d): return [cl(f, di) for f, di in zip(q, d)]
def shift(q, i): return [sh(f, i) for f in q]
def sub(q, q1, d): return [add(f, g, di, -1) for f, g, di in zip(q, q1, d)]
def randQ(T, a, s=3): return red([{rnd.randint(-s, s): rnd.randrange(T.n) for _ in range(rnd.randint(0, 4))} for _ in T.ds[a]], T.ds[a])
def cls(T, a, q):                       # class in G_a = Q_a/(t^M-1)
    v = [0]*(len(T.ds[a])*T.M)
    for i, f in enumerate(q):
        for e, c in f.items(): v[i*T.M + e % T.M] += c
    return v
def inlat(L, v):                        # v in lattice L (hnf rows, full rank)
    v = list(v)
    for i, r in enumerate(L):
        q, rr = divmod(v[i], r[i])
        if rr: return False
        v = [x - q*y for x, y in zip(v, r)]
    return not any(v)
def inSa(T, a, q): return inlat(hnf(T.Va[a], len(T.ds[a])*T.M), cls(T, a, q))
def randSa(T, a):                       # random element of S_a : lift of an element of V_a plus (t^M-1)*random
    m = len(T.ds[a]); v = [0]*(m*T.M)
    for r in T.Va[a]:
        c = rnd.randrange(T.n); v = [x + c*y for x, y in zip(v, r)]
    q = [{l + T.M*rnd.randint(-2, 2): v[i*T.M+l] for l in range(T.M)} for i in range(m)]; h = randQ(T, a)
    return red([add(add(f, sh(g, T.M), T.n), g, T.n, -1) for f, g in zip(q, h)], T.ds[a])
def randS(T):                           # random element of S
    v = [0]*T.dim
    for r in T.V:
        c = rnd.randrange(T.n); v = [x + c*y for x, y in zip(v, r)]
    x = []
    for a in range(T.k):
        h = randQ(T, a); q = [{l: v[T.ix[(a, i, l)]] for l in range(T.M)} for i in range(len(T.ds[a]))]
        x.append(red([add(add(f, sh(g, T.M), T.n), g, T.n, -1) for f, g in zip(q, h)], T.ds[a]))
    return x
def dela(T, a, q, q1, g):               # formula (8.2) with g in Z^3
    mu = sum(x*y for x, y in zip(T.nus[a], g)); p = red(sub(shift(q, mu), q, T.ds[a]), T.ds[a]); assert inSa(T, a, p)
    h = divtm(H(T, a, p, q1), T.M, T.n)       # sum over k of the constant term of t^(k mu) h ; the terms with <g^k p, x'> != 0 are finitely many
    lim = max([abs(e) for e in h] + [0]) // abs(mu) + 2
    return sum(sh(h, k*mu).get(0, 0) for k in range(-lim, lim+1)) % T.n
def order_on_Da(T, a):
    L = hnf(T.Va[a], len(T.ds[a])*T.M)
    for o in range(1, T.M+1):
        if all(inlat(L, cls(T, a, [add(sh({0: 1}, o), {0: 1}, T.n, -1) if j == i else {} for j in range(len(T.ds[a]))])) for i in range(len(T.ds[a]))): return o

def deltaD(T, v, w):                    # prescribed form on G
    s = 0
    for (a, i, j, l), y in T.y.items():
        if y:
            for l0 in range(T.M): s += y * v[T.ix[(a, i, l0)]] * w[T.ix[(a, j, (l0+l) % T.M)]]
    return s % T.n

def test(T, stats, trials=12):
    n, k = T.n, T.k
    for a in range(k):
        o = order_on_Da(T, a)
        for _ in range(trials):
            p, p1, x, x1 = randSa(T, a), randSa(T, a), randQ(T, a), randQ(T, a); d = T.ds[a]
            assert inSa(T, a, p)
            e = rnd.randint(-3, 3); assert pair(T, a, shift(p, e), shift(x, e)) == pair(T, a, p, x)                         # P1
            assert pair(T, a, p, p1) == pair(T, a, p1, p)                                                                    # P3
            assert (pair(T, a, p, red([add(f, g, n) for f, g in zip(x, x1)], d)) - pair(T, a, p, x) - pair(T, a, p, x1)) % n == 0   # P2
            assert all(pair(T, a, shift(p, i), x) == 0 for i in list(range(60, 70)) + list(range(-70, -60)))                 # P4
            # Lemma 11: several admissible g, none of them assumed to be a power of another
            vals = set()
            for _ in range(3):
                while True:
                    g = [rnd.randint(-3, 3) for _ in range(3)]; mu = sum(u*v for u, v in zip(T.nus[a], g))
                    if mu > 0 and mu % o == 0: break
                vals.add(dela(T, a, x, x1, g)); assert dela(T, a, x, x1, [-u for u in g]) == (-dela(T, a, x, x1, g)) % n
            assert len(vals) == 1, "depends on g"
            A = [0]*T.dim; B = [0]*T.dim; off = T.ix[(a, 0, 0)]
            for j, c in enumerate(cls(T, a, x)): A[off+j] = c
            for j, c in enumerate(cls(T, a, x1)): B[off+j] = c
            assert vals == {deltaD(T, A, B)}, "differs from the prescribed form"
            assert dela(T, a, p, x, g) == 0 and dela(T, a, x, p, g) == 0, "not defined on D_a"
            assert dela(T, a, x, x, g) == 0, "not alternating"
    # finite groups
    dim = T.dim; I = [[1 if i == j else 0 for j in range(dim)] for i in range(dim)]
    SA = []
    for a in range(k):
        off = T.ix[(a, 0, 0)]
        for r in T.Va[a]: SA.append([0]*off + list(r) + [0]*(dim - off - len(r)))
    # W_1 = V/SA, D = Z^dim/SA, C = Z^dim/V
    W, C, D = quotient_invariants(T.V, SA, dim), invariants(T.V, dim), invariants(SA, dim)
    form = [[deltaD(T, u, v) for v in I] for u in I]          # delta(e_u, e_v)
    def ddot(u, v): return sum(u[i]*form[i][j]*v[j] for i in range(dim) if u[i] for j in range(dim) if form[i][j] and v[j]) % n
    perpW = kernel_mod([[sum(form[i][j]*v[j] for j in range(dim)) % n for i in range(dim)] for v in T.V], n, dim)
    rad = kernel_mod([[form[i][j] % n for i in range(dim)] for j in range(dim)], n, dim)
    lat = lambda L: hnf(L, dim)
    iso = all(ddot(u, v) == 0 for u in T.V for v in T.V); nondeg = lat(rad) == lat(SA); eq = lat(perpW) == lat(T.V); contained = lat(perpW + T.V) == lat(T.V)
    size = lambda c: math.prod(e**m for e, m in c.items())
    assert size(D) == size(W)*size(C)
    if eq: assert C == W and nondeg, "Theorem B(1) FAILS"
    if iso and nondeg:
        h = quotient_invariants(perpW, T.V, dim); s = size(h); assert size(C) == s*size(W), "B(2) order"; assert math.isqrt(s)**2 == s, "B(2) square"; assert (C == W) == eq == (s == 1), "B(2) iff"
        # exact sequence 0 -> H -> C -> Hom(W_1) -> 0 : check that C/H is isomorphic to W_1
        assert invariants(perpW, dim) == W, "B(2) quotient"
    stats[(f'iso={iso}', f'nondeg={nondeg}', f'W1perp in W1={contained}', f'C=W1:{C == W}')] += 1
    T.info = dict(W=W, C=C, D=D, iso=iso, nondeg=nondeg, eq=eq, contained=contained)
    return T.info
