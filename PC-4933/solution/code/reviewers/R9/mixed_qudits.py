"""R9: Proposition 12 for qudits of different dimensions (P not free over R_4): one Z_4 qudit and one Z_2 qudit per cell, P_0 = Z_4^2 + Z_2^2, Omega = conj(a)b'-conj(b)a' + 2(conj(c)d'-conj(d)c').
Code: stack of two one-generator codes with different planes, mixed by the symplectic map (a,b;c,d) -> (a, b+2 conj(f) d; c+f a, d), f = 1+x+yz.  L = <l_1,l_2>, 2 l_2 = 0, so y(l_2) in 2R for y in L^*."""
import sys, itertools, random, time, math, functools
import numpy as np
import phi_test as T
n, p, k = 4, 2, 2; X, Y, Z = (1,0,0), (0,1,0), (0,0,1); m = lambda g: T.one_minus(g, n); pm = lambda f, g: T.pmul(f, g, n); pa = lambda f, g, s=1: T.padd(f, g, n, s); two = {(0,0,0): 2}
def omega(u, v, n_=4): return pa(pa(pm(T.bar(u[0]), v[1]), pm(T.bar(u[1]), v[0]), -1), pm(two, pa(pm(T.bar(u[2]), v[3]), pm(T.bar(u[3]), v[2]), -1)))
T.omega = lambda u, v, n_: omega(u, v)
W = (1,1,-1); A, B = pm(m(X), m(Y)), pm(m(Z), m(W)); a2 = [(1,0,1), (0,1,0)]; b2 = [(1,0,0), (0,1,1)]                       # second code: (1-xz)(1-y), (1-x)(1-yz);  xz*y = x*yz
A2, B2 = pm(m(a2[0]), m(a2[1])), pm(m(b2[0]), m(b2[1])); f = {(0,0,0): 1, (1,0,0): 1, (0,1,1): 1}
l1 = [A, B, pm(f, A), {}]; l2 = [{}, pm(two, pm(T.bar(f), B2)), A2, B2]
planes = [(a, b) for a in (X, Y) for b in (Z, W)] + [(a, b) for a in a2 for b in b2]
def norm(a, b):                                                                                                        # key of the plane <a,b> (all are primitive)
    v = [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]]; g = math.gcd(*v); v = [c//g for c in v]; s = next(c for c in v if c); assert g == 1; return tuple(c*(1 if s > 0 else -1) for c in v)
keys = {}
for a, b in planes: keys.setdefault(norm(a, b), (a, b))
PL = list(keys.values()); print("different planes:", len(PL), list(keys))
class C2(T.Code):
    def __init__(s, t, e1, e2):
        s.p, s.k, s.n, s.gens, s.t, s.e1, s.e2 = p, k, n, [l1, l2], t, e1, e2; s.r = 2; s.q = 2; s.name = 'Z4 + Z2'
        for u in s.gens:
            for v in s.gens: assert omega(u, v) == {}
        s.planes = [(a, b) if T.det(a, b, t) > 0 else (b, a) for a, b in PL]; unit = [[T.ONE if i == j else {} for i in range(4)] for j in range(4)]; s.syn = [[omega(l, v) for l in s.gens] for v in unit]
    def stab(s, vs):                                                                                                   # equations in the Z_2 components hold modulo 2: multiply them by 2
        sc = lambda v: [v[0], v[1], pm(two, v[2]), pm(two, v[3])]; return T.solve_poly([sc(l) for l in s.gens], [sc(v) for v in vs], p, k)
seed = int(sys.argv[1]); rnd = random.Random(seed); t, e1, e2 = T.basis_for(PL, rnd if seed else None, 2 if seed else 3); c = C2(t, e1, e2); t0 = time.time()
E = [[T.ONE, {}], [{}, two]]                                                                                            # generators of L^*: y(l_1) = 1;  y(l_2) = 2
rel = [[A_, B_] for A_, B_ in []]
# planons: products of the other factors of the relations conj(A), conj(B) resp. conj(A2), conj(B2); S = R_4/(conj A, conj B) + 2R_4/(...)
al = {}
def planon(As, Bs, i, j): return T.bar(pm(T.prod([m(c_) for q, c_ in enumerate(As) if q != i], n), T.prod([m(c_) for q, c_ in enumerate(Bs) if q != j], n)))
pl = []
for As, Bs, comp in (([X, Y], [Z, W], 0), (a2, b2, 1)):
    for i in range(2):
        for j in range(2):
            v = [{}, {}]; v[comp] = pm(planon(As, Bs, i, j), T.ONE if comp == 0 else two); a = next(q for q, z in enumerate(PL) if norm(*z) == norm(As[i], Bs[j])); pl.append((a, v))
ps = [v for _, v in pl]; F = T.Phi(c, E, E + ps); H = F.H; cube = list(itertools.product(range(-3, 4), repeat=3)); ok1 = ok2 = ok3 = ok6 = ok5 = True; nz = 0; cross = 0
# syndromes of unit vectors of P in terms of the generators E of S:  y = y_1 E_1 + (y_2/2) E_2
rel = [[s_[0], {g: u//2 for g, u in s_[1].items()}] for s_ in c.syn]; rel += [[{}, two]]
for v in rel:
    for a in range(2):
        for g in cube:
            ok1 &= sum(u*F.at(a, j, tuple(g[i]+q[i] for i in range(3))) for j in range(2) for q, u in v[j].items()) % n == 0
            ok2 &= sum(u*F.at(j, a, tuple(g[i]-q[i] for i in range(3))) for j in range(2) for q, u in v[j].items()) % n == 0
for i, (a, v) in enumerate(pl):
    h1, h2 = c.planes[a]; u1, u2, l = T.loops(c, [v], h1, h2)
    for x in range(2):
        fx = c.ev(E[x], l[0])
        for g in cube:
            want = T.eps(fx, h1, h2, t, n, g); nz += want != 0; cross += want != 0 and x != (0 if i < 4 else 1); ok3 &= want == F.at(x, 2+i, g)
    for i2, (a_, v2) in enumerate(pl):
        if a_ != a: continue
        w1, w2, l2_ = T.loops(c, [v2], h1, h2); q1 = c.ev(v2, l[0]); q2 = c.ev(v, l2_[0]); o1, o2 = omega(u2[0], w1[0]), omega(u1[0], w2[0])
        for g in cube:
            z = T.eps(q1, h1, h2, t, n, g); ok6 &= z == T.eps(q2, h1, h2, t, n, tuple(-y for y in g)); ok5 &= z == T.eps(o1, h1, h2, t, n, g) and z == -T.eps(o2, h1, h2, t, n, g) % n
print(f"t={t} e1={e1} e2={e2}, index {[T.det(h[0][2], h[1][2], t)//T.det(a, b, t) for h, (a, b) in zip(H, c.planes)]}, dims {F.d1},{F.d2}: relations {ok1} {ok2}; Phi(x)(gp) = (6.1) {ok3} ({nz} nonzero, {cross} between the two layers); (6.2) {ok5}, (P3) {ok6} [{time.time()-t0:.1f} s]", flush=True)
f1 = T.prod([T.one_minus(h[0][2], n) for h in H], n); f2 = T.prod([T.one_minus(h[1][2], n) for h in H], n); out = []
for M in (1, 2):
    B_ = [(j, a, b, z) for j in range(2) for a in range(F.d1) for b in range(F.d2) for z in range(M)]; pos = {b: i for i, b in enumerate(B_)}
    if len(B_) > 1500: break
    G = np.zeros((len(B_), len(B_)), dtype=np.int64); memo = {}
    for (j, i1, i2, z), row in pos.items():
        for (j2, q1, q2, z2), col in pos.items():
            key = (j, j2, q1-i1, q2-i2)
            if key not in memo:
                y = [0]*M
                for kk, u in F.line(*key).items(): y[kk % M] = (y[kk % M]+u) % n
                memo[key] = y
            G[row, col] = memo[key][(z2-z) % M]
    red = T.Reducer(F, f1, f2, M); rows = []
    for v in rel:
        for a in range(F.d1):
            for b in range(F.d2):
                for z in range(M):
                    x = np.zeros(len(B_), dtype=np.int64)
                    for j in range(2):
                        for q, u in v[j].items():
                            g = F.co(q)
                            for (x1, x2, x3), w in red(g[0]+a, g[1]+b, g[2]+z).items(): x[pos[(j, x1, x2, x3)]] += u*w
                    rows.append(x % n)
    im = T.order_rows(G, p, k); size = n**len(B_)//T.order_rows(np.array(rows), p, k); out.append((M, im == size, f'2^{round(math.log2(size))}'))
print("pairing on S/(t^N-1)S perfect:", out, f"[{time.time()-t0:.1f} s]", all([ok1, ok2, ok3, ok5, ok6]) and all(o[1] for o in out))
