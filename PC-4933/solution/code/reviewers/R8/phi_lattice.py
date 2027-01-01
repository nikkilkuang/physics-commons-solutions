"""R8: step-by-step numerical test of the proposed proof that Phi is bijective for Pauli codes (appendix of the report), and of the short proof of (P3).
Codes: L = R (A,B)^T as in onegen_family.py.  Everything is computed by exact polynomial arithmetic over Z_n from the stabilizer.
 theta_i = prod_a (1-h_{a,i}),  h_{a,i} = e_i w^{m_{a,i}} a basis of T_a cap T',  T' = cap_a T_a<w> = <e_1,e_2,w>,  w = t^N
 v_i in P with Omega(.,v_i)|_L = theta_i;   l_1 = theta_2 v_1 - theta_1 v_2 = lambda sigma in L;   B(x,y) = x~(l_y) in Z_n[T'];
 Psi(x)(y) = CT_w rho(B(x,y)),  rho = (CT^oo - CT^0)_{e_1} (CT^oo - CT^0)_{e_2} of f/(theta_1^- theta_2^-);   Psi(x^a)(x^b) = F(a-b).
Tests: (T2) F vanishes on the relations of S;  (T3) Psi(x)(p) = measured braiding (6.1) for all planons p;  (T5) F does not depend on N;
(T4) sum_k Psi(x)(w^k y) is nondegenerate on S/(w-1)S (order of the image = n^{sum_a |det(g,h,w)|});  (T6) the two formulas for <p,p'>_a in the proof of (P3)."""
import sys, random, itertools, math
from collections import defaultdict
ARGS = sys.argv[1:]; sys.argv = sys.argv[:1]
from onegen_family import *
def neg(v): return tuple(-x for x in v)
def add(a, b, s=1): return tuple(x+s*y for x, y in zip(a, b))
def scal(k, v): return tuple(k*x for x in v)
def geo(k, g):                                    # (1-x^{kg})/(1-x^g)
    return {scal(i, g): 1 for i in range(k)} if k >= 0 else {scal(i, g): -1 for i in range(k, 0)}
def divbin(f, g, n):                              # f/(1-x^g), exact
    f = dict(f); q = {}; lines = defaultdict(dict); j = next(i for i in range(3) if g[i])
    for e, c in f.items(): k = e[j] // g[j]; lines[add(e, scal(k, g), -1)][k] = c
    for b, l in lines.items():
        s = 0
        for k in range(min(l), max(l)+1):
            s = (s + l.get(k, 0)) % n
            if s: q[add(b, scal(k, g))] = s
        assert s == 0, "not divisible"
    return q
def lattice(P, w):                                # basis e1,e2 with T' = cap_a <g,h,w> = <e1,e2,w>
    D = math.lcm(*[abs(det3(g, h, w)) for g, h in P]); rows = []
    for g, h in P:
        d = det3(g, h, w); f = D // abs(d)
        U = ((1, 0, 0), (0, 1, 0), (0, 0, 1)); rows += [[f*det3(e, h, w) for e in U], [f*det3(g, e, w) for e in U], [f*det3(g, h, e) for e in U]]
    K = hnf(kernel_mod(rows, D, 3), 3) if D > 1 else [[1, 0, 0], [0, 1, 0], [0, 0, 1]]; dt = abs(det3(*K)); best = None
    vec = sorted((v for v in (tuple(sum(c*k[i] for c, k in zip(cs, K)) for i in range(3)) for cs in itertools.product(range(-3, 4), repeat=3)) if any(v)), key=lambda v: sum(x*x for x in v))
    for a, b in ((a, b) for m in range(2, len(vec)) for b in (vec[m-1],) for a in vec[:m-1]):
        if abs(det3(a, b, w)) == dt: return a, b, dt
    raise ValueError('no basis found')
def solve_theta(n, gs, hs, coef):                 # theta = prod_{ij} (c_ij G_i + d_ij H_j) = gamma A + delta B
    k, l = len(gs), len(hs); one_ = {(0, 0, 0): 1}; H = [one(h) for h in hs]; G = [one(g) for g in gs]; BB = prod(H, n); gam, dele, PG = one_, {}, one_
    for i in range(k):
        al, be, PH = {}, one_, one_
        for j in range(l):
            c, d = coef[i, j]
            al = addR(addR(mulR(mulR(al, c, n), G[i], n), mulR(mulR(al, d, n), H[j], n), n), mulR(mulR(be, c, n), PH, n), n); be = mulR(be, d, n); PH = mulR(PH, H[j], n)
        row = addR(mulR(G[i], al, n), mulR(be, BB, n), n)
        dele = addR(mulR(mulR(gam, be, n), PG, n), mulR(dele, row, n), n); gam = mulR(gam, al, n); PG = mulR(PG, G[i], n)
    return gam, dele
