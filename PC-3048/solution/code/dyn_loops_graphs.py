"""One loop of critical ladders without frozen insertion at lambda=1: all graphs with m background legs, m=2..7, and their value for g = v ln t
(coefficients of (2.16) in Sec. 2.5). Independent of dyn_loops.py.

Step 1, exact. On symmetric matrices with zero row sums W = phi x 1 + 1 x phi - 2 Lambda, Lambda psi = Laplacian(phi o psi). Expanding Tr W^m in the
number k of factors Lambda gives, up to (n-1) Tr phi^m and products of two traces,
  R_m = 2^(m-1) Tr phi^m + sum_k (m/k)(-1)^k sum_{r_1+..+r_k=m-k} sum_{a_i,b_i} prod_i phi(a_i b_i) sum_p binom(r_i,p)
        [phi^p(a_i a_i+1)-phi^p(a_i b_i+1)] [phi^(r_i-p)(b_i a_i+1)-phi^(r_i-p)(b_i b_i+1)],
a sum over multigraphs with coefficients that do not depend on n. Graphs with a loop (phi_aa=0) or a vertex of degree one (zero row sums) vanish.
The result is compared with the trace over an explicit basis for random matrices (m<=7).
Step 2. In the dynamics (n->1, sums -> superspace integrals) graphs with a cut vertex vanish. dR_m/dphi_ab for phi = ln t: remove one line,
reduce the rest: parallel lines -> product, two lines in series -> f*h = -d/dt int f h, i.e. t^x * t^y = -K t^(x+y), K=G(1+x)G(1+y)/G(1+x+y);
the core with two internal vertices of degree three (K4) is integrated numerically. Tests: K4 with a constant line; shift ln t -> ln t + c.
python3 dyn_loops_graphs.py        (about 20 s)"""
import itertools, sys
from fractions import Fraction as Fr
from functools import lru_cache
from math import comb
import numpy as np, mpmath as mp
from dyn_loops import pairs_T, Wmat, background
mp.mp.dps = 30


# ------------------------------------------------------------------ step 1
def comps(total, k):
    if k == 1:
        yield (total,); return
    for i in range(total+1):
        for c in comps(total-i, k-1): yield (i,)+c


@lru_cache(maxsize=None)
def canon(edges):
    V = max(max(e) for e in edges)+1; A = [[0]*V for _ in range(V)]
    for i, j in edges: A[i][j] += 1; A[j][i] += 1
    col = [(sum(r), tuple(sorted(r))) for r in A]
    for _ in range(3):
        idx = {c: i for i, c in enumerate(sorted(set(col)))}; c0 = [idx[c] for c in col]
        col = [(c0[i], tuple(sorted((A[i][j], c0[j]) for j in range(V) if A[i][j]))) for i in range(V)]
    idx = {c: i for i, c in enumerate(sorted(set(col)))}; c0 = [idx[c] for c in col]
    classes = [[i for i in range(V) if c0[i] == k] for k in range(len(idx))]; best = None
    for perm in itertools.product(*[itertools.permutations(c) for c in classes]):
        o = [v for p in perm for v in p]; key = tuple(A[o[i]][o[j]] for i in range(V) for j in range(i+1, V))
        if best is None or key > best: best = key
    return V, best


def merge(ed, ident):
    par = {}

    def f(x):
        while par.get(x, x) != x: x = par[x]
        return x
    for x, y in ident:
        x, y = f(x), f(y)
        if x != y: par[x] = y
    lab = {}; out = []; deg = {}
    for x, y in ed:
        x, y = f(x), f(y)
        if x == y: return None
        i = lab.setdefault(x, len(lab)); j = lab.setdefault(y, len(lab)); deg[i] = deg.get(i, 0)+1; deg[j] = deg.get(j, 0)+1; out.append((min(i, j), max(i, j)))
    return None if min(deg.values()) < 2 else tuple(sorted(out))


