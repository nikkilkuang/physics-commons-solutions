"""Partial-wave operators in D=4 on Schwarzschild + static l=2 tide (all orders M^a T^b, a<=3, b<=2).
Operators -box (scalar), -box + rho Ric (covector), -box - 2 Riem (symmetric tensor), covariant components in Cartesian-like coordinates x_i = r n_i, written with
x^p = x+iy, x^m = x-iy, z ; index order (t,p,m,z) ; fields ~ exp(xi t) (Lorentzian metric, imaginary frequency).  Everything is real in the plane phi=0
(magnetic tide: T -> i T', i.e. orders T'^2 = -T^2).
Regulator: every M in the metric functions is replaced by m r^(-2 dl).  Environment variable REGAB="al,be" (default 1,0): M -> m r^(-2 al dl) and T -> T r^(-2 be dl), a second regulator for tests at r -> infinity.
Output: matrix elements v[(a,b)][k][j]  (k = number of time derivatives, j = power of kappa = N-L) between normalised tensor harmonics (J,Jz,L,S)."""
import sys, os, time, itertools
from flint import arb, arb_mat, fmpq, ctx
import numpy as np
from sympy.physics.quantum.cg import CG
from sympy import S as Sy, sqrt as ssqrt, Rational
from functools import lru_cache
AMAX, BMAX = 3, 2
ORD = [(a, b) for b in range(BMAX+1) for a in range(AMAX+1)]
REGAB = tuple(int(x) for x in os.environ.get('REGAB', '1,0').split(','))
def rg(a, b): return REGAB[0]*a+REGAB[1]*b                 # the term of order M^a T^b carries r^(-2 rg dl)
def A(x): return x if isinstance(x, arb) else (arb(fmpq(int(Rational(x).p), int(Rational(x).q))))
def sq(x): return A(x).sqrt()
@lru_cache(None)
def cg(j1, m1, j2, m2, j, m):
    if abs(m1) > j1 or abs(m2) > j2 or abs(m) > j or m1+m2 != m or j < abs(j1-j2) or j > j1+j2: return arb(0)
    v = CG(j1, m1, j2, m2, j, m).doit(); s = Sy(v)**2; s = Rational(s); r = A(s).sqrt()
    return r if v >= 0 else -r
# ---------------- metric: {(a,b): {(mu,nu): {(ip,im,iz,k): coef}}} meaning coef (x^p)^ip (x^m)^im z^iz r^(k-2 rg(a,b) dl)
def padd(d, key, c):
    d[key] = d[key]+c if key in d else c
def pmul(P, Q):
    R = {}
    for (a1, p1), c1 in P.items():
        for (a2, p2), c2 in Q.items():
            if a1[0]+a2[0] <= AMAX and a1[1]+a2[1] <= BMAX: padd(R, ((a1[0]+a2[0], a1[1]+a2[1]), tuple(x+y for x, y in zip(p1, p2))), c1*c2)
    return R
def psum(*Ps):
    R = {}
    for P in Ps:
        for k, c in P.items(): padd(R, k, c)
    return R
