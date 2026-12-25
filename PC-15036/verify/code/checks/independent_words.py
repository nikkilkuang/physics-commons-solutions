"""Independent check of the graviton loop integrands (no FORM, no tensor algebra, no reduction to a d-dimensional Lagrangian).
1. The Einstein-Hilbert Lagrangian sqrt(-g) g^{mn}(Gam Gam-Gam Gam) of the full (d+1)-metric is expanded in explicit components to second order in the fluctuation dg_ij (temporal gauge,
   left mode e^{+xi t}, right mode e^{-xi t}, xi = 1) and to order M^2 tide^2 in the background, as truncated power series with exact rational coefficients.
2. The vertices are matrices in the d(d+1)/2 components.  Radial functions x^a r^(n(2-d)-2j) are Fourier transformed by differentiating the transform of the power; the x of a pure-tide
   vertex acts as a derivative on everything to its right, evaluated here by forward differences with step 1e-20 at 420 bits.
   The integrands agree for arbitrary background coefficients; where a coefficient of the vacuum solution is infinite (h22 and u22 at d=4) the number 3/7 is used in both codes.
3. The integrand Tr[G V G V ...] of every word of order M^3 tide^2, averaged over an orthogonal basis of tide tensors, is compared with the table produced by the FORM code (loops.py)
   at random rational loop momenta k = -i kappa.
usage: independent_words.py d E|B gauge [points] [workers] [words, e.g. 10_22+11_21]        d = 3, 4, 5, ... (B: d = 3, 4)      gauge: e  or  aa,bb,kk"""
import sys, os, itertools, random, time, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from multiprocessing import Pool
from flint import arb, arb_mat, fmpq, fmpq_mat, fmpq_mpoly_ctx, Ordering, ctx
import sympy as sp
import loops, vertices as tv, mag_vertices as mv, mag_background as mb, bgcache
from formrun import run
ctx.prec = 420; H = arb(1)/arb(10)**20
def pw(x, n):                                       # integer power by multiplication (arb ** int gives nan for a ball that contains 0)
    r = arb(1)
    for _ in range(abs(n)): r = r*x
    return r if n >= 0 else 1/r
# ---------------------------------------------------------------- tide tensors: orthogonal basis T^al, norm N_al (E_ij E_ij or B^2 = (d_k f_ij)^2/8), average <e_al e_al> = 1/(N_al * number)
def basis(d, tide):
    O = range(d)
    if tide == 'E':
        T = [{(i, j): 1, (j, i): 1} for i in O for j in range(i+1, d)]+[dict([((i, i), 1) for i in range(k)]+[((k, k), -k)]) for k in range(1, d)]; ip = lambda a, b: sum(v*b.get(k, 0) for k, v in a.items())
        T = [{k: fmpq(v) for k, v in t.items()} for t in T]
    else:                                               # w_{i|jk}: symmetric in jk, cyclic sum zero, traceless
        idx = [(i, j, k) for i in O for j in O for k in range(j, d)]; pos = {x: n for n, x in enumerate(idx)}; co = lambda i, j, k: pos[(i, min(j, k), max(j, k))]; rows = []
        def row(L):
            r = [0]*len(idx)
            for x in L: r[x] += 1
            rows.append(r)
        for i, j, k in itertools.combinations_with_replacement(O, 3): row([co(i, j, k), co(j, k, i), co(k, i, j)])
        for i in O: row([co(i, j, j) for j in O]); row([co(j, j, i) for j in O])
        N = [[fmpq(int(sp.Rational(x).p), int(sp.Rational(x).q)) for x in v] for v in sp.Matrix(rows).nullspace()]; full = lambda v: {(i, j, k): v[co(i, j, k)] for i in O for j in O for k in O}
        def ip(a, b):                                   # om_i = w_ijk x_j x_k, d_k f_ij = 2(w_jik-w_ijk)
            return sum((a[j,i,k]-a[i,j,k])*(b[j,i,k]-b[i,j,k])*4 for i in O for j in O for k in O)/8
        T = []
        for v in N:
            v = full(v)
            for t in T: c = ip(v, t)/ip(t, t); v = {k: v[k]-c*t[k] for k in v}
            T.append(v)
    return T, [ip(t, t) for t in T]
