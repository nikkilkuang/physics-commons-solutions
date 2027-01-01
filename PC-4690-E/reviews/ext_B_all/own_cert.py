"""Referee's own rigorous certificate for a strip [c0,c1] (independent of certify_family.py).
Differences: (1) bivariate Taylor polynomials in (T,R) with remainder bounds (l^1 norm) instead of sup-balls for derivatives; the equation is expanded mechanically in eps = sqrt(s);
(2) all matrix products in ball arithmetic (acb_mat), no BLAS, no rounding analysis; (3) the increments in the ball by a mechanical Z/2-graded majorant; (4) own mesh, own Newton, own E.
Common with the text: norms, form of A, the criterion (3.9), (3.10), and the statements to be proved."""
import sys, time, numpy as np
from flint import arb, acb, acb_poly, acb_mat, ctx
import own
ctx.prec = 80
I = acb(0, 1); HALF = arb(1) / 2
def up(x): return arb(x.upper())
def need(b, what):
    if b is not True: raise ArithmeticError(what)
def largest(xs):
    """rigorous upper bound of the maximum (correction after review5_second_program.md, finding 1; before: max with a key in double precision)"""
    t = xs[0]
    for x in xs[1:]: t = t.max(x)
    need(t.is_finite(), 'a bound is not finite'); return up(t)
P2 = [arb(1) / 2**i for i in range(40)]
class F:
    """sum_{p,q} T^p R^q c[p,q] + remainder; c[p,q]: acb_poly for a sequence of half length L; r >= l^1 norm of the remainder for all |T|,|R| <= 1/2"""
    __slots__ = ('L', 'c', 'r', '_n')
    def __init__(s, L, c, r=None): s.L, s.c, s.r, s._n = L, c, (arb(0) if r is None else up(r)), None
    def norms(s):
        if s._n is None: s._n = {k: up(sum((abs(x) for x in v.coeffs()), arb(0))) for k, v in s.c.items()}
        return s._n
    def norm(s, rem=True): return up(sum((v * P2[k[0] + k[1]] for k, v in s.norms().items()), s.r if rem else arb(0)))
def lst(F_, k):
    v = F_.c[k].coeffs(); return v + [acb(0)] * (2 * F_.L + 1 - len(v))
def mul(a, b, deg):
    c, r = {}, a.r * b.norm() + a.norm(False) * b.r
    na, nb = a.norms(), b.norms()
    for (p, q), u in a.c.items():
        for (p2, q2), v in b.c.items():
            g = p + q + p2 + q2
            if g > deg: r += na[p, q] * nb[p2, q2] * P2[g]
            else:
                k = (p + p2, q + q2); w = u * v; c[k] = c[k] + w if k in c else w
    return F(a.L + b.L, c, r)
def pad(a, L):
    if a.L == L: return a
    m = L - a.L; assert m > 0
    return F(L, {k: acb_poly([acb(0)] * m + v.coeffs()) for k, v in a.c.items()}, a.r)
def add(a, b):
    L = max(a.L, b.L); a, b = pad(a, L), pad(b, L); c = dict(a.c)
    for k, v in b.c.items(): c[k] = c[k] + v if k in c else v
    return F(L, c, a.r + b.r)
def scal(x, a): return F(a.L, {k: v * acb(x) for k, v in a.c.items()}, abs(acb(x)) * a.r)
def modes(a, f): return F(a.L, {k: acb_poly([f(i - a.L) * x for i, x in enumerate(v.coeffs())]) for k, v in a.c.items()}, None)   # only for a.r = 0
def sel(a, par): return F(a.L, {k: acb_poly([x if (i - a.L) % 2 == par else acb(0) for i, x in enumerate(v.coeffs())]) for k, v in a.c.items()}, a.r)
def num(d, deg):
    """a scalar polynomial given by {(p,q): number}; terms of degree > deg go to the remainder"""
    return F(0, {k: acb_poly([acb(v)]) for k, v in d.items() if sum(k) <= deg} or {(0, 0): acb_poly([acb(0)])}, sum((abs(acb(v)) * P2[sum(k)] for k, v in d.items() if sum(k) > deg), arb(0)))