def graphs(m):
    res = {}

    def add(e, c):
        k = canon(e); res[k] = res.get(k, 0)+c
    add(tuple(sorted((min(i, (i+1) % m), max(i, (i+1) % m)) for i in range(m))), Fr(2**(m-1)))
    for k in range(1, m+1):
        for rs in comps(m-k, k):
            opts = []
            for i, r in enumerate(rs):
                j = (i+1) % k; o = []
                for p in range(r+1):
                    for x, sx in ((('a', j), 1), (('b', j), -1)):
                        for y, sy in ((('a', j), 1), (('b', j), -1)):
                            ed = [(('a', i), ('b', i))]; idn = []
                            for L, s, e, t in ((p, ('a', i), x, 'u'), (r-p, ('b', i), y, 'w')):
                                if L == 0: idn.append((s, e))
                                else:
                                    path = [s]+[(t, i, l) for l in range(1, L)]+[e]; ed += list(zip(path[:-1], path[1:]))
                            o.append((ed, idn, sx*sy*comb(r, p)))
                opts.append(o)
            for ch in itertools.product(*opts):
                e = merge([e for c in ch for e in c[0]], [e for c in ch for e in c[1]])
                if e is None: continue
                w = Fr(m, k)*(-1)**k
                for c in ch: w *= c[2]
                add(e, w)
    return {k: v for k, v in res.items() if v != 0}


def edges_of(key):
    V, b = key; it = iter(b); out = []
    for i in range(V):
        for j in range(i+1, V): out += [(i, j)]*next(it)
    return out


def graph_sum(ed, F):
    """sum over all indices of the product of matrix elements"""
    V = max(max(e) for e in ed)+1; mult = {}
    for e in ed: mult[e] = mult.get(e, 0)+1
    ops = []
    for (i, j), k in mult.items(): ops += [F.astype(float)**k, [i, j]]
    return float(np.einsum(*ops, [], optimize='greedy'))


def check_step1(R, mmax):
    rng = np.random.default_rng(3); n = 7; F = background(n, rng); P, T = pairs_T(n); A = T.astype(float)@Wmat(F, P)/(n*(n-2)); X = np.eye(len(P)); tr = [float(n)]; Y = np.eye(n)
    for m in range(1, mmax+1):
        X = X@A; Y = Y@F; tr.append(float(np.trace(Y)))
        if m in R:
            h = (n-1)*tr[m]+.5*sum(comb(m, k)*tr[k]*tr[m-k] for k in range(1, m)); g = sum(float(c)*graph_sum(edges_of(k), F) for k, c in R[m].items())
            print(f'  m={m}: {len(R[m]):3d} graphs   Tr W^m - (n-1) Tr phi^m - products = {np.trace(X)-h:.10g}   sum of graphs = {g:.10g}')


# ------------------------------------------------------------------ step 2: functions of one time difference are polynomials in ln t
def ktable(N):
    L = [[mp.mpf(0)]*(N+1) for _ in range(N+1)]
    for i in range(1, N+1):
        for j in range(1, N+1): L[i][j] = -(-1)**(i+j)*mp.zeta(i+j)/(i+j)*mp.binomial(i+j, i)

    def mul(A, B):
        C = [[mp.mpf(0)]*(N+1) for _ in range(N+1)]
        for i, j in itertools.product(range(N+1), repeat=2):
            if A[i][j] != 0:
                for k, l in itertools.product(range(N+1-i), range(N+1-j)): C[i+k][j+l] += A[i][j]*B[k][l]
        return C
    E = [[mp.mpf(int(i == j == 0)) for j in range(N+1)] for i in range(N+1)]; P = E
    for k in range(1, N+1):
        P = [[v/k for v in r] for r in mul(P, L)]; E = [[a+b for a, b in zip(r, s)] for r, s in zip(E, P)]
    return E


KT = ktable(8)


def pmul(f, h):
    r = [mp.mpf(0)]*(len(f)+len(h)-1)
    for i, a in enumerate(f):
        for j, b in enumerate(h): r[i+j] += a*b
    return r