# ---------------------------------------------------------------- truncated series {(s,n,m,j): polynomial}: s = 0 background, 1 left, 2 right, 3 both modes; order M^n tide^m; radial factor r^(n(2-d)-2j)
def add(A, B, c=1):
    R = dict(A)
    for k, p in B.items(): R[k] = R[k]+p*c if k in R else p*c
    return {k: p for k, p in R.items() if not p.is_zero()}
def scal(A, c): return {k: p*c for k, p in A.items()}
def mul(A, B, only=None):
    R = {}
    for (s1, n1, m1, j1), p in A.items():
        for (s2, n2, m2, j2), q in B.items():
            if s1 & s2 or n1+n2 > 2 or m1+m2 > 2 or (only is not None and (s1 | s2) != only): continue
            k = (s1 | s2, n1+n2, m1+m2, j1+j2); R[k] = R[k]+p*q if k in R else p*q
    return {k: p for k, p in R.items() if not p.is_zero()}
def total(L):
    r = {}
    for z in L: r = add(r, z)
    return r
class Geometry:
    def __init__(s, d, tide, par):
        s.d, s.tide, s.P = d, tide, par; s.T, s.N = basis(d, tide); ns = d*(d+1)//2; s.pairs = [(i, j) for i in range(d) for j in range(i, d)]
        C = fmpq_mpoly_ctx.get(['x%d' % i for i in range(d)]+['l%d' % i for i in range(d)]+['r%d' % i for i in range(d)]+['a%d' % i for i in range(ns)]+['b%d' % i for i in range(ns)]+['e%d' % i for i in range(len(s.T))], Ordering.lex)
        g = C.gens(); s.x, s.kl, s.kr, s.a, s.b, s.e = g[:d], g[d:2*d], g[2*d:3*d], g[3*d:3*d+ns], g[3*d+ns:3*d+2*ns], g[3*d+2*ns:]; s.u = g[0]**0; s.one = {(0,0,0,0): s.u}
    def dx(s, A, i):                                    # i = 0: time, i >= 1: space
        R = {}
        def put(k, q):
            if not q.is_zero(): R[k] = R[k]+q if k in R else q
        for (sg, n, m, j), p in A.items():
            if i == 0:
                if sg in (1, 2): put((sg, n, m, j), p*(1 if sg == 1 else -1))
                continue
            put((sg, n, m, j), p.derivative(i-1)-(p*s.kl[i-1] if sg & 1 else 0*p)+(p*s.kr[i-1] if sg & 2 else 0*p)); w = n*(2-s.d)-2*j
            if w: put((sg, n, m, j+1), p*s.x[i-1]*w)
        return {k: p for k, p in R.items() if not p.is_zero()}
    def expo(s, A, c):
        R = t = s.one
        for k in range(1, 7): t = scal(mul(t, A), fmpq(c)/k); R = add(R, t)
        return R
    def fields(s):                                      # U, om_i, h_ij = gamma_ij-delta_ij, in the form solved for in background.py / mag_background.py
        d, x, P, O = s.d, s.x, s.P, range(s.d); z0 = 0*s.u; S = lambda it: sum(it, z0); r2 = S(t*t for t in x); TT = S(e*e*n for e, n in zip(s.e, s.N)); cl = lambda A: {k: p for k, p in A.items() if not p.is_zero()}; dl = lambda i, j: int(i == j)
        if s.tide == 'E':
            E = [[S(e*t[(i, j)] for e, t in zip(s.e, s.T) if (i, j) in t) for j in O] for i in O]; y = [S(E[i][j]*x[j] for j in O) for i in O]; Exx = S(x[i]*y[i] for i in O)
            U = {(0,1,0,0): -s.u, (0,0,1,0): Exx/2, (0,2,1,0): Exx*P['u21'], (0,1,2,0): TT*r2**2*P['u12']}; om = [{} for _ in O]
            h = [[{(0,2,0,0): s.u*(P['h20']*dl(i,j)), (0,1,1,0): (x[i]*y[j]+x[j]*y[i])*P['b']+r2*E[i][j]*P['e'], (0,0,2,0): TT*r2**2*(P['h02']*dl(i,j)), (0,2,2,0): TT*r2**2*(P['h22']*dl(i,j))} for j in O] for i in O]
        else:
            w = [S(e*x[j]*x[k]*t[(i, j, k)] for e, t in zip(s.e, s.T) for j in O for k in O if t[(i, j, k)] != 0) for i in O]; om = [cl({(0,0,1,0): v, (0,1,1,0): v*P['g1'], (0,2,1,0): v*P['g2']}) for v in w]
            U = {(0,1,0,0): -s.u, (0,0,2,0): TT*r2**2*P['u02'], (0,1,2,0): TT*r2**2*P['u12'], (0,2,2,0): TT*r2**2*P['u22']}
            h = [[total([{(0,n,m,0): t*(P['h%d%d' % (n,m)]*dl(i,j)), (0,n,m,1): t*x[i]*x[j]*P['k%d%d' % (n,m)]} for (n, m), t in (((2,0), s.u), ((1,2), TT*r2**2), ((2,2), TT*r2**2))]
                        +[{(0,0,2,0): TT*r2*(r2*(P['h02']*dl(i,j))+x[i]*x[j]*P['k02'])}]) for j in O] for i in O]
        return cl(U), om, [[cl(z) for z in row] for row in h]
    def vertex(s):
        """{(n,m,j): polynomial}: -2 * coefficient of (left mode)(right mode) in the Lagrangian"""
        d = s.d; D = d+1; R = range(D); O = range(d); U, om, h = s.fields(); W = s.expo(U, fmpq(-2, d-2)); N2 = s.expo(U, 2); chi = [[None]*d for _ in O]
        for a, (i, j) in enumerate(s.pairs): chi[i][j] = chi[j][i] = {(1,0,0,0): s.a[a], (2,0,0,0): s.b[a]}
        g = [[None]*D for _ in R]; g[0][0] = scal(N2, -1); No = [mul(N2, w) for w in om]
        for i in O:
            g[0][i+1] = g[i+1][0] = scal(No[i], -1)
            for j in range(i, d): g[i+1][j+1] = g[j+1][i+1] = add(mul(W, total([h[i][j], s.one if i == j else {}, chi[i][j]])), mul(No[i], om[j]), -1)
        eta = [-1]+[1]*d; mm = lambda A, B: [[total([mul(A[i][k], B[k][j]) for k in R]) for j in R] for i in R]; one = lambda i, j, c=1: scal(s.one, c) if i == j else {}
        X = [[one(i, j, eta[i]) for j in R] for i in R]                                     # inverse metric by Newton iteration
        for _ in range(3): T = mm(g, X); X = mm(X, [[add(one(i, j, 2), T[i][j], -1) for j in R] for i in R])
        T = mm(g, X); assert all(not add(T[i][j], one(i, j), -1) for i in R for j in R)
        P = [[scal(add(g[i][j], one(i, j, eta[i]), -1), eta[i]) for j in R] for i in R]; Q = P; L = {}      # log sqrt(-g) = tr log/2
        for k in range(1, 7): L = add(L, total([Q[i][i] for i in R]), fmpq((-1)**(k+1), 2*k)); Q = mm(Q, P)
        sg = s.expo(L, 1); dg = [[[s.dx(g[m][n], l) for l in R] for n in R] for m in R]; Gam = [[[None]*D for _ in R] for _ in R]
        for m in R:
            for n in range(m, D):
                low = [scal(add(add(dg[b][n][m], dg[b][m][n]), dg[m][n][b], -1), fmpq(1, 2)) for b in R]
                for a in R: Gam[a][m][n] = Gam[a][n][m] = total([mul(X[a][b], low[b]) for b in R])
        tr = [total([Gam[b][a][b] for b in R]) for a in R]; tot = {}
        for m in R:
            for n in range(m, D):
                z = total([mul(Gam[a][m][b], Gam[b][n][a]) for a in R for b in R]+[scal(mul(Gam[a][m][n], tr[a]), -1) for a in R]); tot = add(tot, mul(mul(sg, X[m][n]), z, 3), -2*(1 if m == n else 2))
        return {k[1:]: p for k, p in tot.items()}
