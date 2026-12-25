"""Exact explicit-component evaluation of the outer-region (local) functionals on stationary vacuum backgrounds in D=4 (Euclidean form, real twist a):
     ds^2 = N^2 (dtau+a)^2 + h_ij dx^i dx^j ,   k = d/dtau ,  f = da ,  U = log N ,   v=(grad U)^2.
All fields are truncated power series in the mass M (<=M^3) and the tide amplitude q (<=q^2) with rational coefficients; r=1 (dimensional analysis restores r),
x=cos(theta) at rational nodes; angular averages by exact polynomial interpolation.   Lorentzian magnetic tide: q^2 -> -q^2 (a = i om).

For F = sum_b sigma_b Tr log(-Box-Q_b) at fixed Killing frequency xi the local 1/xi coefficient in d=3-2eps contains, relative to the covariant one,
     T + X ,
 T = int_0^1 dt < sqrt(g_t) (-U) tr a_2[g_t=e^{-2tU} g] > = -alpha u + (n/180)[ -3 (Box U)^2 + 4 v Box U - 2 v^2 ]
 X = -(1/2)(b1+2 b2) with b_p the coefficient of s^2 (s xi^2)^p in the fixed-xi heat kernel, from a_6 (hep-th/0306138, eq. for a_6) and exact constant-field terms:
     b1 = tr{ -2A^2(P+R3/6) + (1/3)(DA)^2 + (1/3) f_ij A F_ij - (1/12) f^2 (P+R3/6) } - (n/360)[ -4(D_k f_ij)^2 + 2 (D_j f_ij)^2 + 6 R_ijkl f_ij f_kl - 4 R_jk f_jn f_kn ]
     b2 = tr{ (2/3) A^4 + (1/6) f^2 A^2 } + (7n/1440)(f^2)^2 ,        b0 = tr{ (1/2)(P+R3/6)^2+F_ij^2/12 } + (n/180)(Riem3^2-Ric3^2)
   (3D optical metric h/N^2; A = connection along k = -nabla_mu k^nu; F_ij = Om_ij - f_ij A; P+R3/6 = A^2 + N^2 Q + f^2/24 for R_g=0).
"""
import sympy as sp, itertools, sys
from fractions import Fraction as Fr
from flint import fmpq
KM, KQ = 3, 2
IDX = [(a, b) for a in range(KM+1) for b in range(KQ+1)]; POS = {p: i for i, p in enumerate(IDX)}; NC = len(IDX)
MUL = [(POS[p], POS[s], POS[p[0]+s[0], p[1]+s[1]]) for p in IDX for s in IDX if p[0]+s[0] <= KM and p[1]+s[1] <= KQ]
Z = fmpq(0)
class S:
    __slots__ = ('c',)
    def __init__(s, c): s.c = c
    def __add__(s, o): return S([x+y for x, y in zip(s.c, o.c)]) if isinstance(o, S) else S([s.c[0]+o]+s.c[1:])
    __radd__ = __add__
    def __neg__(s): return S([-x for x in s.c])
    def __sub__(s, o): return s+(-o)
    def __rsub__(s, o): return (-s)+o
    def __mul__(s, o):
        if not isinstance(o, S): return S([x*o for x in s.c]) if o != 0 else ZERO
        r = [Z]*NC; a, b = s.c, o.c
        za = [x != 0 for x in a]; zb = [x != 0 for x in b]
        for i, j, k in MUL:
            if za[i] and zb[j]: r[k] = r[k]+a[i]*b[j]
        return S(r)
    __rmul__ = __mul__
    def nz(s): return any(x != 0 for x in s.c)
    def inv(s):
        a0 = s.c[0]; u = (s*(1/a0)) - fmpq(1); r = ONE; t = ONE
        for _ in range(KM+KQ): t = -(t*u); r = r+t
        return r*(1/a0)
    def log1(s):           # log of 1+...
        assert s.c[0] == 1; u = s-fmpq(1); r = ZERO; t = ONE
        for n in range(1, KM+KQ+1): t = t*u; r = r+t*fmpq((-1)**(n+1), n)
        return r
    def sqrt1(s):
        assert s.c[0] == 1; u = s-fmpq(1); r = ONE; t = ONE; b = fmpq(1)
        for n in range(1, KM+KQ+1): t = t*u; b = b*(fmpq(1, 2)-(n-1))/n; r = r+t*b
        return r
ZERO = S([Z]*NC); ONE = S([fmpq(1)]+[Z]*(NC-1))
M, q, r, x = sp.symbols('M q r x')
def ser(e, nodes):
    """sympy expression polynomial in M,q -> list of S at r=1 and each node"""
    e = sp.expand(e)
    if e == 0: return [ZERO]*len(nodes)
    P = sp.Poly(e, M, q); out = [[Z]*NC for _ in nodes]
    for (a, b), c in P.terms():
        if a <= KM and b <= KQ:
            nu, de = [[(j, Fr(int(v.p), int(v.q))) for (i_, j), v in sp.Poly(z, r, x).terms()] for z in sp.fraction(sp.together(c))]      # r=1
            for i, n in enumerate(nodes):
                v = sum(w*n**j for j, w in nu)/sum(w*n**j for j, w in de); out[i][POS[a, b]] = fmpq(v.numerator, v.denominator)
    return [S(c) for c in out]
