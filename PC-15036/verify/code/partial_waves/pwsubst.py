"""The solutions of the strict D=4 calculation inserted into the field equations, written with separate code.   usage: pwsubst.py E|B [J] [ranks, e.g. 012] [delta, e.g. 1/7]
From pwrun.py (delta) and pwlog.py (exact background, powers of ln r) only the radial coefficients and the definition of the tensor harmonics (coefs) are taken.  The field phi, v_m or h_mn exp(t) (xi = 1) is rebuilt
in real Cartesian components t, x, y, z and inserted into  box phi,  box v_m,  box h_mn + 2 R_manb h^ab.  The metric (the formulas printed in solution.md, Sec. 7), the Christoffel symbols, the Riemann tensor and the
covariant derivatives are written here from scratch, as truncated series in M and T, in double precision.
 without delta: exact background; for J <= 3 also the solutions that are singular at r = 0 ;
 with delta: regulated background, M^a T^b -> M^a T^b r^(-2 delta (al a + be b)) with (al, be) = REGAB as in pwreg.py ; the covector operator is then  box v_m - R_m^k v_k ;
 orders M^a T^0 and M^a T^1 (a <= 3): all components at random points in space, magnetic quantum numbers m = 0, 1 ;
 order M^a T^2: only the average over the orientation of the tide enters the loop, so the equation is summed over all m and projected on the harmonics with total angular momentum J.
Each line gives the largest residual divided by the largest single contribution at the same order; 'control' is the same number if the curvature term (tensor) or an M^3 T term of g_tt (other fields) is changed."""
import sys, itertools, math, numpy as np, sympy as sp
import pwrun as W, pwlog as LG
from flint import arb, fmpq, ctx
A_, B_ = 3, 2; ORD = [(a, b) for b in range(B_+1) for a in range(A_+1)]
x, y, z, r, M, T = sp.symbols('x y z r M T'); X = (x, y, z)
def D(e, i): return sp.diff(e, X[i])+X[i]/r*sp.diff(e, r)
DEL, REG = 0., (1, 0)
def metric(tide, drop=False):
    """coefficients of M^a T^b of g_mn in Cartesian coordinates ; tide E: E_ij E_ij = 3/2 T^2, B: b = i T"""
    u = M/r; f = 1-2*u; fi = sum((2*u)**n for n in range(A_+1)); s = sp.Rational
    if tide == 'E':
        Q = T*(z**2-(x**2+y**2)/2); t2 = s(3, 2)*T**2*r**4; p = (1-2*u-4*u**2+8*u**3)/15; q = (-3+2*u+12*u**2-8*u**3)/15
        gtt = -f*(1+f*Q+t2*p); grr = fi*(1-f*Q+t2*q); k = 1-(1-2*u**2)*Q; gtp = 0
    else:
        b = sp.I*T; gtt = -f*(1-b**2*r**4*(s(1, 10)-4*u/15)); grr = fi*(1+b**2*r**4/30); k = 1; gtp = b*f*z        # g_t,phi = b f r^3 sin^2 cos = (b f z) rho^2
    if drop: gtt = gtt-drop*M**3*T/r*(z**2-(x**2+y**2)/2 if tide == 'E' else x*z)
    g = sp.zeros(4, 4); g[0, 0] = gtt; g[0, 1] = g[1, 0] = -gtp*y; g[0, 2] = g[2, 0] = gtp*x
    for i in range(3):
        for j in range(3): g[i+1, j+1] = (k if i == j else 0)+(grr-k)*X[i]*X[j]/r**2
    P = {(i, j): sp.Poly(sp.expand(g[i, j]), M, T) for i in range(4) for j in range(i, 4)}; return {o: {ij: p.coeff_monomial(M**o[0]*T**o[1])*(r**(-2*DEL*(REG[0]*o[0]+REG[1]*o[1])) if DEL and REG[0]*o[0]+REG[1]*o[1] else 1) for ij, p in P.items()} for o in ORD}