def pscale(P, s): return {k: c*s for k, c in P.items()}
def mono(a, b, p, c=1): return {((a, b), p): Rational(c)}
def metric(tide, second=True):
    """polynomials in M,T; T normalised to E_ij E_ij = 1 (B_ij B_ij = 1); irrational factor sqrt(2/3) is absorbed: T -> T sqrt(2/3), returned separately"""
    one = mono(0, 0, (0, 0, 0, 0)); Mr = lambda n, c: mono(n, 0, (0, 0, 0, -n), c)
    f = psum(one, Mr(1, -2)); fi = psum(one, *[Mr(n, 2**n) for n in range(1, AMAX+1)])
    Q = psum(mono(0, 1, (0, 0, 2, 0)), mono(0, 1, (1, 1, 0, 0), Rational(-1, 2)))       # T r^2 P2(cos)
    r4 = lambda cs: psum(*[mono(n, 2, (0, 0, 0, 4-n), c) for n, c in enumerate(cs) if c])
    g = {}
    if tide == 'E':
        p, q = r4([Rational(1, 15)*Rational(3, 2), Rational(-2, 15)*Rational(3, 2), Rational(-4, 15)*Rational(3, 2), Rational(8, 15)*Rational(3, 2)]), r4([Rational(-1, 5)*Rational(3, 2), Rational(2, 15)*Rational(3, 2), Rational(4, 5)*Rational(3, 2), Rational(-8, 15)*Rational(3, 2)])
        H = pmul(f, Q); K = pmul(psum(one, Mr(2, -2)), Q)
        gtt = pscale(pmul(f, psum(one, H, p if second else {})), -1); grr = pmul(fi, psum(one, pscale(H, -1), q if second else {})); kk = psum(one, pscale(K, -1))
    else:                                                                            # W = T f z  (k=1 after rescaling, normalisation fixed below)
        p, q = r4([Rational(-1, 10), Rational(4, 15), 0, 0]), r4([Rational(1, 30), 0, 0, 0])
        if True: p, q = pscale(p, -1), pscale(q, -1)                                  # T^2 = -T'^2
        gtt = pscale(pmul(f, psum(one, p if second else {})), -1); grr = pmul(fi, psum(one, q if second else {})); kk = one
        W = pmul(f, mono(0, 1, (0, 0, 1, 0)))
        g[(0, 1)] = pscale(pmul(W, mono(0, 0, (0, 1, 0, 0))), Rational(1, 2)); g[(0, 2)] = pscale(pmul(W, mono(0, 0, (1, 0, 0, 0))), Rational(-1, 2))
    g[(0, 0)] = gtt; d = psum(grr, pscale(kk, -1)); x = {1: (0, 1, 0, 0), 2: (1, 0, 0, 0), 3: (0, 0, 1, 0)}   # n_i dx^i r = z dz + (x^m dx^p + x^p dx^m)/2
    w = {1: Rational(1, 2), 2: Rational(1, 2), 3: Rational(1)}; flat = {(1, 2): Rational(1, 2), (3, 3): Rational(1)}
    for i in (1, 2, 3):
        for j in range(i, 4):
            t = pscale(pmul(d, mono(0, 0, tuple(a+b for a, b in zip(x[i], x[j]))[:3]+(-2,))), w[i]*w[j])
            if (i, j) in flat: t = psum(t, pscale(kk, flat[i, j]))
            g[(i, j)] = {k: c for k, c in t.items() if c}
    return g
def pder(P, i, dl):
    """derivative with respect to coordinate i (1 = p, 2 = m, 3 = z) ; coefficients become arb when dl enters"""
    R = {}
    for ((a, b), (ip, im, iz, k)), c in P.items():
        e = (ip, im, iz)
        n = e[i-1]
        if n: padd(R, ((a, b), tuple(e[l]-(1 if l == i-1 else 0) for l in range(3))+(k,)), A(c)*n)
        ex = k-2*rg(a, b)*dl if rg(a, b) else k
        if ex != 0:
            up = {1: (0, 1, 0), 2: (1, 0, 0), 3: (0, 0, 1)}[i]; w = Rational(1, 2) if i < 3 else Rational(1)
            padd(R, ((a, b), tuple(e[l]+up[l] for l in range(3))+(k-2,)), A(c)*A(ex)*A(w))
    return R
def evalP(P, s, c):
    """values at r=1, x^p = x^m = s, z = c ; {order: arb}"""
    R = {}
    for (o, (ip, im, iz, k)), co in P.items(): R[o] = R.get(o, arb(0))+A(co)*s**(ip+im)*c**iz
    return R
class Ser:
    """truncated series in (M,T) with numpy object arrays as coefficients (first axis: nodes)"""
    def __init__(self, d): self.d = d
    def __add__(self, o): d = dict(self.d); [d.__setitem__(k, d[k]+v if k in d else v) for k, v in o.d.items()]; return Ser(d)
    def scale(self, x): return Ser({k: v*x for k, v in self.d.items()})
    def __sub__(self, o): return self+o.scale(-1)
    def tr(self, *ax): return Ser({k: v.transpose(*ax) for k, v in self.d.items()})
def ein(expr, x, y):
    """contraction of two series over the node axis q; expr like 'ab,bc->ac' ; simple loops, skips zero entries"""
    lhs, out = expr.split('->'); i1, i2 = lhs.split(',')
    R = {}
    for k1, u in x.d.items():
        for k2, v in y.d.items():
            k = (k1[0]+k2[0], k1[1]+k2[1])
            if k[0] > AMAX or k[1] > BMAX: continue
            r = contract(i1, i2, out, u, v); R[k] = R[k]+r if k in R else r
    return Ser(R)
def nz(u):
    """index tuples (without node axis) with non-zero entries"""
    return [ix for ix in itertools.product(*[range(n) for n in u.shape[1:]]) if any(not e.is_zero() for e in u[(slice(None),)+ix])]