def trunc(e):
    e = sp.expand(e); P = sp.Poly(e, M, q); return sum(c*M**a*q**b for (a, b), c in P.terms() if a <= KM and b <= KQ)
finv = sum((2*M/r)**k for k in range(KM+1)); f0 = 1-2*M/r
class Geo:
    """n-dim metric (dict (i,j)->expr), coordinates X (symbols or None) ; first/second derivatives, Christoffels, Riemann (R^m_nrs = d_r Gam^m_ns - ...)"""
    def __init__(s, G, X, nodes):
        n = len(X); s.n = n; s.g = {}; s.d1 = {}; s.d2 = {}; s.nodes = nodes
        for i in range(n):
            for j in range(i, n):
                e = G.get((i, j), sp.Integer(0))
                if e == 0: continue
                s.g[i, j] = ser(e, nodes)
                for a in range(n):
                    if X[a] is None: continue
                    ea = sp.diff(e, X[a])
                    if ea == 0: continue
                    s.d1[i, j, a] = ser(ea, nodes)
                    for b in range(a, n):
                        if X[b] is None: continue
                        eab = sp.diff(ea, X[b])
                        if eab != 0: s.d2[i, j, a, b] = ser(eab, nodes)
    def at(s, k):
        n = s.n; rg = range(n); g = [[(s.g.get((min(i, j), max(i, j))) or [ZERO]*(k+1))[k] for j in rg] for i in rg]
        d = lambda i, j, a: (s.d1.get((min(i, j), max(i, j), a)) or [ZERO]*(k+1))[k]
        dd = lambda i, j, a, b: (s.d2.get((min(i, j), max(i, j), min(a, b), max(a, b))) or [ZERO]*(k+1))[k]
        gi = matinv(g); Gl = [[[(d(a, b, c)+d(a, c, b)-d(b, c, a))*fmpq(1, 2) for c in rg] for b in rg] for a in rg]
        Gu = [[[sm(gi[a][e]*Gl[e][b][c] for e in rg if gi[a][e].nz() and Gl[e][b][c].nz()) for c in rg] for b in rg] for a in rg]
        R = {}
        for a in rg:
            for b in range(a+1, n):
                for c in rg:
                    for e in range(c+1, n):
                        if (c, e) < (a, b): continue
                        t = (dd(b, c, a, e)+dd(a, e, b, c)-dd(a, c, b, e)-dd(b, e, a, c))*fmpq(1, 2)*fmpq(1)
                        t = t+sm(Gl[p][b][c]*Gu[p][a][e]-Gl[p][b][e]*Gu[p][a][c] for p in rg)
                        for (i, j, si) in ((a, b, 1), (b, a, -1)):
                            for (l, m, sj) in ((c, e, 1), (e, c, -1)): R[i, j, l, m] = R[l, m, i, j] = t if si*sj == 1 else -t
        Rl = lambda i, j, l, m: R.get((i, j, l, m), ZERO)
        return g, gi, Gu, Rl, d, dd
def sm(it):
    t = ZERO
    for z in it: t = t+z
    return t
def matinv(g):
    n = len(g); A = [row[:]+[ONE if i == j else ZERO for j in range(n)] for i, row in enumerate(g)]
    for i in range(n):
        p = A[i][i].inv(); A[i] = [z*p for z in A[i]]
        for j in range(n):
            if j != i and A[j][i].nz(): f = A[j][i]; A[j] = [u-f*w for u, w in zip(A[j], A[i])]
    return [row[n:] for row in A]
def mm(A, B): n = len(A); return [[sm(A[i][k]*B[k][j] for k in range(n) if A[i][k].nz() and B[k][j].nz()) for j in range(n)] for i in range(n)]
def tr(A): return sm(A[i][i] for i in range(len(A)))
def trp(A, B): return sm(A[i][k]*B[k][i] for i in range(len(A)) for k in range(len(A)) if A[i][k].nz() and B[k][i].nz())
PAIRS = [(i, j) for i in range(4) for j in range(i, 4)]
def sym2(Av):
    """induced action on symmetric covariant tensors h_mn (basis: h_ij, i<=j)"""
    o = [[ZERO]*10 for _ in range(10)]; at = {p: i for i, p in enumerate(PAIRS)}
    for i, (m, n) in enumerate(PAIRS):
        for p in range(4):
            if Av[m][p].nz(): j = at[min(p, n), max(p, n)]; o[i][j] = o[i][j]+Av[m][p]
            if Av[n][p].nz(): j = at[min(p, m), max(p, m)]; o[i][j] = o[i][j]+Av[n][p]
    return o