def conv(f, h):
    r = [mp.mpf(0)]*(len(f)+len(h)-1)
    for i, u in enumerate(f):
        for j, v in enumerate(h):
            for a in range(i+1):
                for b in range(j+1): r[i-a+j-b] -= u*v*mp.ff(i, a)*mp.ff(j, b)*KT[a][b]
    return r


def graded():
    x, w = np.polynomial.legendre.leggauss(60); u, v, w = (x+1)/2, (1-x)/2, w/2
    for _ in range(3): w = w*6*u*v; u, v = u*u*(3-2*u), v*v*(3-2*v)
    return u, w


U, Wt = graded(); pv = lambda p, l: np.polynomial.polynomial.polyval(l, p); dp = lambda p: np.polynomial.polynomial.polyder(p) if len(p) > 1 else np.zeros(1)


def k4(fsc, fsd, ftc, ftd, fcd):
    """end points s (time 1), t (time 0), internal vertices c,d. For c later than d the integral over the response fields is
    int_0^1 dc int_0^c dd  d_c f_sc(1-c) f_tc(c) d_d[f_sd(1-d) f_cd(c-d)] f_td(d); the functions vanish at coinciding times."""
    def ordered(a, b, cc, dd, e):
        a, b, cc, dd, e = [np.array([float(x) for x in f]) for f in (a, b, cc, dd, e)]; g = np.convolve(b, e)

        def inner(c, omc):
            c = c[:, None]; omc = omc[:, None]; d = c/2*U; omd = 1-d; cd = c-d
            r = np.sum(c/2*Wt*(-pv(dp(b), np.log(omd))/omd*pv(e, np.log(cd))-pv(b, np.log(omd))*pv(dp(e), np.log(cd))/cd)*pv(dd, np.log(d)), 1)
            x = c/2*U; d = c-x; omd = omc+x; H1 = pv(dd, np.log(c)); f = -(pv(dp(b), np.log(omd))/omd*pv(e, np.log(x))+pv(b, np.log(omd))*pv(dp(e), np.log(x))/x)
            r += np.sum(c/2*Wt*f*(pv(dd, np.log(d))-H1), 1)
            return r-pv(b, np.log(1-c[:, 0]/2))*pv(e, np.log(c[:, 0]/2))*H1[:, 0]
        c = U/2; J = np.sum(Wt/2*(-pv(dp(a), np.log(1-c))/(1-c))*pv(cc, np.log(c))*inner(c, 1-c)); y = U/2; H = pv(cc, np.log(1-y))*inner(1-y, y)
        I1 = np.sum(Wt/2*(-pv(dp(g), np.log(1-y))/(1-y))*pv(dd, np.log(y)))+np.sum(Wt/2*(-pv(dp(g), np.log(y))/y)*(pv(dd, np.log(1-y))-dd[0]))-pv(g, np.log(.5))*dd[0]
        return J+np.sum(Wt/2*(-pv(dp(a), np.log(y))/y)*(H-cc[0]*I1))-pv(a, np.log(.5))*cc[0]*I1
    return ordered(fsc, fsd, ftc, ftd, fcd)+ordered(fsd, fsc, ftd, ftc, fcd)


CACHE = {}


def k4poly(*fs):
    """the core as a polynomial in ln t (interpolated in the shift of all logarithms)"""
    key = tuple(tuple(round(float(x), 12) for x in f) for f in fs)
    if key not in CACHE:
        shift = lambda f, l: [sum(f[i]*mp.binomial(i, j)*mp.mpf(l)**(i-j) for i in range(j, len(f))) for j in range(len(f))]
        D = sum(len(f)-1 for f in fs); xs = 2*np.cos(np.pi*(np.arange(D+1)+.5)/(D+1)); ys = [k4(*[shift(f, float(l)) for f in fs]) for l in xs]
        CACHE[key] = [mp.mpf(float(v)) for v in np.linalg.solve(np.vander(xs, D+1, increasing=True), np.array(ys))]
    return CACHE[key]