def contract(i1, i2, out, u, v):
    n = u.shape[0]; dims = {}; dims.update(zip(i1, u.shape[1:])); dims.update(zip(i2, v.shape[1:])); R = np.empty((n,)+tuple(dims[c] for c in out), dtype=object); R.fill(arb(0))
    com = [c for c in i1 if c in i2]; byk = {}
    for ix in nz(v): byk.setdefault(tuple(ix[i2.index(c)] for c in com), []).append(ix)
    for ix in nz(u):
        a = dict(zip(i1, ix)); U = u[(slice(None),)+ix]
        for jx in byk.get(tuple(a[c] for c in com), ()):
            b = dict(zip(i2, jx)); o = tuple(a[c] if c in a else b[c] for c in out); R[(slice(None),)+o] = R[(slice(None),)+o]+U*v[(slice(None),)+jx]
    return R
PAIRS = [(m, n) for m in range(4) for n in range(m, 4)]
class Background:
    def __init__(self, tide, dl, nodes, second=True):
        self.tide = tide; self.dl = dl; self.nq = nodes
        xs = [arb.legendre_p_root(nodes, i, weight=True) for i in range(nodes)]; self.c = [x[0].mid() for x in xs]; self.w = [x[1].mid() for x in xs]; self.s = [((1-c*c).sqrt()).mid() for c in self.c]
        g = metric(tide, second); self.norm = Rational(2, 3) if tide == 'E' else None
        def field(get, rank):
            D = {}
            for ix in itertools.product(range(4), repeat=rank):
                P = get(ix)
                if not P: continue
                for q in range(nodes):
                    for o, v in evalP(P, self.s[q], self.c[q]).items():
                        if o not in D: D[o] = np.empty((nodes,)+(4,)*rank, dtype=object); D[o].fill(arb(0))
                        D[o][(q,)+ix] = v
            return Ser(D)
        G = lambda i, j: g.get((min(i, j), max(i, j)), {})
        dG = {(k, i, j): pder(G(i, j), k, dl) for k in (1, 2, 3) for i in range(4) for j in range(4)}
        ddG = {(l, k, i, j): pder(dG[k, i, j], l, dl) for l in (1, 2, 3) for k in (1, 2, 3) for i in range(4) for j in range(4)}
        self.g = field(lambda ix: G(*ix), 2); self.dg = field(lambda ix: dG.get(ix, {}), 3); self.ddg = field(lambda ix: ddG.get(ix, {}), 4)
        self.build()
    def build(self):
        n = self.nq; e0 = np.empty((n, 4, 4), dtype=object); e0.fill(arb(0)); e0[:, 0, 0] = arb(-1); e0[:, 1, 2] = e0[:, 2, 1] = arb(2); e0[:, 3, 3] = arb(1)
        eta = Ser({(0, 0): e0}); h = Ser({k: v for k, v in self.g.d.items() if k != (0, 0)}); inv = eta; term = eta
        for _ in range(AMAX+BMAX): term = ein('ab,bc->ac', ein('ab,bc->ac', term, h), eta).scale(-1); inv = inv+term
        self.gi = inv
        dgi = ein('kab,bc->kac', ein('ab,kbc->kac', inv, self.dg), inv).scale(-1)
        low = Ser({k: (v.transpose(0, 2, 3, 1)+v.transpose(0, 2, 1, 3)-v)/2 for k, v in self.dg.d.items()})         # low[k,b,m] = (d_b g_km + d_m g_kb - d_k g_bm)/2 , dg[k,a,b] = d_k g_ab
        low = Ser({});
        for o, v in self.dg.d.items(): low.d[o] = (np.einsum('qbkm->qkbm', v)+np.einsum('qmkb->qkbm', v)-np.einsum('qkbm->qkbm', v))/2
        dlow = Ser({})
        for o, v in self.ddg.d.items(): dlow.d[o] = (np.einsum('qabkm->qakbm', v)+np.einsum('qamkb->qakbm', v)-np.einsum('qakbm->qakbm', v))/2
        self.Gam = ein('lk,kbm->lbm', inv, low)                                         # Gam[l,b,m] = Gamma^l_{bm}
        self.dGam = ein('alk,kbm->albm', dgi, low)+ein('lk,akbm->albm', inv, dlow)
        GG = ein('rml,lns->rsmn', self.Gam, self.Gam)                                   # Gamma^r_{ml} Gamma^l_{ns}
        Rm = Ser({o: np.einsum('qmrns->qrsmn', v)-np.einsum('qnrms->qrsmn', v) for o, v in self.dGam.d.items()})+GG-Ser({o: v.transpose(0, 1, 2, 4, 3) for o, v in GG.d.items()})
        self.Riem = Rm                                                                   # R^r_{s m n}
        self.Ric = Ser({o: sum(v[:, r, :, r, :] for r in range(4)) for o, v in Rm.d.items()})
        # matrices acting on covectors: (G_b)[m,l] = Gamma^l_{bm}
        self.G1 = Ser({o: np.einsum('qlbm->qbml', v) for o, v in self.Gam.d.items()}); dG1 = Ser({o: np.einsum('qalbm->qabml', v) for o, v in self.dGam.d.items()})
        self.gam = Ser({}); t = ein('ab,lac->lbc', self.gi, self.Gam)
        self.gam = Ser({o: sum(v[:, :, b, b] for b in range(4)) for o, v in t.d.items()})
        gG = ein('ab,aml->bml', self.gi, self.G1)                                        # g^{ab} G_a
        u = ein('ab,abml->ml', self.gi, dG1); w = ein('bmk,bkl->ml', gG, self.G1); x = ein('l,lmk->mk', self.gam, self.G1)
        self.gG = gG; self.C1 = w+x-u                                                    # covector: box v = g^{ab} d_a d_b v - 2 gG^b d_b v - gam^b d_b v + C1 v
        self.GG2 = ein('bmk,bnl->mnkl', gG, self.G1)
        Rl = ein('mr,ranb->manb', self.g, self.Riem); up = ein('manb,ak->mknb', Rl, self.gi); self.R2 = ein('mknb,bl->mnkl', up, self.gi)       # R_m^k_n^l
    def ricci_check(self):
        """largest |Ric| per order; order T^2: average over the sphere of Ric_tt, Ric_rr and of the trace"""
        out = {}
        for o, v in self.Ric.d.items():
            if o[1] < 2: out[o] = max(abs(float(e)) for e in v.ravel())
            else:
                tt = sum((self.w[q]*v[q, 0, 0] for q in range(self.nq)), arb(0)); n = lambda q: {1: self.s[q], 2: self.s[q], 3: self.c[q]}      # contraction with x^i: x^p d_p + x^m d_m + z d_z
                rr = sum((self.w[q]*sum((n(q)[i]*n(q)[j]*v[q, i, j] for i in (1, 2, 3) for j in (1, 2, 3)), arb(0)) for q in range(self.nq)), arb(0))
                ii = sum((self.w[q]*(4*v[q, 1, 2]+v[q, 3, 3]) for q in range(self.nq)), arb(0)); out[o] = max(abs(float(x)) for x in (tt, rr, ii))
        return out
    def matrices(self, rank, rho=0):
        """box-type operator  O = g^{ab} d_a d_b + B^b d_b + C  on the field components (rank 0: 1, rank 1: 4, rank 2: 10) such that the field operator is -O"""
        n = self.nq; comps = [()] if rank == 0 else [(m,) for m in range(4)] if rank == 1 else PAIRS; nc = len(comps); B, C = {}, {}
        z = lambda *s: (lambda a: (a.fill(arb(0)), a)[1])(np.empty(s, dtype=object))
        for o in ORD:
            b_, c_ = z(n, 4, nc, nc), z(n, nc, nc); gm = self.gam.d.get(o); gG = self.gG.d.get(o); C1 = self.C1.d.get(o); G2 = self.GG2.d.get(o); R2 = self.R2.d.get(o)
            if gm is not None:
                for i in range(nc): b_[:, :, i, i] = b_[:, :, i, i]-gm
            if rank == 1:
                if gG is not None: b_ = b_-2*gG
                if C1 is not None: c_ = c_+C1
                if rho and o in self.RicUp.d: c_ = c_-rho*self.RicUp.d[o]
            if rank == 2:
                for i, (m, nu) in enumerate(comps):
                    for j, (k, l) in enumerate(comps):
                        for (kk, ll) in ({(k, l), (l, k)}):
                            if gG is not None:
                                if nu == ll: b_[:, :, i, j] = b_[:, :, i, j]-2*gG[:, :, m, kk]
                                if m == kk: b_[:, :, i, j] = b_[:, :, i, j]-2*gG[:, :, nu, ll]
                            if C1 is not None:
                                if nu == ll: c_[:, i, j] = c_[:, i, j]+C1[:, m, kk]
                                if m == kk: c_[:, i, j] = c_[:, i, j]+C1[:, nu, ll]
                            if G2 is not None: c_[:, i, j] = c_[:, i, j]+2*G2[:, m, nu, kk, ll]
                            if R2 is not None: c_[:, i, j] = c_[:, i, j]+2*R2[:, m, nu, kk, ll]
            B[o], C[o] = b_, c_
        return comps, B, C
    @property
    def RicUp(self):
        if not hasattr(self, '_ru'): self._ru = ein('mk,kl->ml', self.Ric, self.gi)
        return self._ru