def local(geo4, geo3, afun, nodes, spins=(0, 0.5, 1, 2, 3), want_b0=True):
    """returns list (per node) of dict of densities times sqrt(g4)"""
    res = []
    for k in range(len(nodes)):
        g, gi, Gu, R, d, dd = geo4.at(k); N2 = g[0][0]; iN2 = N2.inv(); rg = range(4)
        # sqrt g4: det
        sq = detS(g).sqrt1(); U = N2.log1()*fmpq(1, 2)
        Ud = [d(0, 0, a)*iN2*fmpq(1, 2) for a in rg]; Udd = [[dd(0, 0, a, b)*iN2*fmpq(1, 2)-d(0, 0, a)*d(0, 0, b)*iN2*iN2*fmpq(1, 2)-sm(Gu[c][a][b]*Ud[c] for c in rg) for b in rg] for a in rg]
        v = sm(gi[a][b]*Ud[a]*Ud[b] for a in rg for b in rg if gi[a][b].nz()); box = sm(gi[a][b]*Udd[a][b] for a in rg for b in rg if gi[a][b].nz())
        # Riemann mixed: Ru[m][n][r][s] = R^m_{n r s}
        Ru = [[[[sm(gi[m][e]*R(e, n, a, b) for e in rg if gi[m][e].nz()) for b in rg] for a in rg] for n in rg] for m in rg]
        Ric = [[sm(Ru[m][a][m][b] for m in rg) for b in rg] for a in rg]
        # Riem^2 = R^{mn}_{rs} R^{rs}_{mn}
        Rm = [[[[sm(gi[n][e]*Ru[m][e][a][b] for e in rg if gi[n][e].nz()) for b in rg] for a in rg] for n in rg] for m in rg]
        Riem2 = sm(Rm[m][n][a][b]*Rm[a][b][m][n] for m in rg for n in rg for a in rg for b in rg if Rm[m][n][a][b].nz())
        # connection along k on covectors: A_m^n = - nabla_m k^n = -Gam^n_{m tau}
        Av = [[-Gu[n][m][0] for n in rg] for m in rg]; Om = lambda a, b: [[-Ru[n][m][a][b] for n in rg] for m in rg]
        A2 = mm(Av, Av); trA2 = tr(A2); trA4 = trp(A2, A2)
        Omk = [Om(a, 0) for a in rg]; DA2 = sm(gi[a][b]*trp(Omk[a], Omk[b]) for a in rg for b in rg if gi[a][b].nz())        # g^{ab} tr Om(a,k)Om(b,k)
        # f = d a, a_i = g_{0i}/N^2
        ga, gb = afun(k); fd = [[ZERO]*4 for _ in rg]
        for i in range(1, 4):
            for j in range(1, 4): fd[i][j] = gb(j, i)-gb(i, j)                                   # d_i a_j - d_j a_i , gb(j,i)=d_i a_j
        gh = [[(gi[i][j] if i and j else ZERO) for j in rg] for i in rg]                          # horizontal inverse metric: g^{ij}, i,j spatial
        fu = [[sm(gh[i][a]*gh[j][b]*fd[a][b] for a in range(1, 4) for b in range(1, 4) if gh[i][a].nz() and gh[j][b].nz() and fd[a][b].nz()) for j in rg] for i in rg]
        f2 = sm(fu[i][j]*fd[i][j] for i in rg for j in rg)
        # f^{ij} tr(A Om(e_i,e_j)), e_i = d_i - a_i d_tau
        def OmH(i, j):
            o = Om(i, j); oi, oj = Omk[i], Omk[j]      # Om(i,0), Om(j,0);  Om(e_i,e_j) = Om(i,j) - a_j Om(i,0) + a_i Om(j,0)
            return [[o[m][n]-ga(j)*oi[m][n]+ga(i)*oj[m][n] for n in rg] for m in rg]
        Oh = {(i, j): OmH(i, j) for i in range(1, 4) for j in range(i+1, 4)}
        fAO = sm(fu[i][j]*trp(Av, Oh[i, j])*fmpq(2) for (i, j) in Oh if fu[i][j].nz())
        N4 = N2*N2; iN4 = iN2*iN2; f2o = N4*f2
        out = {'Riem2': sq*Riem2, 'UR2': sq*U*Riem2, 'v2': sq*v*v, 'vbox': sq*v*box, 'box2': sq*box*box, 'boxchk': box-N2*f2*fmpq(1, 4), 'Ric': Ric, 'sq': sq, 'g': g}
        # 3D optical metric pieces
        h, hi, Hu, R3, _, _ = geo3.at(k); r3 = range(3); F = [[fd[i+1][j+1] for j in r3] for i in r3]
        dF = lambda i, j, c: afun.dd(k, j+1, i+1, c+1)-afun.dd(k, i+1, j+1, c+1)
        DF = [[[dF(i, j, c)-sm(Hu[p][c][i]*F[p][j]+Hu[p][c][j]*F[i][p] for p in r3) for c in r3] for j in r3] for i in r3]   # D_c f_ij
        up = lambda T: [[sm(hi[i][a]*hi[j][b]*T[a][b] for a in r3 for b in r3 if hi[i][a].nz() and hi[j][b].nz() and T[a][b].nz()) for j in r3] for i in r3]
        Fu = up(F); DFc = [[[DF[i][j][c] for j in r3] for i in r3] for c in r3]; DFu = [up(t) for t in DFc]
        g1 = sm(hi[c][e]*DFu[c][i][j]*DFc[e][i][j] for c in r3 for e in r3 if hi[c][e].nz() for i in r3 for j in r3)
        div = [sm(hi[c][j]*DF[i][j][c] for c in r3 for j in r3 if hi[c][j].nz()) for i in r3]; g2 = sm(hi[i][j]*div[i]*div[j] for i in r3 for j in r3 if hi[i][j].nz())
        g3 = sm(R3(i, j, a, b)*Fu[i][j]*Fu[a][b] for i in r3 for j in r3 for a in r3 for b in r3)
        Rc3 = [[sm(hi[a][b]*R3(a, i, b, j) for a in r3 for b in r3 if hi[a][b].nz()) for j in r3] for i in r3]; Fm = [[sm(hi[n][b]*F[j][b] for b in r3 if hi[n][b].nz()) for n in r3] for j in r3]
        Rcu = up(Rc3); g4_ = sm(Rcu[j][a]*Fm[j][n]*F[a][n] for j in r3 for a in r3 for n in r3)
        f23 = sm(Fu[i][j]*F[i][j] for i in r3 for j in r3); out['f2chk'] = f23-f2o
        sqo = sq*iN4                                                                             # sqrt(optical 3-metric)
        fbr = sqo*(g1*fmpq(-4)+g2*fmpq(2)+g3*fmpq(6)+g4_*fmpq(-4)); out['fbr'] = fbr
        if want_b0:
            R3u = [[[[sm(hi[m][e]*R3(e, n, a, b) for e in r3 if hi[m][e].nz()) for b in r3] for a in r3] for n in r3] for m in r3]
            Rm3 = [[[[sm(hi[n][e]*R3u[m][e][a][b] for e in r3 if hi[n][e].nz()) for b in r3] for a in r3] for n in r3] for m in r3]
            Rie3 = sm(Rm3[m][n][a][b]*Rm3[a][b][m][n] for m in r3 for n in r3 for a in r3 for b in r3); Rc32 = sm(Rcu[i][j]*Rc3[i][j] for i in r3 for j in r3); geom = Rie3-Rc32
        # bundle traces: scalar, vector, sym tensor
        W = {}
        if 0 in spins: W['s'] = dict(n=1, A2=ZERO, A4=ZERO, A2Q=ZERO, Q2=ZERO, DA2=ZERO, fAO=ZERO, FF=ZERO)
        OO = sm(gh[i][a]*gh[j][b]*trp(Oh2(Oh, i, j), Oh2(Oh, a, b)) for i in range(1, 4) for j in range(1, 4) for a in range(1, 4) for b in range(1, 4) if i != j and a != b and gh[i][a].nz() and gh[j][b].nz()) if want_b0 else ZERO
        W['v'] = dict(n=4, A2=trA2, A4=trA4, A2Q=ZERO, Q2=ZERO, DA2=DA2, fAO=fAO, FF=OO)
        # 4-component spinor, -Dslash^2 = -Box + R/4 (R=0): generators X -> X_ab g^a g^b/4 ; tr_S(XY) = tr_V(XY)/2 , tr_S X^4 = (3/16)(tr_V X^2)^2 - tr_V X^4/4 (bundle_traces.py)
        if 0.5 in spins: h2 = fmpq(1, 2); W['sp'] = dict(n=4, A2=trA2*h2, A4=trA2*trA2*fmpq(3, 16)-trA4*fmpq(1, 4), A2Q=ZERO, Q2=ZERO, DA2=DA2*h2, fAO=fAO*h2, FF=OO*h2)
        if 2 in spins:
            Ah = sym2(Av); Ah2 = mm(Ah, Ah); at = {p: i for i, p in enumerate(PAIRS)}; Qh = [[ZERO]*10 for _ in range(10)]
            # (Qh)_{mn} = 2 R_m^p_n^s h_ps ;  R_m^p_n^s = g^{pa} g^{sb} R_{m a n b}
            Rx = [[[[None]*4 for _ in rg] for _ in rg] for _ in rg]
            for i, (m, n) in enumerate(PAIRS):
                T = [[R(m, a, n, b) for b in rg] for a in rg]; T1 = mm([list(z) for z in gi], T); T2 = mm(T1, gi)      # g^{pa}R_{manb}g^{bs}
                for p in rg:
                    for s_ in rg:
                        if T2[p][s_].nz(): j = at[min(p, s_), max(p, s_)]; Qh[i][j] = Qh[i][j]+T2[p][s_]*fmpq(2)
            W['h'] = dict(n=10, A2=trA2*fmpq(6), A4=trp(Ah2, Ah2), A2Q=trp(Ah2, Qh), Q2=trp(Qh, Qh), DA2=DA2*fmpq(6), fAO=fAO*fmpq(6), FF=OO*fmpq(6)); W['h']['A2chk'] = tr(Ah2)
        if 3 in spins:                                                                          # 2-forms: basis w_ij, i<j ; (Qw)_mn = R_mn^rs w_rs
            ap = [(i, j) for i in rg for j in range(i+1, 4)]; at = {p: i for i, p in enumerate(ap)}; Af = [[ZERO]*6 for _ in ap]; Qf = [[ZERO]*6 for _ in ap]
            for i, (m, n) in enumerate(ap):
                for p in rg:
                    if p != n and Av[m][p].nz(): j = at[min(p, n), max(p, n)]; Af[i][j] = Af[i][j]+(Av[m][p] if p < n else -Av[m][p])
                    if p != m and Av[n][p].nz(): j = at[min(p, m), max(p, m)]; Af[i][j] = Af[i][j]+(Av[n][p] if m < p else -Av[n][p])
                T = [[R(m, n, a, b) for b in rg] for a in rg]; T2 = mm(mm([list(z) for z in gi], T), gi)
                for j, (p, s_) in enumerate(ap): Qf[i][j] = T2[p][s_]*fmpq(2)
            Af2 = mm(Af, Af); W['f'] = dict(n=6, A2=trA2*fmpq(2), A4=trp(Af2, Af2), A2Q=trp(Af2, Qf), Q2=trp(Qf, Qf), DA2=DA2*fmpq(2), fAO=fAO*fmpq(2), FF=OO*fmpq(2))
        # chat_GB pieces (d-3 coefficient at d=3): -4 e^2 + 8 N a_i e_jk R_0kij, e_ij = R_0i0j (Euclidean frame components), k = N e_0
        e_ = [[R(0, i, 0, j)*iN2 for j in rg] for i in rg]; eu = [[sm(gh[i][a]*gh[j][b]*e_[a][b] for a in range(1, 4) for b in range(1, 4) if gh[i][a].nz() and gh[j][b].nz()) for j in rg] for i in rg]
        e2 = sm(eu[i][j]*e_[i][j] for i in range(1, 4) for j in range(1, 4)); au = [sm(gh[i][b]*ga(b) for b in range(1, 4) if gh[i][b].nz()) for i in rg]
        Rk = lambda l, i, j: R(0, l, i, j)-ga(i)*N2*e_[l][j]+ga(j)*N2*e_[l][i]
        out['e2'] = sq*e2; out['GBtw'] = sq*(e2*fmpq(-4)+sm(au[i]*eu[j][l]*Rk(l, i, j) for i in range(1, 4) if au[i].nz() for j in range(1, 4) for l in range(1, 4))*fmpq(8))
        for nm, w in W.items():
            n = w['n']; A4, A2_, A2Q = w['A4'], w['A2'], N2*w['A2Q']; DAo = N2*w['DA2']; fAOo = N4*w['fAO']; f4 = f2o*f2o
            # P' = P+R3/6 = A^2+N^2Q+f^2/24
            trPA2 = A4+A2Q+f2o*A2_*fmpq(1, 24); trP = A2_+f2o*fmpq(n, 24); trP2 = A4+N4*w['Q2']+f4*fmpq(n, 576)+A2Q*fmpq(2)+f2o*A2_*fmpq(1, 12)
            b1 = trPA2*fmpq(-2)+DAo*fmpq(1, 3)+(fAOo-f2o*A2_)*fmpq(1, 3)-f2o*trP*fmpq(1, 12); b1 = sqo*b1-fbr*fmpq(n, 360)
            b2 = sqo*(A4*fmpq(2, 3)+f2o*A2_*fmpq(1, 6)+f4*fmpq(7*n, 1440))
            out['X_'+nm] = b1*fmpq(-1, 2)-b2
            if want_b0:
                # F_ij^2 = (Om_ij - f_ij A)^2
                FF = N4*w['FF']-fAOo*fmpq(2)+f2o*A2_; b0 = sqo*(trP2*fmpq(1, 2)+FF*fmpq(1, 12)+geom*fmpq(n, 180)); out['b_'+nm] = b0+b1*fmpq(1, 2)+b2*fmpq(3, 4)
        res.append(out)
    return res