def rng(a):
    """enclosure of a real scalar F"""
    c0 = a.c[0, 0].coeffs(); c0 = c0[0].real if c0 else arb(0)
    return c0 + arb(0, 1) * up(sum((v * P2[k[0] + k[1]] for k, v in a.norms().items() if k != (0, 0)), a.r))
# coefficients of the cubic Lagrange polynomials at -1/2,-1/6,1/6,1/2
LC = []
NOD = [-arb(1) / 2, -arb(1) / 6, arb(1) / 6, arb(1) / 2]
for a in range(4):
    co, den = [arb(1)], arb(1)
    for b in range(4):
        if b != a:
            co = [(co[i - 1] if i else arb(0)) - NOD[b] * (co[i] if i < len(co) else arb(0)) for i in range(len(co) + 1)]; den *= NOD[a] - NOD[b]
    LC.append([v / den for v in co])
LCn = np.array([[float(v.mid()) for v in r] for r in LC])
def epoly_mul(A, B, deg):
    out = {}
    for p, a in A.items():
        for q, b in B.items():
            w = mul(a, b, deg); out[p + q] = add(out[p + q], w) if p + q in out else w
    return out
def epoly_add(*X):
    out = {}
    for A in X:
        for p, a in A.items(): out[p] = add(out[p], a) if p in out else a
    return out
def collect(P, spow, deg, ds=False):
    """coefficient of e^{ik.} divided by eps (k odd) or eps^2 (k even), with eps^2 = s; ds: derivative with respect to s"""
    out = None
    for p, a in P.items():
        for par, sh in ((1, 1), (0, 2)):
            e = p - sh
            if e < 0 or e % 2: continue
            b = sel(a, par); q = e // 2
            if ds:
                if q == 0: continue
                b = scal(q, mul(spow[q - 1], b, deg))
            else: b = mul(spow[q], b, deg)
            out = b if out is None else add(out, b)
    return out