def value(edges, s, t, c0):
    """two-point function of the graph between s and t at time difference 1, every line being ln t + c0"""
    E = {}

    def add(i, j, f):
        k = (min(i, j), max(i, j)); E[k] = pmul(E[k], f) if k in E else f
    for i, j in edges: add(i, j, [mp.mpf(c0), mp.mpf(1)])
    pop = lambda i, j: E.pop((min(i, j), max(i, j)))
    while True:
        nb = {}
        for i, j in E: nb.setdefault(i, set()).add(j); nb.setdefault(j, set()).add(i)
        inner = [v for v in nb if v not in (s, t)]
        if any(len(nb[v]) == 1 for v in inner): return 0.
        v = next((v for v in inner if len(nb[v]) == 2), None)
        if v is not None:
            a, b = sorted(nb[v]); f, h = pop(a, v), pop(b, v); add(a, b, conv(f, h)); continue
        hit = next(((c, d) for c in inner for d in nb[c] if d in inner and d > c and len(nb[c]) == len(nb[d]) == 3 and len(nb[c] | nb[d]) == 4), None)
        if hit is None: break
        c, d = hit; a, b = sorted((nb[c] | nb[d])-{c, d}); add(a, b, k4poly(pop(a, c), pop(a, d), pop(b, c), pop(b, d), pop(c, d)))
    if any(k != (min(s, t), max(s, t)) for k in E): raise NotImplementedError(edges)
    return float(E[(min(s, t), max(s, t))][0]) if E else 0.


def no_cut_vertex(ed):
    V = max(max(e) for e in ed)+1

    def connected(ex):
        vs = [v for v in range(V) if v != ex]; seen = {vs[0]}; st = [vs[0]]
        while st:
            x = st.pop()
            for i, j in ed:
                if ex not in (i, j):
                    for p, q in ((i, j), (j, i)):
                        if p == x and q not in seen: seen.add(q); st.append(q)
        return len(seen) == len(vs)
    return connected(None) and (V == 2 or all(connected(v) for v in range(V)))


def derivative(R, c0):
    """dR/dphi_ab at phi = ln t + c0 (phi_ab = phi_ba is one variable)"""
    tot = 0.; big = 0.
    for key, c in R.items():
        ed = edges_of(key)
        if not no_cut_vertex(ed): continue
        val = 0.
        for e in sorted(set(ed)): rest = ed[:]; rest.remove(e); val += ed.count(e)*value(rest, e[0], e[1], c0)
        tot += 2*float(c)*val; big = max(big, abs(2*float(c)*val))
    return tot, big


if __name__ == '__main__':
    print('Step 1: graphs and explicit trace for a random background, n=7'); R = {m: graphs(m) for m in range(2, 8)}; check_step1(R, 7)
    l = [mp.mpf(0), mp.mpf(1)]; l2 = pmul(l, l); q = [mp.mpf('.3'), mp.mpf('-.7'), mp.mpf('.2')]
    print('Step 2: test of the K4 integral with a constant line c-d: numerical, exact')
    for a, b, c, d in ((l, l, l, l), (l2, l, l, q), (q, l2, l, l2)): print('  %.10f  %.10f' % (k4(a, b, c, d, [mp.mpf(1)]), pmul(conv(a, c), conv(b, d))[0]-conv(pmul(a, b), pmul(c, d))[0]))
    z2, z3 = np.pi**2/6, 1.2020569031595942; ref = {2: 0, 3: -np.pi**2/3, 4: 0, 5: np.pi**4/5, 6: 80*z2*z3, 7: 61/63*np.pi**6}
    print('  l_(m-1) = (1/2m) dR_m/dphi at phi = ln t + c, c = 0, 0.7, -1.3; largest single graph; closed form')
    for m in range(2, 8):
        v = [derivative(R[m], c) for c in (0, .7, -1.3)]; print(f'  m={m} ', *['%14.7f' % (x[0]/(2*m)) for x in v], '  %10.1f' % (v[0][1]/(2*m)), '  %14.7f' % ref[m])