class Radial:
    """int d^dx e^(q.x) x^a r^(n(2-d)-2j) in units f1 (n=1) and f2 (Q0)^((d-4)/2) (n=2), Q = -q.q = momentum squared; x_i -> d/dq_i"""
    def __init__(s, d): s.d = d; s.c = {}
    def terms(s, n, j, a):                              # {(monomial, shift of the power of Q, logarithm): coefficient}
        k = (n, j, a)
        if k in s.c: return s.c[k]
        if not any(a): r = {((0,)*s.d, 0, int(n == 1 and j > 0)): fmpq(1)}
        else:
            i = next(t for t in range(s.d) if a[t]); b = tuple(v-(t == i) for t, v in enumerate(a)); ex = fmpq(j-1) if n == 1 else fmpq(s.d-4, 2)+j; r = {}; up = lambda mo, e: tuple(v+(e if t == i else 0) for t, v in enumerate(mo))
            for (mo, sh, lg), c in s.terms(n, j, b).items():
                for key, v in (((up(mo, -1), sh, lg), c*mo[i]), ((up(mo, 1), sh-1, lg), c*(-2)*(ex+sh)), ((up(mo, 1), sh-1, 0), c*(-2*lg))):
                    if v != 0: r[key] = r.get(key, fmpq(0))+v
            r = {k_: v for k_, v in r.items() if v != 0}
        s.c[k] = r; return r
    def pref(s, n, j):
        h = fmpq(s.d, 2)
        if n == 1:
            if j == 0: return fmpq(1)
            r = fmpq(-(-1)**(j-1), math.factorial(j-1)*4**j)
            for i in range(j): r = r/(h-1+i)
            return r
        r = fmpq(1)
        for i in range(j): r = r/(h-(s.d-2)-1-i)/(s.d-2+i)/4
        return r
    def val(s, n, j, a, q, Q, Q0):
        T = s.terms(n, j, a); r = arb(0); assert not any(lg for _, _, lg in T), 'contact term'
        for (mo, sh, _), c in T.items():
            t = arb(c)*pw(Q, (j-1 if n == 1 else j)+sh)
            for i in range(s.d): t = t*pw(q[i], mo[i])
            r = r+t
        return (r*(Q/Q0)**(arb(s.d-4)/2) if n == 2 else r)*arb(s.pref(n, j))