def numeric(ex, pts):
    """values, first and second derivatives (index 0 = time) at the points"""
    v = [pts[:, 0], pts[:, 1], pts[:, 2], np.sqrt((pts**2).sum(1))]; n = len(pts); ev = lambda e: np.broadcast_to(np.asarray(sp.lambdify((x, y, z, r), e, 'numpy')(*v), dtype=complex), (n,)) if e != 0 else np.zeros(n, complex)
    G, dG, ddG = {}, {}, {}
    for o, c in ex.items():
        g0, g1, g2 = np.zeros((n, 4, 4), complex), np.zeros((n, 4, 4, 4), complex), np.zeros((n, 4, 4, 4, 4), complex)
        for (i, j), e in c.items():
            if e == 0: continue
            de = [D(e, k) for k in range(3)]; g0[:, i, j] = g0[:, j, i] = ev(e)
            for k in range(3):
                g1[:, k+1, i, j] = g1[:, k+1, j, i] = ev(de[k])
                for l in range(k, 3): w = ev(D(de[k], l)); g2[:, k+1, l+1, i, j] = g2[:, k+1, l+1, j, i] = g2[:, l+1, k+1, i, j] = g2[:, l+1, k+1, j, i] = w
        G[o], dG[o], ddG[o] = g0, g1, g2
    return G, dG, ddG
def mul(expr, P, Q, orders=None):
    R = {}
    for o, u in P.items():
        for q, v in Q.items():
            k = (o[0]+q[0], o[1]+q[1])
            if k[0] <= A_ and k[1] <= B_ and (orders is None or k in orders): R[k] = R.get(k, 0)+np.einsum(expr, u, v)
    return R
add = lambda P, Q, s=1: {k: P.get(k, 0)+s*Q.get(k, 0) for k in set(P) | set(Q)}
perm = lambda P, e: {k: np.einsum(e, v) for k, v in P.items()}
class Geometry:
    def __init__(self, ex, pts):
        self.g, dg, ddg = numeric(ex, pts); n = len(pts); eta = {(0, 0): np.broadcast_to(np.diag([-1, 1, 1, 1]).astype(complex), (n, 4, 4))}; h = {k: v for k, v in self.g.items() if k != (0, 0)}; assert abs(self.g[0, 0]-eta[0, 0]).max() < 1e-14
        gi = eta
        for _ in range(A_+B_): gi = add(eta, mul('nij,njk->nik', mul('nij,njk->nik', eta, h), gi), -1)
        self.gi = gi; low = {k: (np.einsum('nmkl->nkml', v)+np.einsum('nlkm->nkml', v)-v)/2 for k, v in dg.items()}                                        # low[k,m,l] = (d_m g_kl + d_l g_km - d_k g_ml)/2
        dlow = {k: (np.einsum('npmkl->npkml', v)+np.einsum('nplkm->npkml', v)-v)/2 for k, v in ddg.items()}; dgi = {k: -v for k, v in mul('nik,npkj->npij', gi, mul('npkl,nlj->npkj', dg, gi)).items()}
        self.G = G = mul('nak,nkml->naml', gi, low); self.dG = dG = add(mul('npak,nkml->npaml', dgi, low), mul('nak,npkml->npaml', gi, dlow))              # G[a,m,l] = Gamma^a_ml ; dG[p,a,m,l]
        GG = mul('naml,nlks->namks', G, G); R = add(add(perm(dG, 'nmaks->nasmk'), perm(dG, 'nkams->nasmk'), -1), add(perm(GG, 'namks->nasmk'), perm(GG, 'nakms->nasmk'), -1))      # R^a_s m k
        self.Ric = perm(R, 'nasak->nsk'); Rl = mul('nma,nasbk->nmsbk', self.g, R); self.Rup = mul('nmabl,nlk->nmabk', mul('nmsbk,nsa->nmabk', Rl, gi), gi)       # R_m^a_b^k
    def box(self, rank, h, dh, ddh, orders, curv=True):
        E = self.box_(rank, h, dh, ddh, orders, curv); return add(E, mul('nmk,nk->nm', mul('nms,nsk->nmk', self.Ric, self.gi), h, orders), -1) if rank == 1 and DEL else E
    def box_(self, rank, h, dh, ddh, orders, curv):
        """g^ab nabla_a nabla_b of a field with lower indices, + 2 R_m^a_n^b h_ab for the tensor"""
        G, gi = self.G, self.gi; tr = perm(mul('nab,nlab->nl', gi, G), 'nl->nl')
        if rank == 0: return add(mul('nab,nab->n', gi, ddh, orders), mul('nl,nl->n', tr, dh, orders), -1)
        if rank == 1:
            Xd = add(dh, mul('nlbm,nl->nbm', G, h), -1)                                                  # X[b,m] = nabla_b v_m
            dX = add(ddh, add(mul('nalbm,nl->nabm', self.dG, h), mul('nlbm,nal->nabm', G, dh)), -1)        # d_a X[b,m]
            Y = add(dX, add(mul('nlab,nlm->nabm', G, Xd), mul('nlam,nbl->nabm', G, Xd)), -1); return mul('nab,nabm->nm', gi, Y, orders)
        Xd = add(dh, add(mul('nlbm,nlk->nbmk', G, h), mul('nlbk,nml->nbmk', G, h)), -1)
        dX = add(ddh, add(add(mul('nalbm,nlk->nabmk', self.dG, h), mul('nlbm,nalk->nabmk', G, dh)), add(mul('nalbk,nml->nabmk', self.dG, h), mul('nlbk,naml->nabmk', G, dh))), -1)
        Y = add(dX, add(mul('nlab,nlmk->nabmk', G, Xd), add(mul('nlam,nblk->nabmk', G, Xd), mul('nlak,nbml->nabmk', G, Xd))), -1); R = mul('nab,nabmk->nmk', gi, Y, orders)
        return add(R, mul('nmabk,nak->nmb', self.Rup, h, orders), 2) if curv else R