def Oh2(Oh, i, j): return Oh[i, j] if i < j else [[-z for z in row] for row in Oh[j, i]]
def detS(g):
    n = len(g)
    if n == 1: return g[0][0]
    A = [row[:] for row in g]; D = ONE
    for i in range(n):
        D = D*A[i][i]; p = A[i][i].inv()
        for j in range(i+1, n):
            if A[j][i].nz(): f = A[j][i]*p; A[j] = [u-f*w for u, w in zip(A[j], A[i])]
    return D
class AFun:
    def __init__(s, a, nodes):           # a: dict i-> expr (i=1..3)
        X = [None, r, x, None]; s.v = {}; s.d = {}; s.d2 = {}
        for i, e in a.items():
            s.v[i] = ser(e, nodes)
            for b in (1, 2):
                eb = sp.diff(e, X[b])
                if eb != 0: s.d[i, b] = ser(eb, nodes)
                for c in (1, 2):
                    ec = sp.diff(eb, X[c])
                    if ec != 0: s.d2[i, b, c] = ser(ec, nodes)
    def __call__(s, k): return (lambda i: s.v[i][k] if i in s.v else ZERO), (lambda i, b: s.d[i, b][k] if (i, b) in s.d else ZERO)
    def dd(s, k, i, b, c): return s.d2[i, b, c][k] if (i, b, c) in s.d2 else ZERO           # d_c d_b a_i