class Check:
    def __init__(s, d, tide, par):
        s.d = d; G = Geometry(d, tide, par); ns = s.ns = len(G.pairs); s.nE = len(G.T); s.M = [1/(n*s.nE) for n in G.N]; s.F = Radial(d); s.T = {}
        for (n, m, j), p in G.vertex().items():
            D = s.T.setdefault((n, m), {})
            for mo, c in p.to_dict().items():
                a = mo[3*d:3*d+ns].index(1); b = mo[3*d+ns:3*d+2*ns].index(1); e = [k for k, z in enumerate(mo[3*d+2*ns:]) for _ in range(z)]; assert len(e) == m
                if m == 2:
                    if e[0] != e[1]: continue
                    c = c*s.M[e[0]]
                z = D.setdefault((mo[:d], j, mo[d:3*d]), {}); k = (e[0] if m == 1 else 0, a, b); z[k] = z.get(k, fmpq(0))+c
    def mats(s, nm, ko, ki, Q0=None):                   # {x exponents (pure-tide vertices) or None: [matrix for each tide component]}
        n, m = nm; new = lambda: [[[arb(0)]*s.ns for _ in range(s.ns)] for _ in range(s.nE if m == 1 else 1)]; q = [y-x for x, y in zip(ko, ki)]; Q = -sum((t*t for t in q), arb(0)); R = {}; LV = {}; kk = list(ko)+list(ki)
        for (xe, j, ke), z in s.T.get(nm, {}).items():
            f = arb(1)
            for t, e in zip(kk, ke): f = f*pw(t, e)
            if n:
                if (j, xe) not in LV: LV[(j, xe)] = s.F.val(n, j, xe, q, Q, Q0)
                f = f*LV[(j, xe)]
            else: assert j == 0
            A = R.setdefault(None if n else xe, new())
            for (al, a, b), c in z.items(): A[al][a][b] = A[al][a][b]+f*arb(c)
        R = {k: [arb_mat(x) for x in A] for k, A in R.items()}
        return R if R else {None if n else (0,)*s.d: [arb_mat(x) for x in new()]}
    def word(s, w, K):
        d, nv = s.d, len(w); nM = sum(v[0] > 0 for v in w); plus = lambda u, v: [x+y for x, y in zip(u, v)]; tide = [t for t, v in enumerate(w) if not v[0]]; cache = {}
        def lines(sh):
            L = 1; S = [arb(0)]*d; out = []
            for t, v in enumerate(w):
                out.append(plus(K[L], S))
                if v[0]: L = L % nM+1; S = [arb(0)]*d
                else: S = plus(S, sh[t])
            return out
        base = lines({t: [arb(0)]*d for t in tide}); Q0 = {t: -sum(((y-x)*(y-x) for x, y in zip(base[t], base[(t+1) % nv])), arb(0)) for t in range(nv)}; ky = lambda k: tuple(x.str(60, radius=False) for x in k)
        def V(t, ls):
            k = (t, ky(ls[t]), ky(ls[(t+1) % nv]))
            if k not in cache: cache[k] = s.mats(w[t], ls[t], ls[(t+1) % nv], Q0[t])
            return cache[k]
        def G(k):
            if ky(k) not in cache: cache[ky(k)] = s.mats((0,0), k, k)[(0,)*d][0].inv()
            return cache[ky(k)]
        exps = {t: sorted({xe for (xe, _, _) in s.T[w[t]]}) for t in tide}; grid = [sorted({n for a in exps[t] for n in itertools.product(*[range(z+1) for z in a])}) for t in tide]
        ones = [t for t, v in enumerate(w) if v[1] == 1]; assert len(ones) in (0, 2); tot = arb(0)
        for pt in itertools.product(*grid):             # forward differences: (-d/dp)^a = (-1/H)^|a| prod_i sum_n binom(a_i,n_i) (-1)^(a_i-n_i) shift(n H)
            ls = lines({t: [H*z for z in n] for t, n in zip(tide, pt)}); Gs = [G(k) for k in ls]; Vt = [V(t, ls) for t in range(nv)]
            for t, n in zip(tide, pt):                  # contraction with the difference weights (the vertices factorise)
                A = None
                for xe, mats in Vt[t].items():
                    if any(ni > ai for ni, ai in zip(n, xe)): continue
                    c = arb(math.prod(math.comb(ai, ni)*(-1)**(ai-ni) for ni, ai in zip(n, xe)))*(-1/H)**sum(xe); A = [m*c for m in mats] if A is None else [p+m*c for p, m in zip(A, mats)]
                Vt[t] = {None: A}
            if any(v[None] is None for v in Vt): continue
            for al in range(s.nE if ones else 1):
                R = None
                for t in range(nv): Y = Gs[t]*Vt[t][None][al if t in ones else 0]; R = Y if R is None else R*Y
                tot = tot+sum((R[i, i] for i in range(s.ns)), arb(0))*(arb(s.M[al]) if ones else 1)
        return tot
