"""R9: the test of phi_test.py for codes with relations among the stabilizers (L not free, S not free over Z_n).  Input: FILE.exp written by export/my_analyze.m2
(sigma, generators G of L^*, relations N of S, generators P_a of S_a).  All string operators, loops, Phi and orders are computed here."""
import sys, time, itertools, random, math
import numpy as np
import phi_test as T
def rd(f): return eval(open(f).read().strip().replace('{', '[').replace('}', ']'), {'__builtins__': {}})
def cols(M, rows, nc, n):
    out = [[{} for _ in range(rows)] for _ in range(nc)]
    for i, j, a, b, c, u in M: out[j][i][(a, b, c)] = (out[j][i].get((a, b, c), 0) + u) % n
    return [[T.pc(f, n) for f in v] for v in out]
def main(fn, seed, Ns, R=3):
    n, q, r, s, nN, planes, sig, G, N, Ps = rd(fn); p = min(d for d in range(2, n+1) if n % d == 0); k = round(math.log(n, p)); assert p**k == n
    gens = cols(sig, 2*q, r, n); E = cols(G, r, s, n); rel = cols(N, s, nN, n); planes = [tuple(map(tuple, pl)) for pl in planes]; t0 = time.time()
    rnd = random.Random(seed) if seed else None; t, e1, e2 = T.basis_for(planes, rnd, 2 if rnd else 3); c = T.Code(p, k, gens, planes, t, e1, e2, fn.split('/')[-1])
    comb = lambda v: [T.pc(f, n) for f in [__import__('functools').reduce(lambda h, j: T.padd(h, T.pmul(v[j], E[j][i], n), n), range(s), {}) for i in range(r)]]
    pl = [(a, v) for a, (m, P) in enumerate(Ps) for v in cols(P, s, m, n)]; ps = [comb(v) for _, v in pl]
    F = T.Phi(c, E, E + ps); H = F.H
    print(f"{c.name}: n={n}, {r} stabilizers on {q} qudits, S has {s} generators; t={t} e1={e1} e2={e2}; index of <h_a1,h_a2> in T_a: {[T.det(h[0][2], h[1][2], t)//T.det(a, b, t) for h, (a, b) in zip(H, c.planes)]}; dims {F.d1},{F.d2}; planon generators {[m for m, _ in Ps]}", flush=True)
    cube = list(itertools.product(range(-R, R+1), repeat=3)); rr = random.Random(5); ok1 = ok2 = ok3 = ok4 = ok5 = ok6 = True; nz = 0
    for v in rel:
        for a in range(s):
            for g in rr.sample(cube, 40):
                ok1 &= sum(u*F.at(a, j, tuple(g[i]+m[i] for i in range(3))) for j in range(s) for m, u in v[j].items()) % n == 0
                ok2 &= sum(u*F.at(j, a, tuple(g[i]-m[i] for i in range(3))) for j in range(s) for m, u in v[j].items()) % n == 0
    for a in range(len(planes)):
        h1, h2 = c.planes[a]; idx = [i for i, (b, _) in enumerate(pl) if b == a]; P = [ps[i] for i in idx]
        if not P: continue
        u1, u2, l = T.loops(c, P, h1, h2)
        for w, i in enumerate(idx):
            for x in range(s):
                f = c.ev(E[x], l[w])
                for g in cube:
                    want = T.eps(f, h1, h2, t, n, g); nz += want != 0; ok3 &= F.at(x, s+i, g) == want
                    if rr.random() < .05: ok4 &= want == sum(u*F.at(x, j, tuple(g[d]+m[d] for d in range(3))) for j in range(s) for m, u in pl[i][1][j].items()) % n
            for w2 in range(len(idx)):
                f = c.ev(P[w2], l[w]); f2 = c.ev(P[w], l[w2]); o1 = T.omega(u2[w], u1[w2], n); o2 = T.omega(u1[w], u2[w2], n)
                for g in cube:
                    v = T.eps(f, h1, h2, t, n, g); ok5 &= v == T.eps(o1, h1, h2, t, n, g) and v == -T.eps(o2, h1, h2, t, n, g) % n; ok6 &= v == T.eps(f2, h1, h2, t, n, tuple(-z for z in g))
    print(f"   Phi(x) = 0 on relations {ok1}, Phi(relation) = 0 {ok2}; planons: Phi(x)(gp) = (6.1) {ok3} ({nz} nonzero values), linear in y {ok4}; (6.2) {ok5}, (P3) {ok6}   [{time.time()-t0:.1f} s]", flush=True)
    f1 = T.prod([T.one_minus(h[0][2], n) for h in H], n); f2 = T.prod([T.one_minus(h[1][2], n) for h in H], n); res = []
    for M in Ns:
        B = [(j, a, b, z) for j in range(s) for a in range(F.d1) for b in range(F.d2) for z in range(M)]; pos = {b: i for i, b in enumerate(B)}
        if len(B) > 1600: break
        memo = {}; Gm = np.zeros((len(B), len(B)), dtype=np.int64)
        for (j, i1, i2, z), row in pos.items():
            for (j2, l1, l2, z2), col in pos.items():
                key = (j, j2, l1-i1, l2-i2)
                if key not in memo:
                    y = [0]*M
                    for kk, u in F.line(*key).items(): y[kk % M] = (y[kk % M] + u) % n
                    memo[key] = y
                Gm[row, col] = memo[key][(z2-z) % M]
        im = T.order_rows(Gm, p, k); red = T.Reducer(F, f1, f2, M); rows = []
        for v in rel:
            for a in range(F.d1):
                for b in range(F.d2):
                    for z in range(M):
                        x = np.zeros(len(B), dtype=np.int64)
                        for j in range(s):
                            for m, u in v[j].items():
                                g = F.co(m)
                                for (x1, x2, x3), w in red(g[0]+a, g[1]+b, g[2]+z).items(): x[pos[(j, x1, x2, x3)]] += u*w
                        rows.append(x % n)
        size = n**len(B)//T.order_rows(np.array(rows), p, k); res.append((M, im == size, f'{p}^{round(math.log(size, p))}'))
    print(f"   pairing on S/(t^N-1)S perfect: {res}   [{time.time()-t0:.1f} s]"); print(all([ok1, ok2, ok3, ok4, ok5, ok6]) and all(r[1] for r in res))
main(sys.argv[1], int(sys.argv[2]), [int(z) for z in sys.argv[3].split(',')])