def average(vals, nodes, deg=None):
    """vals: list of S at nodes x_k^2 distinct; even polynomial in x -> (1/2) int_-1^1 dx"""
    xs = [fmpq(n.numerator, n.denominator)**2 for n in nodes]; m = len(xs); w = []
    # weights: integrate Lagrange basis in y=x^2:  int_0^1 dx L_k(x^2)
    for k in range(m):
        p = [fmpq(1)]
        for j in range(m):
            if j == k: continue
            nr = [Z]*(len(p)+1)
            for i, c in enumerate(p): nr[i+1] = nr[i+1]+c/(xs[k]-xs[j]); nr[i] = nr[i]-c*xs[j]/(xs[k]-xs[j])
            p = nr
        w.append(sum((c/(2*i+1) for i, c in enumerate(p)), Z))
    return sm(v*wk for v, wk in zip(vals, w))
def metrics(kind, A2, B2):
    """returns 4-metric, optical 3-metric, a ; tide amplitude q; A2,B2 monopole functions (already with their q^2 normalisation)"""
    if kind == 'B':
        a = q*r**3*x*(1-x**2); N2 = trunc(f0*(1+2*q**2*A2)); iN2 = trunc(finv*(1-2*q**2*A2)); grr = trunc(finv*(1+2*q**2*B2)); gx = r**2; gp = r**2*(1-x**2)
        G4 = {(0,0): N2, (0,3): trunc(N2*a), (3,3): trunc(gp+N2*a**2), (1,1): grr, (2,2): gx/(1-x**2)}
        G3 = {(0,0): trunc(grr*iN2), (1,1): trunc(gx*iN2)/(1-x**2), (2,2): trunc(gp*iN2)}; return G4, G3, {3: a}
    Y = 3*x**2-1; A = q*r**2*f0/2*Y+q**2*A2; B = -q*r**2*f0/2*Y+q**2*B2; C = -q*(r**2-2*M**2)/2*Y; ex = lambda z: trunc(1+2*z+2*z**2)
    N2 = trunc(f0*ex(A)); iN2 = trunc(finv*ex(-A)); grr = trunc(finv*ex(B)); s = trunc(r**2*ex(C))
    return {(0,0): N2, (1,1): grr, (2,2): s/(1-x**2), (3,3): sp.expand(s*(1-x**2))}, {(0,0): trunc(grr*iN2), (1,1): trunc(s*iN2)/(1-x**2), (2,2): sp.expand(trunc(s*iN2)*(1-x**2))}, {}