def tabval(tab, K, nM):
    sq = lambda u: sum((x*x for x in u), arb(0)); A = {l: 1-sq(K[l]) for l in K}; df = lambda i, j: -sq([x-y for x, y in zip(K[i], K[j])]); u = arb(1); v = [A[1], A[2]]+([A[3], df(2, 3), df(3, 1)] if nM == 3 else [u, u, u])+[df(1, 2)]; r = arb(0)
    for ex, c in tab.items():
        t = arb(c)
        for x, e in zip(v, ex): t = t*pw(x, e)
        r = r+t
    return r
def job(a):
    w, npt = a; t0 = time.time(); src, nM = loops.diagram_source(2, w, FV, sp.Integer(d), None, tide); tab = loops.parse_out(run(src, 'ind%s%s' % ('_'.join('%d%d' % v for v in w), TAG))); rnd = random.Random(str((d, tide, w))); out = []
    for _ in range(npt):
        K = {l: [arb(fmpq(rnd.randint(-40, 40), 97)) for _ in range(d)] for l in range(1, nM+1)}; x, y = C.word(w, K), tabval(tab, K, nM); z = float(abs(x-y)/abs(y)) if tab else float(abs(x)); out.append((x.str(18, radius=False), y.str(18, radius=False), z if z == z else float('inf')))
    return w, len(tab), out, time.time()-t0
