"""R8: Theorem B(3).  For random theories: the candidate extension Phi (constant terms of expansions at infinity / at 0) is local along t iff W_1 is isotropic;
(8.3) by explicit sums; if the compactified form on S/(w-1)S is nondegenerate (which holds if Phi is bijective) then W_1 = W_1^perp and C = Hom(W_1)."""
import sys, time
from abstract_theories import *
from abstract_theories import rnd, NCASES
PL = [(1,0,0),(0,1,0),(0,0,1),(1,1,1),(1,-1,0),(1,1,0)]
def ct(T, a, q, q1, dirn):
    h = H(T, a, q, q1)
    return (sum(v for e, v in h.items() if e > 0 and e % T.M == 0) if dirn > 0 else -sum(v for e, v in h.items() if e <= 0 and e % T.M == 0)) % T.n
def Phi(T, x, s, eps): return sum(eps[a]*ct(T, a, s[a], x[a], eps[a]) for a in range(T.k)) % T.n
def actQ(T, g, s): return [shift(s[a], sum(u*v for u, v in zip(T.nus[a], g))) for a in range(T.k)]
def liftV(T, r): return [red([{l: r[T.ix[(a, i, l)]] for l in range(T.M)} for i in range(len(T.ds[a]))], T.ds[a]) for a in range(T.k)]
def compact(T, t, N, eps):
    L = [N*abs(sum(u*v for u, v in zip(T.nus[a], t))) for a in range(T.k)]; assert all(l % T.M == 0 for l in L)
    co = [(a, i, e) for a in range(T.k) for i in range(len(T.ds[a])) for e in range(2*L[a])]; ix = {c: j for j, c in enumerate(co)}; dim = len(co)
    def vec(s):
        v = [0]*dim
        for a in range(T.k):
            for i, f in enumerate(s[a]):
                for e, c in f.items():
                    k, r = divmod(e, L[a]); v[ix[(a, i, r)]] += (1-k)*c; v[ix[(a, i, r+L[a])]] += k*c
        return v
    gens = [liftV(T, r) for r in T.V]
    for a in range(T.k):
        for i in range(len(T.ds[a])):
            for e in range(L[a]):
                s = [[{} for _ in T.ds[b]] for b in range(T.k)]; s[a][i] = cl({e+T.M: 1, e: -1}, T.ds[a][i]); gens.append(s)
    gens = [s for s in gens if any(any(f for f in q) for q in s)]
    Lam = [[T.ds[a][i] if (a, i, e) == c else 0 for c in co] for (a, i, e) in co]
    w = tuple(N*x for x in t)
    # all translates of the generators under T (S is a T-module; V is T-invariant and (t^M-1)Q is, so the span below is the image of S)
    A = hnf([vec(s) for s in gens] + [vec([[sh(f, L[a]) for f in q] for a, q in enumerate(s)]) for s in gens] + Lam, dim)
    wm = lambda s: [sub(p, q, T.ds[a]) for a, (p, q) in enumerate(zip(actQ(T, w, s), s))]
    B = hnf([vec(wm(s)) for s in gens] + [vec(wm([[sh(f, L[a]) for f in q] for a, q in enumerate(s)])) for s in gens] + Lam, dim)
    size = index(B, dim)//index(A, dim)
    K = 12
    P = [[sum(Phi(T, x, actQ(T, tuple(k*u for u in w), y), eps) for k in range(-K, K+1)) % T.n for x in gens] for y in gens]
    D = fmpz_mat(P).snf(); im = 1
    for i in range(min(D.nrows(), D.ncols())): im *= T.n // math.gcd(T.n, abs(int(D[i, i])))
    return size, im
stats = Counter(); done = 0; t0 = time.time(); nl = 0
while done < NCASES:
    n = rnd.choice([2,3,4,6,8,9]); k = rnd.choice([2,3,3]); nus = rnd.sample(PL, k); M = rnd.choice([1,1,2])
    divs = [d for d in range(2, n+1) if n % d == 0]
    ds = [[rnd.choice(divs + [n, n]) for _ in range(rnd.choice([1,2,2]))] for _ in range(k)]
    T = make(n, nus, ds, M, rnd.choice([1,2,3]), rnd.random() < .75, spread=rnd.choice([0, 0, 1]), degbias=False, plain=rnd.random() < .8)
    if T is None: continue
    st = Counter(); inf = test(T, st, trials=2)
    ts = [t for t in itertools.product([-1,0,1], repeat=3) if all(sum(u*v for u, v in zip(nu, t)) for nu in nus)]
    if not ts: continue
    t = rnd.choice(ts); eps = [1 if sum(u*v for u, v in zip(nu, t)) > 0 else -1 for nu in nus]; done += 1
    G = [liftV(T, r) for r in T.V]; G = [s for s in G if any(any(f for f in q) for q in s)]
    # (8.3): theta_{psi_x}(s) = sum_k psi_x(w^k (w-1) s) with psi_x from the measured pairing, normals along t ; compared with the prescribed form delta
    N = M
    for _ in range(3):
        s, x = randS(T), randS(T); w = tuple(N*u for u in t); d = [sub(p, q, T.ds[a]) for a, (p, q) in enumerate(zip(actQ(T, w, s), s))]
        assert all(inSa(T, a, d[a]) for a in range(k))
        th = sum(eps[a]*pair(T, a, y[a], x[a]) for kk in range(-40, 41) for y in [actQ(T, tuple(kk*u for u in w), d)] for a in range(k)) % n
        v = sum((cls(T, a, s[a]) for a in range(k)), []); v1 = sum((cls(T, a, x[a]) for a in range(k)), [])
        assert th == deltaD(T, v, v1), "(8.3) FAILS"
    loc = all(Phi(T, x, actQ(T, tuple(kk*u for u in t), s), eps) == 0 for s in G for x in G for kk in (30, 31, 32, 33, -30, -31, -32, -33))
    assert loc == inf['iso'], "B(3): extension local iff W_1 isotropic FAILS"
    key = [f"iso={inf['iso']}", f"nondeg={inf['nondeg']}", f"W1=perp:{inf['eq']}"]
    if inf['iso']:
        size, im = compact(T, t, N, eps); nd = size == im
        assert size % im == 0
        if nd: assert inf['eq'] and inf['C'] == inf['W'], "B(3) last part FAILS"; nl += 1
        key.append(f"compactified form on S/(w-1)S nondegenerate={nd}")
    stats[tuple(key)] += 1
print('cases', done, 'time', round(time.time()-t0, 1))
for s, c in sorted(stats.items()): print(c, s)