def solve_monopole(kind, nodes):
    """A2=sum a_k M^k r^(4-k), B2 likewise (k<=3), from the averaged second-order vacuum equations"""
    def ric(A2, B2):
        G4, G3, a = metrics(kind, A2, B2); g4 = Geo(G4, [None, r, x, None], nodes); o = []
        for k in range(len(nodes)):
            g, gi, Gu, R, d, dd = g4.at(k); Rc = lambda a, b: sm(gi[m][e]*R(e, a, m, b) for m in range(4) for e in range(4) if gi[m][e].nz())
            xk = fmpq(nodes[k].numerator, nodes[k].denominator); o.append((Rc(0, 0), Rc(1, 1), Rc(2, 2)*(1-xk*xk)+Rc(3, 3)*(1/(1-xk*xk)), Rc(0, 3)))
        assert all(z.c[POS[m, 1]] == 0 for t in o for z in t for m in range(KM+1)), 'first order not on shell'
        return [[average([t[i] for t in o], nodes).c[POS[m, 2]] for i in range(3)] for m in range(KM+1)]
    src = ric(sp.Integer(0), sp.Integer(0)); sol = [[Z]*4, [Z]*4]; basis = {}
    for k in range(KM+1):
        for w in (0, 1):
            t = ric(*((M**k*r**(4-k), sp.Integer(0)) if w == 0 else (sp.Integer(0), M**k*r**(4-k)))); basis[k, w] = [[u-v for u, v in zip(p, s)] for p, s in zip(t, src)]
    for m in range(KM+1):      # order by order in M
        rhs = [-src[m][i]-sum((sol[w][k]*basis[k, w][m][i] for k in range(m) for w in (0, 1)), Z) for i in range(3)]
        a, b = basis[m, 0][m], basis[m, 1][m]; ok = False
        for i, j in ((0, 1), (0, 2), (1, 2)):
            D = a[i]*b[j]-a[j]*b[i]
            if D != 0: sol[0][m] = (rhs[i]*b[j]-rhs[j]*b[i])/D; sol[1][m] = (a[i]*rhs[j]-a[j]*rhs[i])/D; ok = True; break
        assert ok and all(a[i]*sol[0][m]+b[i]*sol[1][m] == rhs[i] for i in range(3)), ('redundant equation violated', m)
    Q_ = lambda z: sp.Rational(int(z.p), int(z.q)); return tuple(sum(Q_(sol[w][k])*M**k*r**(4-k) for k in range(KM+1)) for w in (0, 1))