if __name__ == '__main__':
    d = int(sys.argv[1]); tide = sys.argv[2]; g = sys.argv[3]; npt = int(sys.argv[4]) if len(sys.argv) > 4 else 1; nw = int(sys.argv[5]) if len(sys.argv) > 5 else 3; only = sys.argv[6].split('+') if len(sys.argv) > 6 else None; t0 = time.time()
    TAG = '_%s%d_%s' % (tide, d, g.replace(',', '_').replace('-', 'm').replace('/', 'o')); f = lambda v: fmpq(int(v.p), int(v.q))
    ex0 = tv.exact
    def exact(v):
        v = sp.cancel(v); return ex0(v) if v.is_Rational else sp.Rational(3, 7)
    tv.exact = exact; q = [sp.Rational(x) for x in g.split(',')]; par = tv.params(d, q[0], bgcache.load(), 0) if tide == 'E' else mv.params(d, tuple(q)); num = {k: f(sp.Rational(v.strip('()'))) for k, v in par.items()}
    C = Check(d, tide, num); ws = [nk for w in loops.words((3,2), [(1,0),(0,1),(2,0),(1,1),(0,2),(2,1),(1,2),(2,2)]) for nk, _ in loops.necklaces(w)]; ws = [w for w in ws if only is None or '_'.join('%d%d' % v for v in w) in only]
    print('second variation of the Einstein-Hilbert action: %.1fs' % (time.time()-t0), flush=True)
    FV = {nm: (tv if tide == 'E' else mv).vertex(2, nm, par, '_ind'+TAG) for nm in {v for w in ws for v in w}}; ws.sort(key=lambda w: -len(w)); worst = 0
    with Pool(nw) as P:
        for w, n, out, dt in P.imap_unordered(job, [(w, npt) for w in ws], chunksize=1):
            worst = max([worst]+[o[2] for o in out]); print('%-15s %6d terms   %s   (%.0fs)' % (' '.join('%d%d' % v for v in w), n, '   '.join('components %s   FORM %s   rel. diff. %.0e' % o for o in out), dt), flush=True)
    assert worst < 1e-12, worst
    print('d=%d tide %s gauge %s: %d words, %d random point(s) each, largest relative difference %.1e   (%.0fs)' % (d, tide, g, len(ws), npt, worst, time.time()-t0))