def addD(f, g, n):
    h = dict(f)
    for k, v in g.items(): h[k] = h.get(k, 0) + v
    return {k: v % n for k, v in h.items() if v % n}
class Phi:
    def __init__(s, n, gs, hs, t, N):
        s.n = n; k, l = len(gs), len(hs); s.A, s.B = prod([one(g) for g in gs], n), prod([one(h) for h in hs], n); w = scal(N, t); s.w = w
        IJ = list(itertools.product(range(k), range(l))); pl = [(gs[i], hs[j]) for i, j in IJ]; e = lattice(pl, w); s.e = e[:2]; s.index = e[2]; s.m = []; th, v = [], []
        tot = neg(tuple(map(sum, zip(*gs)))); uA, uB = {neg(tot): (-1)**k}, {neg(tot): (-1)**l}                                       # A^- = uA^-1 A etc.
        eps = lambda pX, pZ: addR(mulR(barR(s.A), pZ, n), mulR(barR(s.B), pX, n), n, -1)                                               # Omega(sigma, p)
        for r in range(2):
            coef = {}; hb = []; ms = []
            for (i, j), (g, h) in zip(IJ, pl):
                d = det3(g, h, w); q, rem = divmod(-det3(g, h, e[r]), d); assert rem == 0; hh = add(e[r], scal(q, w)); ms.append(q); c = cross(g, h); nn = sum(x*x for x in c)
                a_, ra = divmod(sum(x*y for x, y in zip(cross(hh, h), c)), nn); b_, rb = divmod(sum(x*y for x, y in zip(cross(g, hh), c)), nn); assert ra == rb == 0 and add(scal(a_, g), scal(b_, h)) == hh
                coef[i, j] = (cl(geo(a_, g), n), cl({add(scal(a_, g), x): y for x, y in geo(b_, h).items()}, n)); hb.append(hh)
                assert addR(mulR(coef[i, j][0], one(g), n), mulR(coef[i, j][1], one(h), n), n) == cl(one(hh), n)
            theta = prod([one(hh) for hh in hb], n); gam, dele = solve_theta(n, gs, hs, coef); assert addR(mulR(gam, s.A, n), mulR(dele, s.B, n), n) == theta
            vv = ({x: -y % n for x, y in mulR(dele, uB, n).items()}, mulR(gam, uA, n)); assert eps(*vv) == theta                        # string operators: Omega(sigma,v) = theta
            th.append(theta); v.append(vv); s.m.append(ms)
        l1 = tuple(addR(mulR(th[1], a, n), mulR(th[0], b, n), n, -1) for a, b in zip(v[0], v[1])); lam = l1[0]
        for g in gs: lam = divbin(lam, g, n)
        assert mulR(lam, s.A, n) == l1[0] and mulR(lam, s.B, n) == l1[1]                                                                # l_1 = lambda sigma lies in L
        s.lb = barR(lam); s.dt = det3(e[0], e[1], w); s.c = [{}, {}]; s.memo = {}; s.hom = {}; s.el = {}
    def coeff(s, r, k):                           # (CT^oo - CT^0)_{e_r} of e_r^k / theta_r^-  as Laurent polynomial in w (dict exponent -> value)
        if k in s.c[r]: return s.c[r][k]
        ms = s.m[r]; d = len(ms); n = s.n
        if -d < k < 0: out = {}
        else:
            deg, sg, sh, val = (k, -1, 0, 1) if k >= 0 else (-k-d, 1, sum(ms), -(-1)**d); H = s.hom.setdefault((r, sg), [{0: 1}])          # complete homogeneous polynomials in w^{sg m}
            if (r, sg) not in s.el:                                                                                                    # prod_m (1 - w^{sg m} z) = sum_j el_j z^j
                E = [{0: 1}]
                for m in ms: E = [addD(E[q] if q < len(E) else {}, {x+sg*m: -y for x, y in (E[q-1] if q else {}).items()}, n) for q in range(len(E)+1)]
                s.el[r, sg] = E
            E = s.el[r, sg]
            while len(H) <= deg:                                                                                                       # recurrence H_q = - sum_{j>=1} el_j H_{q-j}
                q = len(H); h = {}
                for j in range(1, min(d, q)+1):
                    for x, y in E[j].items():
                        for x2, y2 in H[q-j].items(): h[x+x2] = h.get(x+x2, 0) - y*y2
                H.append({x: y % n for x, y in h.items() if y % n})
            out = {x+sh: val*y % n for x, y in H[deg].items() if y % n}
        s.c[r][k] = out; return out
    def F(s, g):
        if g in s.memo: return s.memo[g]
        r = 0; e1, e2, w = s.e[0], s.e[1], s.w
        for x, c in s.lb.items():
            y = add(x, g); a, ra = divmod(det3(y, e2, w), s.dt); b, rb = divmod(det3(e1, y, w), s.dt); z, rz = divmod(det3(e1, e2, y), s.dt)
            if ra or rb or rz: continue           # part of B supported on T'
            C1 = s.coeff(0, a)
            if not C1: continue
            C2 = s.coeff(1, b)
            for u, val in C1.items(): r += c*val*C2.get(-z-u, 0)
        s.memo[g] = r % s.n; return s.memo[g]