class Cert:
    def __init__(s, mode, s0, s1, c0, c1, nodes, N, first, degH=6, degD=3):
        """s0, s1: balls or floats; nodes[a][b] = (tau, s, z) at T = NOD[a], R = NOD[b]"""
        s.mode, s.first, s.N = mode, first, N; n = s.n = max(len(x[2]) // 2 for r in nodes for x in r)
        s.J = N + (n + 1) // 2
        sm, d = (arb(s0) + arb(s1)) / 2, arb(s1) - arb(s0); s.d = d; s.sigma = sm + arb(0, HALF) * d
        cm, e = (arb(c0) + arb(c1)) / 2, arb(c1) - arb(c0)
        full = [[np.concatenate([[x[0], x[1]], own.pad(x[2], n)]) for x in r] for r in nodes]
        for r in full:
            for x in r: need(bool(np.array_equal(x[2:], x[2:][::-1].conj()) and x[0].imag == x[1].imag == 0 and x[2 + n] == 0 and x[3 + n] == 1), 'symmetric, normalised centre')
        # bicubic coefficients, exact in balls
        co = {}
        X = [[[acb(float(v.real), float(v.imag)) for v in x] for x in r] for r in full]
        tmp = [[[sum((LC[b][q] * X[a][b][i] for b in range(4)), acb(0)) for i in range(2 * n + 3)] for q in range(4)] for a in range(4)]
        for p in range(4):
            for q in range(4): co[p, q] = [sum((LC[a][p] * tmp[a][q][i] for a in range(4)), acb(0)) for i in range(2 * n + 3)]
        s.co = co
        dt = {(p - 1, q): [p * v for v in w] for (p, q), w in co.items() if p}
        def seqF(D, deg):
            hi = sum((sum((abs(v) for v in w[2:]), arb(0)) * P2[p + q] for (p, q), w in D.items() if p + q > deg), arb(0))
            return F(n, {k: acb_poly(w[2:]) for k, w in D.items() if sum(k) <= deg}, hi)
        s.seqs = lambda D, deg: (num({k: w[0].real for k, w in D.items()}, deg), num({k: w[1].real for k, w in D.items()}, deg), seqF(D, deg))
        s.par = {(0, 0): sm, (1, 0): d}; s.cp = {(0, 0): cm, (0, 1): e}
        s.build(degH, dt); s.first_cell(c0, c1, full) if first else None
        s.matrices(degD); s.finish()
    def omega(s, tau, deg):
        return num(s.par, deg) if s.mode == 'omega' else mul(num(s.par, deg), tau, deg)
    def phases(s, om, L, deg):
        """e^{-ij omega}, |j| <= L: list over (p,q) of arrays (index j+L), and bounds of the remainders for every j"""
        o0 = om.c[0, 0].coeffs()[0].real; de = F(0, {k: v for k, v in om.c.items() if k != (0, 0)}, om.r); mx = de.norm()
        pw = [F(0, {(0, 0): acb_poly([acb(1)])})]; MM = 14
        for m in range(MM): pw.append(mul(pw[-1], de, deg))
        base = [(-I * j * o0).exp() for j in range(-L, L + 1)]
        out = {}; rem = []
        fac = [arb(1)]
        for m in range(1, MM + 2): fac.append(fac[-1] * m)
        cfs = [{k: (v.coeffs() or [acb(0)])[0] for k, v in w.c.items()} for w in pw]
        keys = {k for w in cfs for k in w}
        mj = [[(-I * j)**m / fac[m] for m in range(MM + 1)] for j in range(-L, L + 1)]
        for k in keys:
            ms = [m for m in range(MM + 1) if k in cfs[m]]
            out[k] = [base[i] * sum((mj[i][m] * cfs[m][k] for m in ms), acb(0)) for i in range(2 * L + 1)]
        for j in range(-L, L + 1):
            a = abs(j); u = a * mx; rem.append(up(sum((arb(a)**m / fac[m] * pw[m].r for m in range(1, MM + 1)), arb(0)) + u**(MM + 1) / fac[MM + 1] * u.exp()))
        return out, rem
    def entry(s, ph, a, deg):
        """(e_j a_j)_j as F"""
        out, rem = ph; L = a.L; l0 = (len(rem) - 1) // 2 - L
        A = {k: lst(a, k) for k in a.c}; c = {}; r = arb(a.r)
        absa = [sum((abs(A[k][i]) * P2[sum(k)] for k in A), arb(0)) for i in range(2 * L + 1)]
        r += sum((rem[i + l0] * absa[i] for i in range(2 * L + 1)), arb(0)) + (largest(rem) * a.r)
        for k, e in out.items():
            for k2, v in A.items():
                g = sum(k) + sum(k2)
                if g > deg: r += sum((abs(e[i + l0]) * abs(v[i]) for i in range(2 * L + 1)), arb(0)) * P2[g]
                else:
                    kk = (k[0] + k2[0], k[1] + k2[1]); w = acb_poly([e[i + l0] * v[i] for i in range(2 * L + 1)]); c[kk] = c[kk] + w if kk in c else w
        return F(L, c, r)
    def symb(s, y, yd, c, deg):
        """P1 = (1+y)(1-cy), P2 = yd((1-c)-2cy) as eps-polynomials"""
        omc = add(num({(0, 0): 1}, deg), scal(-1, c)); one = F(0, {(0, 0): acb_poly([acb(1)])})
        yy = epoly_mul(y, y, deg)
        P1 = epoly_add({0: one}, {p: mul(omc, a, deg) for p, a in y.items()}, {p: scal(-1, mul(c, a, deg)) for p, a in yy.items()})
        ydy = epoly_mul(yd, y, deg)
        P2_ = epoly_add({p: mul(omc, a, deg) for p, a in yd.items()}, {p: scal(-2, mul(c, a, deg)) for p, a in ydy.items()})
        return P1, P2_
    def build(s, deg, dt):
        n = s.n; tau, ss, z = s.seqs(s.co, deg); vt, vs, v = s.seqs(dt, deg); c = num(s.cp, deg)
        s.tau, s.s, s.z, s.vt, s.vs, s.v, s.c = tau, ss, z, vt, vs, v, c
        om = s.om = s.omega(tau, deg); ph = s.phases(om, n, deg); p = s.entry(ph, z, deg)
        ik = lambda a: modes_r(a, lambda k: I * k, n)
        w = num({(0, 0): s.d}, deg) if s.mode == 'omega' else add(scal(s.d, tau), mul(num(s.par, deg), vt, deg))
        g = s.entry(ph, add(v, mul(scal(-1, w), ik(z), deg)), deg)
        y = {1: sel(z, 1), 2: sel(z, 0)}; yd = {1: sel(p, 1), 2: sel(p, 0)}; gg = {1: sel(g, 1), 2: sel(g, 0)}; vv = {1: sel(v, 1), 2: sel(v, 0)}
        P1, Pb = s.symb(y, yd, c, deg); sp = [F(0, {(0, 0): acb_poly([acb(1)])}), ss, mul(ss, ss, deg)]
        NL = epoly_mul(P1, yd, deg)
        s.H = add(collect(NL, sp, deg), mul(tau, ik(z), deg))
        hs = collect(NL, sp, deg, True)
        s.HT = add(add(collect(epoly_add(epoly_mul(P1, gg, deg), epoly_mul(Pb, vv, deg)), sp, deg), mul(hs, vs, deg)), add(mul(vt, ik(z), deg), mul(tau, ik(v), deg)))
        # approximate inverse from own floating-point matrix at the centre
        mid = lambda a: [complex(float(x.real.mid()), float(x.imag.mid())) for x in lst(a, (0, 0))]
        t0, s0, z0 = mid(tau)[0].real, mid(ss)[0].real, np.array(mid(z)); o0 = mid(om)[0].real; c0 = float(s.cp[0, 0].mid())
        N = s.N; M, h, hom, k, j = own.D(t0, s0, z0, o0, c0, 0. if s.mode == 'omega' else float(s.par[0, 0].mid()), N, N)
        A = np.linalg.inv(M); mir = lambda B: np.vstack([B[:2, ::-1].conj(), B[2:][::-1, ::-1].conj()]); A = (A + mir(A)) / 2; need(bool(np.array_equal(A, mir(A))), 'A symmetric')
        s.tm = float(t0); need(s.tm > 0, 'tau_m'); s.Aq = acb_mat(2 * N, 2 * N, [acb(float(x.real), float(x.imag)) for x in A.ravel()])
        s.wt = [arb(16), arb(8)] + [arb(abs(int(q))) for q in j]
        s.M = largest([sum((s.wt[i] * abs(s.Aq[i, q]) for i in range(2 * N)), arb(0)) for q in range(N)] + [1 / arb(s.tm)])
    def normA(s, poly, L):
        """|A u| for a sequence u (acb_poly of half length L)"""
        v = poly.coeffs(); v = v + [acb(0)] * (2 * L + 1 - len(v)); N = s.N; g = lambda k: v[k + L] if abs(k) <= L else acb(0)
        x = s.Aq * acb_mat(2 * N, 1, [g(k) for k in list(range(-N, 0)) + list(range(1, N + 1))])
        return up(sum((s.wt[i] * abs(x[i, 0]) for i in range(2 * N)), arb(0)) + sum((abs(g(k)) for k in range(-L, L + 1) if abs(k) > N), arb(0)) / s.tm)
    def supA(s, a): return up(sum((s.normA(v, a.L) * P2[sum(k)] for k, v in a.c.items()), s.M * a.r))
    def first_cell(s, c0, c1, full):
        # x*(c): tau = 1, s = 0, z_2 = (1-c)(2-i)/5;  difference to the centre at T = -1/2 as a cubic polynomial in R
        n = s.n; tot = arb(0)
        for q in range(4):
            w = [sum((s.co[p, q][i] * (-HALF)**p for p in range(4)), acb(0)) for i in range(2 * n + 3)]
            cq = (1 - s.cp[0, 0]) if q == 0 else (-s.cp[0, 1] if q == 1 else arb(0)); z2 = cq * acb(2, -1) / 5; z2m = cq * acb(2, 1) / 5
            w[0] -= 1 if q == 0 else 0; w[2 + n + 2] -= z2; w[2 + n - 2] -= z2m
            tot += (16 * abs(w[0]) + 8 * abs(w[1]) + sum((abs(k) * abs(w[2 + n + k]) for k in range(-n, n + 1) if abs(k) >= 2), arb(0))) * P2[q]
        s.hopf = up(tot)
    def matrices(s, deg):
        n, N, J = s.n, s.N, s.J
        tau, ss, z = s.seqs(s.co, deg); c = num(s.cp, deg); om = s.omega(tau, deg); ph = s.phases(om, J, deg); p = s.entry(ph, z, deg)
        y = {1: sel(z, 1), 2: sel(z, 0)}; yd = {1: sel(p, 1), 2: sel(p, 0)}
        P1, Pb = s.symb(y, yd, c, deg); sp = [F(0, {(0, 0): acb_poly([acb(1)])}), ss, mul(ss, ss, deg)]
        NL = epoly_mul(P1, yd, deg); hs = collect(NL, sp, deg, True); ctau = modes_r(z, lambda k: I * k, n)
        if s.mode == 'alpha':
            p1 = modes_r(p, lambda k: -I * k, n); ctau = add(ctau, mul(num(s.par, deg), collect(epoly_mul(P1, {1: sel(p1, 1), 2: sel(p1, 0)}, deg), sp, deg), deg))
        # symbols: column j (parity jp): eps^(1 or 2) * P, row parity
        def sym(P, jp):
            out = None
            for q, a in P.items():
                for lp in (0, 1):
                    kp = (jp + lp) % 2; e = q + (1 if jp else 2) - (1 if kp else 2)
                    if e < 0 or e % 2: continue
                    b = mul(sp[e // 2], sel(a, lp), deg); out = b if out is None else add(out, b)
            return out
        S1, S2 = [pad(sym(P1, i), 2 * n) for i in (0, 1)], [pad(sym(Pb, i), 2 * n) for i in (0, 1)]
        out, rem = ph; rows = list(range(-N, 0)) + list(range(1, N + 1)); js = list(range(2, J + 1)); L = 2 * n
        keys = sorted({(a, b) for a in range(deg + 1) for b in range(deg + 1) if a + b <= deg}, key=lambda k: (sum(k), k))
        l1 = [{k: lst(S1[i], k) for k in S1[i].c} for i in (0, 1)]; l2 = [{k: lst(S2[i], k) for k in S2[i].c} for i in (0, 1)]
        nS1 = [S1[i].norm() for i in (0, 1)]
        col = {}; remc = {}
        low = {k: [[] for _ in rows] for k in keys}; s.hi = {k: [] for k in keys}
        tc = {k: (v.coeffs() or [acb(0)])[0].real for k, v in tau.c.items()}
        Zc = []   # bounds of the columns
        cols = []
        for u in (ctau, hs): cols.append(({k: lst(u, k) for k in u.c}, u.L, u.r))
        for j in js:
            i = j % 2; cc = {}; r = S1[i].r + S2[i].r + rem[j + J] * nS1[i] + arb(j) * tau.r
            for k, e in out.items():
                for k2, v in l1[i].items():
                    g = sum(k) + sum(k2); f = e[j + J]
                    if g > deg: r += abs(f) * S1[i].norms()[k2] * P2[g]
                    else:
                        kk = (k[0] + k2[0], k[1] + k2[1]); w = [f * x for x in v]
                        cc[kk] = [a + b for a, b in zip(cc[kk], w)] if kk in cc else w
            for k2, v in l2[i].items(): cc[k2] = [a + b for a, b in zip(cc[k2], v)] if k2 in cc else list(v)
            for k, t in tc.items():
                if k not in cc: cc[k] = [acb(0)] * (2 * L + 1)
                cc[k][L] += I * j * (t - (arb(s.tm) if (k == (0, 0) and j > N) else 0))     # j > N: identity subtracted, A = 1/(ik tau_m) there
            cols.append((cc, None, r))
        w0 = [1 / arb(16), 1 / arb(8)] + [1 / arb(j) for j in js]
        tot = [arb(0)] * len(cols)
        for k in keys:
            mat = []; hi = []; nr = []
            for a, (cc, LL, r) in enumerate(cols):
                v = cc.get(k); j = None if a < 2 else js[a - 2]
                if v is None: mat.append([acb(0)] * (2 * N)); hi.append(arb(0)); continue
                if a < 2: get = lambda q, v=v, LL=LL: v[q + LL] if abs(q) <= LL else acb(0); K = range(-LL, LL + 1)
                else: get = lambda q, v=v, j=j: v[q - j + L] if abs(q - j) <= L else acb(0); K = range(j - L, j + L + 1)
                mat.append([get(q) for q in rows]); hi.append(sum((abs(get(q)) for q in K if abs(q) > N), arb(0)) / s.tm)
            if sum(k) <= 1:
                X = s.Aq * acb_mat(len(cols), 2 * N, [x for r_ in mat for x in r_]).transpose()
                for a in range(len(cols)):
                    e = {0: 0, 1: 1}.get(a, None if a < 2 or js[a - 2] > N else N + js[a - 2] - 1)   # row of the unit entry: tau, s, -N..-2, 2..N
                    tot[a] += (sum((s.wt[i] * abs(X[i, a] - (1 if (k == (0, 0) and i == e) else 0)) for i in range(2 * N)), arb(0)) + hi[a]) * P2[sum(k)]
            else:
                for a in range(len(cols)): tot[a] += (s.M * sum((abs(x) for x in mat[a]), arb(0)) + hi[a]) * P2[sum(k)]
        cb = [up((tot[a] + s.M * cols[a][2]) * w0[a]) for a in range(len(cols))]
        # columns |j| > J
        far = []
        for i in (0, 1):
            a1 = [sum((abs(l1[i][k][q]) * P2[sum(k)] for k in l1[i]), arb(0)) for q in range(2 * L + 1)]; a2 = [sum((abs(l2[i][k][q]) * P2[sum(k)] for k in l2[i]), arb(0)) for q in range(2 * L + 1)]
            Sg = sum(a1, arb(0)) + sum(a2, arb(0)) + S1[i].r + S2[i].r       # contains the 1 of e^{-ij omega}
            rest = sum((a1[q] + a2[q] for q in range(2 * L + 1) if abs(q - L) > J - N), arb(0)) + S1[i].r + S2[i].r
            far.append(up((abs(rng_(tau) - s.tm) + Sg / (J + 1)) / s.tm + s.M * rest / (J + 1)))
        s.colb = cb; s.far = far; s.Z0 = largest(cb + far)
    def pairs(s, a, w=None):
        """sup over Q of (sum over even k, sum over odd k) of |k|^w |a_k|"""
        res = []
        for par in (0, 1):
            t = arb(0)
            for k in a.c:
                t += sum((abs(q - a.L)**(w or 0) * abs(x) for q, x in enumerate(a.c[k].coeffs()) if (q - a.L) % 2 == par), arb(0)) * P2[sum(k)]
            res.append(up(t + a.r * (arb(a.L)**(w or 0))))
        return res
    def finish(s):
        need(s.Z0 < 1, 'Z0 %.3f' % float(s.Z0)); s.Y = s.supA(s.H); s.E = E = up(arb('1.4') * s.Y / (1 - s.Z0))
        kap = up(s.sigma) if s.mode == 'alpha' else arb(0); dl = kap * E / 16
        c, d1 = up(abs(rng_(s.c))), up(1 - arb(rng_(s.c).lower())); S = up(abs(rng_(s.s)))
        z0, z1, z2 = s.pairs(s.z), s.pairs(s.z, 1), s.pairs(s.z, 2); v0, v1 = s.pairs(s.v), s.pairs(s.v, 1); vt, vs = up(abs(rng_(s.vt))), up(abs(rng_(s.vs)))
        # Z/2-graded majorants [even, odd]; eps-polynomials {power: [even, odd]}
        gm = lambda a, b: [a[0] * b[0] + a[1] * b[1], a[0] * b[1] + a[1] * b[0]]
        def em(A, B):
            o = {}
            for p, a in A.items():
                for q, b in B.items(): w = gm(a, b); o[p + q] = [x + y for x, y in zip(o[p + q], w)] if p + q in o else w
            return o
        def ea(*X):
            o = {}
            for A in X:
                for p, a in A.items(): o[p] = [x + y for x, y in zip(o[p], a)] if p in o else a
            return o
        sc = lambda x, A: {p: [x * u for u in a] for p, a in A.items()}
        gr = lambda a: {1: [arb(0), a[1]], 2: [a[0], arb(0)]}
        def col(P, sv, ds=False):
            t = arb(0)
            for p, a in P.items():
                for par, sh in ((1, 1), (0, 2)):
                    e = p - sh
                    if e < 0 or e % 2: continue
                    q = e // 2
                    t += (q * sv**(q - 1) if q else arb(0)) * a[par] if ds else sv**q * a[par]
            return t
        def symn(P, jp, sv):
            t = arb(0)
            for p, a in P.items():
                for lp in (0, 1):
                    kp = (jp + lp) % 2; e = p + (1 if jp else 2) - (1 if kp else 2)
                    if e < 0 or e % 2: continue
                    t += sv**(e // 2) * a[lp]
            return t
        def maj(z, p, p1, g, sv):
            y, yd = gr(z), gr(p); P1 = ea(sc(d1, y), sc(c, em(y, y))); Pb = ea(sc(d1, yd), sc(2 * c, em(yd, y)))    # P1 without the 1
            return dict(A=[symn(P1, i, sv) for i in (0, 1)], B=[symn(Pb, i, sv) for i in (0, 1)], hs=col(em(P1, yd), sv, True), om=col(em(P1, gr(p1)), sv), G=col(ea(em(P1, gr(g)), em(Pb, gr(v0))), sv))
        W = up(abs(s.d)) if s.mode == 'omega' else up(abs(s.d) * abs(rng_(s.tau)) + kap * vt); dW = arb(0) if s.mode == 'omega' else up(abs(s.d)) * E / 16
        g = [v0[i] + W * z1[i] for i in (0, 1)]; gn = [g[i] + dl * (v1[i] + W * z2[i]) + (W + dW) * E + dW * z1[i] for i in (0, 1)]
        zn = [z0[0] + E / 2, z0[1] + E / 3]; pn = [zn[i] + dl * z1[i] for i in (0, 1)]; p1n = [z1[i] + E + dl * z2[i] for i in (0, 1)]
        a, b = maj(z0, z0, z1, g, S), maj(zn, pn, p1n, gn, S + E / 8)
        K = [(E + kap * (E + dl * (z2[0] + z2[1]) + b['om'] - a['om'])) / 16, (b['hs'] - a['hs']) / 8]
        for i, jm in ((1, 3), (0, 2)): K.append(E / 16 + dl * (1 + a['A'][i]) + (b['A'][i] - a['A'][i] + b['B'][i] - a['B'][i]) / jm)
        s.K = largest(K); s.Z = up(s.Z0 + s.M * s.K)
        need(s.Z < 1 and s.Y + s.Z * E < E, 'contraction Y %.1e Z0 %.3f Z %.3f' % (float(s.Y), float(s.Z0), float(s.Z)))
        KT = vt * E + E / 16 * (v1[0] + v1[1]) + (gn[0] - g[0] + gn[1] - g[1]) + (b['G'] - a['G']) + vs * (b['hs'] - a['hs'])
        s.rho = up((s.supA(s.HT) + s.M * KT) / (1 - s.Z)); pm = arb(0, 1)
        t, sv = rng_(s.tau) + pm * E / 16, rng_(s.s) + pm * E / 8; dtau, ds = rng_(s.vt) + pm * s.rho / 16, rng_(s.vs) + pm * s.rho / 8
        need(t > 0, 'tau > 0')
        if s.mode == 'omega': need(s.d < 0 and s.d * t - s.sigma * dtau > 0, 'omega tau\' > tau')
        else: need(s.d > 0 and dtau < 0, 'tau\' < 0')
        if s.first: need(ds > 0, 's increases'); need(s.hopf < E, 'Hopf point in the ball %.1e %.1e' % (float(s.hopf), float(E)))
        else: need(sv > 0, 's > 0')
    def end(s, a0, pieces=300):
        """(3.12) and a_* >= a0 at T = 1/2 for all c: direct ball arithmetic on many small pieces of R"""
        n, E = s.n, s.E; worst = None
        w = {q: [sum((s.co[p, q][i] * HALF**p for p in range(4)), acb(0)) for i in range(2 * n + 3)] for q in range(4)}
        sig = s.par[0, 0] + HALF * s.d
        x0 = [complex(float(v.real.mid()), float(v.imag.mid())) for v in w[0]]; z0 = np.array(x0[2:]); k = own.ks(n); th = np.linspace(0, 2 * np.pi, 4001)
        amp = np.where(k % 2 != 0, np.sqrt(x0[1].real), x0[1].real) * z0; theta = arb(float(th[np.argmax((amp[:, None] * np.exp(1j * np.outer(k, th))).sum(0).real)]))
        ex = [(I * int(q) * theta).exp() for q in range(0, n + 1)]
        for i in range(pieces):
            R = -HALF + (2 * i + 1) * arb(1) / (2 * pieces) + arb(0, 1) / (2 * pieces)
            x = [((w[3][q] * R + w[2][q]) * R + w[1][q]) * R + w[0][q] for q in range(2 * n + 3)]
            c = s.cp[0, 0] + R * s.cp[0, 1]; t, sv = x[0].real + arb(0, 1) * E / 16, x[1].real + arb(0, 1) * E / 8; pm = arb(0, 1)
            o = 2 * sum((x[2 + n + q] * ex[q] for q in range(1, n + 1, 2)), acb(0)).real + pm * E / 3; e = 2 * sum((x[2 + n + q] * ex[q] for q in range(2, n + 1, 2)), acb(0)).real + pm * E / 2
            y = sv.sqrt() * o + sv * e; a = sig / t if s.mode == 'omega' else sig; need(a >= arb(a0), 'a >= a0')
            l = (lambda u: (1 + c * u).log() / c) if c > arb('0.001') else (lambda u: u - c * u * u / 2 + c**2 * u**3 / 3 * (1 + arb(0, 1) * arb('0.01')))      # alternating series, 0 <= c <= 0.0011.., 0 <= u <= 1
            X = a - l(arb(1)) + l((-(1 + c) * a).exp()) - arb('0.03'); ew = ((1 + c) * X).exp(); f = (ew - 1) / (1 + c * ew); fp = (1 + f) * (1 - c * f)
            need(y > f, '(3.12)'); m = float(((y - f) / fp).lower()); worst = m if worst is None else min(m, worst)
        return worst
def modes_r(a, f, L):
    """multiplication by f(k), |f(k)| <= |k| <= L on the whole sequence (remainders live on |k| <= L)"""
    return F(a.L, {k: acb_poly([f(i - a.L) * x for i, x in enumerate(v.coeffs())]) for k, v in a.c.items()}, a.r * L)
rng_ = rng