AL = {'Weyl fermion': sp.Rational(7, 720), '2-form': sp.Rational(91, 180), 'scalar': sp.Rational(1, 180), 'photon': -sp.Rational(13, 180), 'graviton': sp.Rational(212, 180), 'h_mn only': sp.Rational(19, 18), 'one vector': -sp.Rational(11, 180)}
def run(kind, nn=8, want_b0=True):
    nodes = [Fr(j, nn+1) for j in range(1, nn+1)]; A2, B2 = solve_monopole(kind, nodes[:6]); print(kind, 'monopole: A2 =', sp.factor(A2), ' B2 =', sp.factor(B2))
    G4, G3, a = metrics(kind, A2, B2); X = [None, r, x, None]; L = local(Geo(G4, X, nodes), Geo(G3, X[1:], nodes), AFun(a, nodes), nodes, want_b0=want_b0)
    assert all(not o['f2chk'].nz() for o in L), 'f^2 (3D optical) = N^4 f^2'
    av = lambda nm: average([o[nm] for o in L], nodes); assert not av('boxchk').nz(), 'Box U = N^2 f^2/4 (angular average)'; norm = av('Riem2').c[POS[0, 2]]/8; qv = lambda z: sp.Rational(int(z.p), int(z.q))
    # everything printed below is per unit of the EUCLIDEAN invariant T^2 (Riem^2 = 8 T^2 at M^0).  Electric tide: T^2 = E^2.  Magnetic tide: T^2 = -B^2, so numbers per B^2 have the opposite sign (assemble.py)
    c = lambda nm: [qv(av(nm).c[POS[m, 2]]/norm) for m in range(4)]
    print('  T^2 normalisation:', qv(norm)); D = {}
    for nm in ('Riem2', 'UR2', 'v2', 'vbox', 'box2'): D[nm] = c(nm); print('  <sqrt(g) %-5s> at M^0..M^3 (per T^2):' % nm, D[nm])
    print('  <sqrt(g) e_ij^2> =', c('e2'), '  evanescent Gauss-Bonnet, part without spatial Weyl^2: chat =', c('GBtw')[3], ' (add <W^2> = -64/5 for E, 0 for B)')
    fields = {'scalar': [('s', 1)], 'Weyl fermion': [('sp', -sp.Rational(1, 2))], 'photon': [('v', 1), ('s', -2)], 'graviton': [('h', 1), ('v', -2)], '2-form': [('f', 1), ('v', -2), ('s', 3)], 'h_mn only': [('h', 1)], 'one vector': [('v', 1)]}; nfs = {'scalar': 1, 'Weyl fermion': -2, 'photon': 2, 'graviton': 2, '2-form': 1, 'h_mn only': 10, 'one vector': 4}; out = {}      # the last two: the graviton is h_mn - 2 vectors
    for fn, l in fields.items():
        Xs = sum(w*c('X_'+b)[3] for b, w in l); T = -AL[fn]*D['UR2'][3]+sp.Rational(nfs[fn], 180)*(-3*D['box2'][3]+4*D['vbox'][3]-2*D['v2'][3]); out[fn] = (T, Xs)
        msg = ''
        if want_b0: msg = '   sum rule b0+b1/2+3b2/4 at M^3 (must be 0): %s ; lower orders %s vs alpha Riem^2 %s' % (sum(w*c('b_'+b)[3] for b, w in l), [sum(w*c('b_'+b)[m] for b, w in l) for m in range(3)], [AL[fn]*D['Riem2'][m] for m in range(3)])
        print('  %-12s T = %-10s X = %-10s T+X = %-10s' % (fn, T, Xs, T+Xs), msg, flush=True)
    vals, nd = maxwell_optical(kind, D); fb = [o['fbr'] for o in L]; XO = average([v+w*fmpq(2, 720) for v, w in zip(vals, fb)], nd); XO = qv(XO.c[POS[3, 2]]/norm)
    c_, a_, e_ = sp.Rational(1, 10), sp.Rational(31, 180), -sp.Rational(1, 10); TO = -(c_-a_)*D['UR2'][3]-a_*(4*D['vbox'][3]-2*D['v2'][3])+e_*(-3*D['box2'][3]+6*D['vbox'][3]-3*D['v2'][3])
    print('  photon through conformal invariance (Maxwell on the optical 4-metric): T^O = %s  X^O = %s  sum = %s  (must equal T+X above)' % (TO, XO, TO+XO))
    return out