def imorder(M, n):
    d = fmpz_mat(M).snf(); return math.prod(n // math.gcd(n, abs(int(d[i, i]))) for i in range(min(len(M), len(M[0]))))
import numpy as np
def imorder_np(M, n):
    out = 1; m = n; p = 2
    while m > 1:
        k = 0
        while m % p == 0: m //= p; k += 1
        if k:
            q = p**k; X = np.array(M, dtype=np.int64) % q
            for v in range(k):                    # pivots of valuation v; afterwards every entry is divisible by p^(v+1)
                pv = p**v
                while True:
                    ix = np.argwhere(X % (pv*p))
                    if len(ix) == 0: break
                    i, j = ix[0]; u = int(X[i, j]) // pv; row = X[i]*pow(u, -1, q) % q; col = (X[:, j] // pv); X = (X - np.outer(col, row)) % q; X = np.delete(np.delete(X, i, 0), j, 1); out *= p**(k-v)
        p += 1
    return out
def test(n, gs, hs, rng, Ns=(1, 2), perfect=True, verbose=True, cap=700):
    k, l = len(gs), len(hs); IJ = list(itertools.product(range(k), range(l)))
    t = min((v for v in itertools.product(range(-3, 4), repeat=3) if math.gcd(*v) == 1 and all(det3(gs[i], hs[j], v) for i, j in IJ)), key=lambda v: (sum(abs(det3(gs[i], hs[j], v)) for i, j in IJ), v))
    Ph = [Phi(n, gs, hs, t, N) for N in Ns]; f = Ph[0]; R3 = lambda b=6: tuple(rng.randint(-b, b) for _ in range(3)); cnt = nz = 0
    osg = [1 if q.dt > 0 else -1 for q in Ph]
    for _ in range(60):                           # (T2), (T5)
        g = R3(); assert sum(c*f.F(add(g, x)) for x, c in barR(f.A).items()) % n == 0 and sum(c*f.F(add(g, x)) for x, c in barR(f.B).items()) % n == 0, 'relations'
        for q, o in zip(Ph[1:], osg[1:]): assert (o*q.F(g) - osg[0]*f.F(g)) % n == 0, 'depends on N'
    tot = tuple(map(sum, zip(*gs))); ubar = {tot: (-1)**k % n}
    for i, j in IJ:                               # (T3), (T6)
        g, h = gs[i], hs[j]; Gp, Hp = prod([one(x) for a, x in enumerate(gs) if a != i], n), prod([one(x) for b, x in enumerate(hs) if b != j], n); p = mulR(Gp, Hp, n)
        d = det3(g, h, t); c = cross(g, h); inTa = lambda v, g=g, h=h, c=c: sum(x*y for x, y in zip(v, c)) == 0 and all(sum(x*y for x, y in zip(z, c)) % sum(x*x for x in c) == 0 for z in (cross(v, h), cross(g, v)))
        sg = (1 if d > 0 else -1)*osg[0]          # orientation of (g,h) relative to (h_{a,1},h_{a,2})
        meas = lambda v: sg*sum(y for x, y in ubar.items() if inTa(add(v, x, -1))) % n                                                  # <x^b p, x^a>_a, v = a-b, loop = ubar sigma
        pts = [R3(8) for _ in range(60)] + [add(add(add(tot, scal(rng.randint(-3, 3), g)), scal(rng.randint(-3, 3), h)), R3(1)) for _ in range(40)]
        for v in pts:
            a = sum(y*f.F(add(v, x, -1)) for x, y in p.items()) % n; b = meas(v); assert a == b, ('braiding', a, b); cnt += 1; nz += b != 0
        U1, U2 = ({}, mulR(ubar, Hp, n)), ({x: -y % n for x, y in mulR(ubar, Gp, n).items()}, {})
        Om = lambda a, b: addR(mulR(barR(a[0]), b[1], n), mulR(barR(a[1]), b[0], n), n, -1); ea = lambda q: sum(y for x, y in q.items() if inTa(x)) % n
        for _ in range(12):                       # <p, z p>_a = eps_a(Omega(u_2, z u_1)) = - eps_a(Omega(u_1, z u_2)) = <z p, p>_a
            z = add(add(scal(rng.randint(-2, 2), g), scal(rng.randint(-2, 2), h)), R3(2)); zU = lambda U: tuple({add(x, z): y for x, y in q.items()} for q in U)
            br = sum(c_*meas(add(z, x))*sg for x, c_ in p.items()) % n; br2 = sum(c_*meas(add(x, z, -1))*sg for x, c_ in p.items()) % n
            assert br == ea(Om(U2, zU(U1))) == -ea(Om(U1, zU(U2))) % n == br2, 'P3'
    res = f'n={n} g={gs} h={hs} t={t}: index of T\' {[q.index for q in Ph]}, braiding values compared {cnt} ({nz} nonzero)'
    if perfect:                                   # (T4), decided exactly: the monomials r e1^a e2^b, r in T/T', 0 <= a,b < number of planes, span S/(w-1)S
        for P_ in Ph:
            w, (e1, e2) = P_.w, P_.e; d_ = len(IJ)
            if P_.index*d_**2 > cap: res += f', N={w}: skipped (too large)'; continue
            at1 = lambda k: 0 if -d_ < k < 0 else (math.comb(k+d_-1, d_-1) if k >= 0 else -(-1)**d_*math.comb(-k-1, d_-1))
            def fc(v):                            # sum_k F(v + k w) = rho(B)(w = 1), exact
                r = 0
                for x, c in P_.lb.items():
                    y = add(x, v); a, ra = divmod(det3(y, e2, w), P_.dt); b, rb = divmod(det3(e1, y, w), P_.dt); z, rz = divmod(det3(e1, e2, y), P_.dt)
                    if not (ra or rb or rz): r += c*at1(a)*at1(b)
                return r % n
            co = lambda v: (det3(v, e2, w) % P_.dt, det3(e1, v, w) % P_.dt, det3(e1, e2, v) % P_.dt); reps = {co((0, 0, 0)): (0, 0, 0)}; fr = [(0, 0, 0)]
            while fr:
                nf = []
                for v in fr:
                    for u in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                        x = add(v, u)
                        if co(x) not in reps: reps[co(x)] = x; nf.append(x)
                fr = nf
            assert len(reps) == P_.index; pts = [add(add(r_, scal(a, e1)), scal(b, e2)) for r_ in reps.values() for a in range(d_) for b in range(d_)]; memo = {}
            def fm(v):
                if v not in memo: memo[v] = fc(v)
                return memo[v]
            expo = sum(abs(det3(gs[i], hs[j], w)) for i, j in IJ); got = imorder_np([[fm(add(a, b, -1)) for b in pts] for a in pts], n); assert got <= n**expo, 'image too large'
            res += f', w={w}: |S/(w-1)S| = {n}^{expo}, spanning set {len(pts)}, form nondegenerate: {got == n**expo}'; assert got == n**expo, res
    if verbose: print(res, flush=True)
    return res
if __name__ == '__main__':
    rng = random.Random(5)
    test(3, [(1, 0, 0), (0, 1, 0)], [(0, 0, 1), (1, 1, -1)], rng)
    test(4, [(1, 0, 0), (0, 1, 0)], [(0, 0, 1), (1, 1, -1)], rng)
    test(4, [(1, 0, 0), (0, 1, 1)], [(2, 0, 1), (-1, 1, 0)], rng)
    test(9, [(1, 0, 0), (0, 1, 1)], [(2, 0, 1), (-1, 1, 0)], rng, Ns=(1,))