_S = {}
def solid(L, m, pts):
    """r^L Y_Lm (Condon-Shortley phase) and its Cartesian derivatives"""
    if (L, m) not in _S:
        k = abs(m); P = sum((-1)**i*sp.binomial(L, i)*sp.binomial(2*L-2*i, L)*sp.ff(L-2*i, k)*(x**2+y**2+z**2)**i*z**(L-2*i-k) for i in range((L-k)//2+1))/2**L
        e = sp.expand(P*((x+sp.I*y) if m >= 0 else (x-sp.I*y))**k)*(-1)**(k if m >= 0 else 0); N = math.sqrt((2*L+1)/(4*math.pi)*math.factorial(L-k)/math.factorial(L+k)); d1 = [sp.diff(e, a) for a in X]
        _S[L, m] = (N, [sp.lambdify(X, q, 'numpy') for q in [e]+d1+[sp.diff(d1[a], X[b]) for a in range(3) for b in range(a, 3)]])
    N, F = _S[L, m]; n = len(pts); v = [N*np.broadcast_to(np.asarray(q(*pts.T), dtype=complex), (n,)) for q in F]; H = np.zeros((n, 3, 3), complex); c = 4
    for a in range(3):
        for b in range(a, 3): H[:, a, b] = H[:, b, a] = v[c]; c += 1
    return v[0], np.stack(v[1:4], 1), H
JAC = np.array([[1, 0, 0, 0], [0, 1, 1j, 0], [0, 1, -1j, 0], [0, 0, 0, 1]])                                 # d(t,p,m,z)/d(t,x,y,z), p = x+iy, m = x-iy
def harmonic(rank, J, m, ch):
    """list of (L, m_L, constant tensor in Cartesian components)"""
    out = {}
    for c, (L, mL, co) in W.coefs(rank, J, m, ch).items():
        co = float(co.mid())
        if co == 0 or abs(mL) > L: continue
        t = out.setdefault((L, mL), np.zeros((4,)*rank, complex))
        if rank == 0: t[()] += co
        elif rank == 1: t += co*JAC[c[0]]
        else: t += co*(np.outer(JAC[c[0]], JAC[c[1]])+(np.outer(JAC[c[1]], JAC[c[0]]) if c[0] != c[1] else 0))
    return out
def build(rank, J, m, chans, coef, exps, pts):
    """sum over channels of f_i(r) * harmonic_i with f_i = sum_{l,p} coef[l][p][i] r^exps[p] (ln r)^l ; value, first, second derivatives, time dependence exp(t)"""
    n = len(pts); R = np.sqrt((pts**2).sum(1)); idx = 'ABC'[:rank]; sh = (4,)*rank; h, d1, d2 = np.zeros((n,)+sh, complex), np.zeros((n, 4)+sh, complex), np.zeros((n, 4, 4)+sh, complex); nh = pts/R[:, None]
    for i, ch in enumerate(chans):
        L0 = ch[1]; e = exps-L0; g0 = g1 = g2 = 0; lg = np.log(R)[:, None]; rp = R[:, None]**e[None, :]; pw = lambda l: lg**l if l >= 0 else 0*lg
        for l in range(len(coef)):
            c = coef[l][:, i][None, :]*rp; g0 = g0+(c*pw(l)).sum(1); g1 = g1+(c*(e*pw(l)+l*pw(l-1))).sum(1)/R; g2 = g2+(c*(e*(e-1)*pw(l)+l*(2*e-1)*pw(l-1)+l*(l-1)*pw(l-2))).sum(1)/R**2
        for (L, mL), t in harmonic(rank, J, m, ch).items():
            assert L == L0; s, ds, dds = solid(L, mL, pts); v = g0*s; v1 = g1[:, None]*nh*s[:, None]+g0[:, None]*ds; q = np.einsum('na,nb->nab', nh, ds)
            v2 = np.einsum('n,nab->nab', g2-g1/R, np.einsum('na,nb->nab', nh, nh))*s[:, None, None]+(g1/R*s)[:, None, None]*np.eye(3)+g1[:, None, None]*(q+q.transpose(0, 2, 1))+g0[:, None, None]*dds
            h += np.multiply.outer(v, t); D1 = np.concatenate([v[:, None], v1], 1); d1 += np.multiply.outer(D1, t); D2 = np.zeros((n, 4, 4), complex); D2[:, 0, 0] = v; D2[:, 0, 1:] = D2[:, 1:, 0] = v1; D2[:, 1:, 1:] = v2; d2 += np.multiply.outer(D2, t)
    return h, d1, d2
def cgr(J, m, j):
    """dependence of the order T on m (Wigner-Eckart); pwrun.py uses m = 1, or 0 if one of the two angular momenta is 0"""
    m0 = 1 if min(J, j) else 0; return float(W.cg(J, m, 2, 0, j, m).mid())/float(W.cg(J, m0, 2, 0, j, m0).mid())
def run(tide, J, rank, withK, dl=None, R0=1.3, pmax=44):
    global DEL, REG
    ctx.prec = 500; bg = W.Background(tide, arb(0) if dl is None else arb(dl), J+8); ops = W.Ops(bg, rank, 1 if rank == 1 and dl is not None else 0); DEL, REG = float(dl.p)/float(dl.q) if dl is not None else 0., W.REGAB; rng = np.random.default_rng(1); v = rng.normal(size=(4, 3)); pts = R0*v/np.sqrt((v**2).sum(1))[:, None]*np.array([1, .8, 1.1, 1.25])[:, None]
    ex = metric(tide); geo = Geometry(ex, pts); wrong = Geometry(metric(tide, 1), pts) if rank < 2 else None; ric = max(abs(geo.Ric[o]).max() for o in ORD if o[1] < 2)
    c, w = np.polynomial.legendre.leggauss(J+8); grid = R0*np.stack([np.sqrt(1-c*c), 0*c, c], 1); geg = Geometry(ex, grid); worst = 0
    for par in (1, -1):
        tp = 1 if tide == 'E' else -1; S = LG.solve_log(ops, J, par, pmax, tp, withK, 2) if dl is None else W.solve(ops, J, par, arb(dl), pmax, tp)
        if S is None: continue
        if dl is not None: S['s0'] = [W.basis(rank, J)[i][1] for i in S['st']]; S['Lrow'] = {t: range(v[0][0].nrows()) for t, v in S['sol'].items()}; S['sol'] = {t: [[[c] for c in cs] for cs in v] for t, v in S['sol'].items()}
        ch0 = W.basis(rank, J); st = [ch0[i] for i in S['st']]; ns = len(S['s0']); res = {}; ctl = 0
        def arr(t, a, q):
            cs = S['sol'][t][a]; nl = max([len(c) for c in cs]+[1]); return np.array([[[float(c[l][i, q].mid()) if l < len(c) else 0. for i in range(len(S['Lrow'][t]))] for c in cs] for l in range(nl)])
        def plus(L):
            n = max(len(u) for u in L); return sum(np.concatenate([u, np.zeros((n-len(u),)+u.shape[1:])]) for u in L)
        for q in range(ns):
            Lq = S['s0'][q]; ex_ = lambda a, b: np.array([Lq-a+2*b+p-2*DEL*(REG[0]*a+REG[1]*b) for p in range(pmax+1)], float)
            def fields(m, P):
                F = {(a, 0): build(rank, J, m, st, arr((0, J), a, q), ex_(a, 0), P) for a in range(A_+1)}
                for a in range(A_+1):
                    for j in S['J1s']:
                        if abs(m) > j: continue
                        s = cgr(J, m, j); t = build(rank, j, m, [W.basis(rank, j)[i] for i in S['idx'][j]], s*arr((1, j), a, q), ex_(a, 1), P); F[a, 1] = tuple(u+v for u, v in zip(F[a, 1], t)) if (a, 1) in F else t
                    if (a, 1) not in F: F[a, 1] = tuple(0*u for u in F[a, 0])
                return [{o: f[k] for o, f in F.items()} for k in range(3)]
            O1 = [o for o in ORD if o[1] < 2]
            for m in range(min(J, 1)+1):
                h, d1, d2 = fields(m, pts); E = geo.box(rank, h, d1, d2, O1); size = {o: max(abs(d2[o]).max(), abs(h[o]).max()) for o in O1}
                for o in O1:
                    if size[o] == 0: res[o] = max(res.get(o, 0), abs(E[o]).max()/size[0, 0]); continue        # no contribution of this order
                    res[o] = max(res.get(o, 0), abs(E[o]).max()/size[o])
                bad = geo.box(rank, h, d1, d2, O1, False) if rank == 2 else wrong.box(rank, h, d1, d2, O1); ctl = max(ctl, abs(bad[3, 1]).max()/max(size[3, 1], size[0, 0]*1e-3))
            # order T^2: sum over m, projection on the harmonics of J
            c2 = [plus([arr((2, j), a, q) for j in list(S['J1s'])+[-1]]) for a in range(A_+1)]; tot = np.zeros((A_+1, len(st)), complex); mag = np.zeros((A_+1, len(st))); sc = 0; O2 = [(a, 2) for a in range(A_+1)]
            for m in range(-J, J+1):
                h, d1, d2 = fields(m, grid); sc += abs(h[0, 0]).max()
                for a in range(A_+1): h[a, 2], d1[a, 2], d2[a, 2] = build(rank, J, m, st, c2[a]/(2*J+1), ex_(a, 2), grid)
                E = geg.box(rank, h, d1, d2, O2)
                for i, cc in enumerate(st):
                    one = np.ones((1, 1, 1)); Yh = build(rank, J, m, [cc], one, np.zeros(1), grid)[0].conj()
                    for a in range(A_+1): ax = tuple(range(1, rank+1)); f = (Yh*E[a, 2]).sum(ax)*w*2*np.pi; tot[a, i] += f.sum(); mag[a, i] += abs(((Yh*d2[a, 2][:, 0, 0]).sum(ax)*w*2*np.pi).sum())
            for a in range(A_+1): res[a, 2] = max(res.get((a, 2), 0), abs(tot[a]).max()/max(mag[a].max(), 1e-3*sc))      # second entry: for the case that the order M^a T^2 vanishes
        print('tide %s, rank %d, J=%d, parity %+d, %d solutions:  largest relative residual at M^a T^b  %s   control (M^3 T) %.1e' % (tide, rank, J, par, ns, '  '.join('T^%d: %s' % (b, ' '.join('%.0e' % res[a, b] if (a, b) in res else '-' for a in range(A_+1))) for b in range(B_+1)), ctl), flush=True); worst = max(worst, max(res.values())); assert ctl > 1e5*max(res.values())
    print('   largest component of the Ricci tensor at orders T^0, T^1: %.0e%s' % (ric, ' (regulated background, delta = %s, REGAB = %s)' % (dl, REG) if dl is not None else ' (exact background)')); return worst
if __name__ == '__main__':
    tide = sys.argv[1]; J = int(sys.argv[2]) if len(sys.argv) > 2 else 6; dl = fmpq(*[int(q) for q in sys.argv[4].split('/')]) if len(sys.argv) > 4 else None; w = max(run(tide, J, int(k), J <= 3, dl) for k in (sys.argv[3] if len(sys.argv) > 3 else '012')); print('largest residual %.1e' % w); assert w < 1e-8; print('substitution: ok')