def maxwell_optical(kind, D, nn=8):
    """photon through conformal invariance: Maxwell on ghat=(dtau+a)^2+h/N^2 (unit-norm Killing vector); operators Delta_1=-Box+Ric, Delta_0=-Box.
    X^O from the general b1,b2 with P=A^2+Q, Q_vector=-Ric(ghat), Q_scalar=0; T^O = conformal anomaly action (c,a,e)=(1/10,31/180,-1/10)"""
    nodes = [Fr(j, nn+1) for j in range(1, nn+1)]; A2, B2 = solve_monopole(kind, nodes[:6]); G4, G3, a = metrics(kind, A2, B2); X = [None, r, x, None]
    O4 = {(0,0): sp.Integer(1)}
    for i in (1, 2, 3):
        if i in a: O4[0, i] = a[i]
        for j in range(i, 4):
            e = G3.get((i-1, j-1), 0)+a.get(i, 0)*a.get(j, 0)
            if e != 0: O4[i, j] = e
    g4o, g3o, af = Geo(O4, X, nodes), Geo(G3, X[1:], nodes), AFun(a, nodes); vals = []; norm = []
    for k in range(nn):
        g, gi, Gu, R, d, dd = g4o.at(k); rg = range(4); h, hi, Hu, R3, _, _ = g3o.at(k); r3 = range(3); sq = detS(g)
        # sqrt(det ghat) = sqrt(h_rr) r^2/N^2...: use det of the 3-metric; value at M=q=0 is 1 at r=1
        sq = sq.sqrt1(); Ru = [[[[sm(gi[m][e]*R(e, n, p, b) for e in rg if gi[m][e].nz()) for b in rg] for p in rg] for n in rg] for m in rg]; Ric = [[sm(Ru[m][p][m][b] for m in rg) for b in rg] for p in rg]
        Av = [[-Gu[n][m][0] for n in rg] for m in rg]; Om = lambda p, b: [[-Ru[n][m][p][b] for n in rg] for m in rg]; A_2 = mm(Av, Av); Omk = [Om(p, 0) for p in rg]; ga, gb = af(k)
        DA2 = sm(gi[p][b]*trp(Omk[p], Omk[b]) for p in rg for b in rg if gi[p][b].nz()); fd = [[(gb(j, i)-gb(i, j)) if i and j else ZERO for j in rg] for i in rg]
        gh = [[(hi[i-1][j-1] if i and j else ZERO) for j in rg] for i in rg]; fu = [[sm(gh[i][p]*gh[j][b]*fd[p][b] for p in range(1, 4) for b in range(1, 4) if gh[i][p].nz() and gh[j][b].nz()) for j in rg] for i in rg]
        f2 = sm(fu[i][j]*fd[i][j] for i in rg for j in rg); fAO = ZERO
        for i in range(1, 4):
            for j in range(1, 4):
                if i != j and fu[i][j].nz(): o = Om(i, j); fAO = fAO+fu[i][j]*trp(Av, [[o[m][n]-ga(j)*Omk[i][m][n]+ga(i)*Omk[j][m][n] for n in rg] for m in rg])
        Rc3 = [[sm(hi[p][b]*R3(p, i, b, j) for p in r3 for b in r3 if hi[p][b].nz()) for j in r3] for i in r3]; R3s = sm(hi[i][j]*Rc3[i][j] for i in r3 for j in r3)
        Qv = [[-sm(Ric[m][p]*gi[p][n] for p in rg if gi[p][n].nz()) for n in rg] for m in rg]          # covectors: (Q psi)_m = -R_m^n psi_n
        A4 = trp(A_2, A_2); tA2 = tr(A_2); tA2P = A4+trp(A_2, Qv)+tA2*R3s*fmpq(1, 6); trP = tA2+tr(Qv)+R3s*fmpq(4, 6)
        b1 = tA2P*fmpq(-2)+DA2*fmpq(1, 3)+(fAO-f2*tA2)*fmpq(1, 3)-f2*trP*fmpq(1, 12)-fmpq(2)*(-f2*R3s*fmpq(1, 72)); b2 = A4*fmpq(2, 3)+f2*tA2*fmpq(1, 6)+f2*f2*fmpq(7*2, 1440)
        vals.append(sq*(b1*fmpq(-1, 2)-b2))
    return vals, nodes
if __name__ == '__main__':
    for kd in (sys.argv[1:] or ['E', 'B']): run(kd)
