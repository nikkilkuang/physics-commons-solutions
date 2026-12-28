"""(C1): scaled regular quantities on boxes of the closed (x,j) rectangle.

Notation:  a=1-x^2, b=1-j, R=1+x+cj, W=ja/(j+a), th1=W/j=a/(a+j), th2=W/a=1-th1.
Metric:    f = R^-2 [[j p1, j a q],[j a q, a p2]],  g^{xx}=R^2 a hx,  g^{jj}=R^2 j b hj,  L^2=b lb,
           om^A = Om^A + b Y^A = R^2 omc^A,
with p1,p2,q,hx,hj,lb,Y,omc regular (rational functions without zeros in the denominators) on the closed rectangle.
All quantities of 5.1 are multiplied by W/R^2 (this does not change the inequality).  The orbit basis is
m_phi R/sqrt(j), m_psi R/sqrt(a).  Then everything is a polynomial in the regular functions and in the
bounded numbers  tau_j=sqrt(Wj), al_j=tau_j/j=sqrt(th1), rho_j=c tau_j/R,  tau_x=sqrt(Wa), al_x=tau_x (log a)_x=-2x sqrt(th2),
rho_x=tau_x/R.  The factor 1-j is cancelled by hand (see the comments)."""
import sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from math import comb
from rig import *
from data import *
from tay import Ring, Jet, recenter
import exact_poly
from psmetric import params

_, POLY = exact_poly.build()
NAMES = ['A', 'P1', 'P2', 'P3', 'E', 'WF', 'WS', 'YF', 'YS', 'PP']
R2_ = Ring(2, 2); R3_ = Ring(2, 3)

def asqrt(z): return z.sqrt()

def coef_mats(T, extra):
    """for t=T (ball): {name: matrix C[m][l] of the coefficients of x^m j^l}; with extra=True also d/dt of them"""
    R = Ring(1, 0, 1) if extra else None
    if extra:
        S = params(R.var(1, T), lambda f: f.sqrt())
    else:
        S = params(T, asqrt)
    one = S['u']*0+1
    out = {}
    def powers(q, n):
        L = [one]
        for _ in range(n): L.append(L[-1]*q)
        return L
    pu, pw = powers(S['u'], 20), powers(S['w'], 20)
    pc = powers(S['c'], 6)
    for nm in NAMES:
        P = POLY[nm]
        dx, dy = P.degrees()[0], P.degrees()[1]
        Cy = [[None]*(dy+1) for _ in range(dx+1)]
        for m, co in P.terms():
            v = pu[m[2]]*pw[m[3]]*int(co)
            Cy[m[0]][m[1]] = v if Cy[m[0]][m[1]] is None else Cy[m[0]][m[1]]+v
        # y = -1-c j
        M = [[None]*(dy+1) for _ in range(dx+1)]
        for r in range(dx+1):
            for l in range(dy+1):
                s = None
                for n in range(l, dy+1):
                    if Cy[r][n] is None: continue
                    v = Cy[r][n]*pc[l]*(comb(n, l)*(-1)**n)
                    s = v if s is None else s+v
                M[r][l] = one*0 if s is None else s
        out[nm] = M
    return S, out

class Tdata:
    """polynomials and constants for the parameter interval |t-tm|<=dt (dt=None: single thin t)"""
    def __init__(self, tm, dt=None):
        self.tm, self.dt = tm, dt
        S0, M0 = coef_mats(tm, False)
        if dt is None:
            self.C = {k: arb_mat(m) for k, m in M0.items()}
            self.C0 = self.C; self.dC = None
            self.S = S0; self.S0 = S0
        else:
            T = tm+UNIT*dt
            S1, M1 = coef_mats(T, True)
            self.C0 = {k: arb_mat(m) for k, m in M0.items()}
            self.dC = {k: arb_mat([[e.c[1] for e in r] for r in m]) for k, m in M1.items()}
            w = UNIT*dt
            self.C = {k: self.C0[k]+self.dC[k]*w for k in self.C0}
            self.S = {k: S0[k]+S1[k].c[1]*w if k != 't' else T for k in S0}
            self.S0 = S0; self.S1 = {k: S1[k].c[1] for k in S0}
        self.const = self.constants(self.S, self.C)
    @staticmethod
    def constants(S, C):
        u, t, nu, la, k, c, CC = S['u'], S['t'], S['nu'], S['la'], S['k'], S['c'], S['C']
        sm = (1-u)*(1-u*t)
        g2 = 2*k*k/(1-nu)**2
        kc = dict(c1=g2*c/sm, c3=g2*c, c2=g2, cD=g2*g2*c/sm, com=la*CC*(1-nu)**2/k,
                  u=u, ut=u*t, c=c, e0=1-u*t, e1=t*(1-u), hx0=1/g2, hj0=(1-u)/(g2*c),
                  l0=4*k**4*c*(1-u)/(1-nu)**2, P0=2*k*k*c*(1-u))
        # Y^A = com (1-u) YA/dA
        def ev(p):
            s = arb(0)
            for m, co in p.terms(): s = s+u**m[2]*S['w']**m[3]*int(co)
            return s
        kc['yF'] = kc['com']*(1-u)/ev(POLY['YFd']); kc['yS'] = kc['com']*(1-u)/ev(POLY['YSd'])
        return kc

def vand(z, n, deg):
    """V[m][k] = binom(m,k) z^(m-k):  coefficient of X^k in (z+X)^m"""
    p = [arb(1)]
    for _ in range(n): p.append(p[-1]*z)
    return arb_mat(n+1, deg+1, [p[m-k]*comb(m, k) if m >= k else arb(0) for m in range(n+1) for k in range(deg+1)])

def poly_jets(CD, names, x, j, deg):
    """jets (degree deg) of the polynomials at x,j (points or balls)"""
    R = Ring(2, deg)
    out = {}
    cache = {}
    for nm in names:
        C = CD[nm]
        kx, kj = C.nrows()-1, C.ncols()-1
        if ('x', kx) not in cache: cache[('x', kx)] = vand(x, kx, deg).transpose()
        if ('j', kj) not in cache: cache[('j', kj)] = vand(j, kj, deg)
        M = cache[('x', kx)]*C*cache[('j', kj)]
        out[nm] = Jet(R, [M[a[0], a[1]] for a in R.idx])
    return out

# ------------------------------------------------------------------------------------------------
class Box:
    """closed box [x0,x1]x[j0,j1] in [-1,1]x[0,1], exact rational end points (fmpq)"""
    __slots__ = ('x0', 'x1', 'j0', 'j1')
    def __init__(self, x0, x1, j0, j1):
        self.x0, self.x1, self.j0, self.j1 = x0, x1, j0, j1

def iv(lo_, hi_):
    """ball containing [lo_,hi_] (arb or fmpq)"""
    return arb(lo_).union(arb(hi_))
def sqrt_iv(lo_, hi_):
    """ball containing sqrt([lo_,hi_]), lo_>=0 known mathematically"""
    l = lo(arb(lo_)); h = up(arb(hi_))
    l = arb(0) if not (l > 0) else l.sqrt()
    return l.union(h.sqrt())

class Geom:
    """enclosures of the elementary bounded numbers on a box, from their monotonicity; c is a ball"""
    def __init__(self, B, c):
        x0, x1, j0, j1 = B.x0, B.x1, B.j0, B.j1
        self.x = iv(x0, x1); self.j = iv(j0, j1); self.b = iv(1-j1, 1-j0)
        a0, a1 = 1-x0*x0, 1-x1*x1
        al = min(a0, a1); ah = fmpq(1) if (x0 <= 0 <= x1) else max(a0, a1)
        self.a = iv(al, ah); self.al, self.ah = al, ah
        X0, X1 = 1+x0, 1+x1
        self.R = (arb(X0)+c*arb(j0)).union(arb(X1)+c*arb(j1))
        # j/R : increasing in j, decreasing in x ;  (1+x)/R : increasing in x, decreasing in j
        el = arb(0) if j0 == 0 else arb(j0)/(arb(X1)+c*arb(j0))
        eh = arb(j1)/(arb(X0)+c*arb(j1))
        self.eta = el.union(eh)
        xl = arb(0) if X0 == 0 else arb(X0)/(arb(X0)+c*arb(j1))
        xh = arb(X1)/(arb(X1)+c*arb(j0))
        self.xi = xl.union(xh)
        # th1=a/(a+j), th2=j/(a+j)
        t1l = al/(al+j1); t1h = ah/(ah+j0)
        self.t1 = (t1l, t1h); self.t2 = (1-t1h, 1-t1l)
        self.th1 = iv(*self.t1); self.th2 = iv(*self.t2)
        self.s1 = sqrt_iv(*self.t1); self.s2 = sqrt_iv(*self.t2)
        Wl = fmpq(0) if (al == 0 or j0 == 0) else j0*al/(al+j0)
        Wh = j1*ah/(ah+j1)
        self.W = iv(Wl, Wh); self.sW = sqrt_iv(Wl, Wh)
        self.sj = sqrt_iv(j0, j1); self.sa = sqrt_iv(al, ah); self.sb = sqrt_iv(1-j1, 1-j0)
        self.sja = sqrt_iv(j0*al, j1*ah)
        self.tj = self.j*self.s1; self.tx = self.a*self.s2
        self.rj = c*self.eta*self.s1
        self.rx = (1-self.x)*self.xi*self.s2
        self.aj = self.s1; self.ax = -2*self.x*self.s2
        self.japl = arb(al+j0); self.japh = arb(ah+j1)

def shift_mats(CD, names, xc, jc, hx, hj, deg):
    """for every polynomial: full Taylor coefficients at (xc,jc) and the enclosures of the Taylor coefficients of
    degree<=deg on the box (finite Taylor formula; X^k in [0,h^k] for even k)."""
    cache = {}
    def T(z, n):
        return vand(z, n, n)
    def U(h, n):
        p = [arb(1)]
        q = arb(1)
        for k in range(1, n+1):
            q = q*h
            p.append(q*(UNIT if k % 2 else ZERO1))
        return arb_mat(n+1, deg+1, [p[m-k]*comb(m, k) if m >= k else arb(0) for m in range(n+1) for k in range(deg+1)])
    Rg = Ring(2, deg)
    cen = {}; box = {}
    for nm in names:
        C = CD[nm]; kx, kj = C.nrows()-1, C.ncols()-1
        for key, z, h, k in (('x', xc, hx, kx), ('j', jc, hj, kj)):
            if (key, k) not in cache:
                cache[(key, k)] = (T(z, k), U(h, k))
        Tx, Ux = cache[('x', kx)]; Tj, Uj = cache[('j', kj)]
        C0 = Tx.transpose()*C*Tj
        cen[nm] = C0
        B = Ux.transpose()*C0*Uj
        box[nm] = Jet(Rg, [B[a] for a in Rg.idx])
    return cen, box

def mat_to_jet(C0, deg):
    Rg = Ring(2, deg)
    n, m = C0.nrows(), C0.ncols()
    return Jet(Rg, [C0[a] if a[0] < n and a[1] < m else arb(0) for a in Rg.idx])

def regular_jets(v, K, x, j, deg, form):
    """jets of p1,p2,q,hx,hj,lb, D and of Y^A (form 'hor') or omc^A (form 'inf')"""
    Rg = Ring(2, deg)
    X = Rg.var(0, x); Jv = Rg.var(1, j)
    iA = v['A'].inv()
    p1 = v['P1']*iA*K['c1']; p2 = v['P2']*iA*K['c2']; q = v['P3']*iA*K['c3']
    D = v['E']*iA*K['cD']
    ux = (X*K['u']+1)*(X*K['ut']+1)
    ej = (Jv*K['c']+2)*(Jv*(-K['e1'])+K['e0'])
    hx = ux*iA*K['hx0']; hj = ej*iA*K['hj0']
    iE = v['E'].inv()
    lb = ux*ej*v['A']*iE*(K['l0']/K['cD'])
    if form == 'hor':
        o = [v['YF']*iE*K['yF'], v['YS']*iE*K['yS']]
    else:
        o = [v['WF']*iE*K['com'], v['WS']*iE*K['com']]
    return [p1, p2, q, hx, hj, lb, D]+o

def quantities(g, reg, form, c, literal=False):
    """g: Geom, reg: list of jets (degree 2) on the box.  returns  khat(n)^2, r^2, K0^2, |Riem|_+^2 (scaled), and
    the data for the lower bound of P"""
    p1, p2, q, hx, hj, lb, D, o1, o2 = reg
    I = {(0, 0): 0, (1, 0): 1, (0, 1): 2, (2, 0): 3, (1, 1): 4, (0, 2): 5}
    c0 = lambda f: f.c[0]
    tj, tx, rj, rx, aj, ax = g.tj, g.tx, g.rj, g.rx, g.aj, g.ax
    b, W = g.b, g.W
    d_, h11, h22, h12 = c0(D), c0(p1), c0(p2), g.sja*c0(q)
    iD = 1/d_
    fh = (h11, h12, h22)                                 # symmetric 2x2: (11,12,22)
    fi = (h22*iD, -h12*iD, h11*iD)
    def mv(m, v): return (m[0]*v[0]+m[1]*v[1], m[1]*v[0]+m[2]*v[1])
    def dot(u, v): return u[0]*v[0]+u[1]*v[1]
    def nrm(v): return fi[0]*sq(v[0])+2*fi[1]*v[0]*v[1]+fi[2]*sq(v[1])
    def add(*ms): return tuple(sum(z[1:], z[0]) for z in zip(*ms))
    def sc(s, m): return tuple(s*z for z in m)
    shx, shj, slb = c0(hx).sqrt(), c0(hj).sqrt(), c0(lb).sqrt()
    # --- scaled derivatives of f_AB = R^-2 j^p a^q g : (p,q)=(1,0),(1,1),(0,1)
    comp = ((p1, 1, 0, arb(1)), (q, 1, 1, g.sja), (p2, 0, 1, arb(1)))
    Dj, Dx, Djj, Dxx, Dxj = [], [], [], [], []
    for (f, p, qq, e) in comp:
        f0, fx, fj, fxx, fxj, fjj = f.c[0], f.c[1]*tx, f.c[2]*tj, 2*f.c[3]*tx*tx, f.c[4]*tx*tj, 2*f.c[5]*tj*tj
        lj = p*aj-2*rj; lx = qq*ax-2*rx
        Dj.append(e*(lj*f0+fj)); Dx.append(e*(lx*f0+fx))
        Djj.append(e*((-4*p*aj*rj+6*rj*rj)*f0+2*lj*fj+fjj))
        Dxx.append(e*((-2*qq*W-4*qq*ax*rx+6*rx*rx)*f0+2*lx*fx+fxx))
        Dxj.append(e*((p*qq*ax*aj-2*qq*ax*rj-2*p*aj*rx+6*rx*rj)*f0+lx*fj+lj*fx+fxj))
    # --- logarithmic derivatives of hx, hj, lb
    def dl(f):
        i = 1/f.c[0]
        lx_, lj_ = f.c[1]*i, f.c[2]*i
        return lx_, lj_, 2*f.c[3]*i-lx_*lx_, 2*f.c[5]*i-lj_*lj_
    hxx, hxj, hxxx, hxjj = dl(hx)
    hjx, hjj, hjxx, hjjj = dl(hj)
    lbx, lbj = lb.c[1]/lb.c[0], lb.c[2]/lb.c[0]
    Ljx = 2*rj+tj*hxj                                     # tau_j d_j log H_x
    Lxj = 2*rx+tx*hjx                                     # tau_x d_x log H_j
    Lxx = 2*rx+ax+tx*hxx                                  # tau_x d_x log H_x
    Ljr = 2*rj+aj+tj*hjj                                  # tau_j d_j log H_j + tau_j/b
    bLjj = b*Ljr-tj                                       # b tau_j d_j log H_j
    # --- omega
    if form == 'hor':
        s = (g.eta_s[0]/slb, g.eta_s[1]/slb)              # 1/(s_A sqrt(lb)) = (sqrt j/R, sqrt a/R)/sqrt(lb)
        oj, ox, ojj, oxx, oxj = [], [], [], [], []
        for f, sA in zip((o1, o2), s):
            Y, Yx, Yj, Yxx, Yxj, Yjj = f.c[0], f.c[1], f.c[2], 2*f.c[3], f.c[4], 2*f.c[5]
            oj.append(sA*tj*(b*Yj-Y)); ox.append(sA*tx*Yx)
            ojj.append(sA*tj*tj*(b*Yjj-2*Yj)); oxx.append(sA*tx*tx*Yxx); oxj.append(sA*tx*tj*(b*Yxj-Yx))
        kY = 2*o1.c[0]-o2.c[0]
        kn = g.sW*g.sb*kY/(g.R*slb)                       # khat(n)
    else:                                                 # om = R^2 omc; b bounded below
        s = (g.R*g.sj/slb, g.R*g.sa/slb)                  # R^2/(s_A sqrt(lb))
        ib = 1/b
        oj, ox, ojj, oxx, oxj = [], [], [], [], []
        for f, sA in zip((o1, o2), s):
            Y, Yx, Yj, Yxx, Yxj, Yjj = f.c[0], tx*f.c[1], tj*f.c[2], 2*tx*tx*f.c[3], tx*tj*f.c[4], 2*tj*tj*f.c[5]
            oj.append(sA*(Yj+2*rj*Y)); ox.append(sA*ib*(Yx+2*rx*Y))
            ojj.append(sA*(Yjj+4*rj*Yj+2*rj*rj*Y)); oxx.append(sA*ib*(Yxx+4*rx*Yx+2*rx*rx*Y))
            oxj.append(sA*(Yxj+2*rx*Yj+2*rj*Yx+2*rx*rj*Y))
        kY = 2*o1.c[0]-o2.c[0]
        kn = g.sW*g.R*kY/(g.sb*slb)
    half = arb(0.5); quart = arb(0.25)
    foj, fox = mv(fh, oj), mv(fh, ox)
    Kj = sc(half*shj, foj); Kx = sc(half*shx*g.sb, fox)
    Fjt = sc(shj, Dj); Fx = sc(shx, Dx); Fj = sc(g.sb, Fjt)
    # --- K0^2, r^2
    K02 = nrm(Kj)+nrm(Kx)
    kv = (2*g.s1, -g.s2)
    V = mv(fi, kv)
    r2 = arb(0)
    for F, K in ((Fj, Kj), (Fx, Kx)):
        n_ = add(mv(F, V), sc(2*kn, K))
        r2 = r2+quart*nrm(n_)
    # --- curvature
    blamj = -half+b*lbj*half                              # b d_j log L
    Lamj = shj*tj*blamj                                   # sqrt(b) E_j log L
    Lamx = shx*tx*lbx*half
    def outer(u, v): return (u[0]*v[0], u[0]*v[1], u[1]*v[0], u[1]*v[1])      # full 2x2 (11,12,21,22)
    def full(m): return (m[0], m[1], m[1], m[2])
    def fadd(*ms): return tuple(sum(z[1:], z[0]) for z in zip(*ms))
    def mm(A, B):   # product of symmetric A, fi, symmetric B -> full
        A2 = (A[0]*fi[0]+A[1]*fi[1], A[0]*fi[1]+A[1]*fi[2], A[1]*fi[0]+A[2]*fi[1], A[1]*fi[1]+A[2]*fi[2])
        return (A2[0]*B[0]+A2[1]*B[1], A2[0]*B[1]+A2[1]*B[2], A2[2]*B[0]+A2[3]*B[1], A2[2]*B[1]+A2[3]*B[2])
    def nrm2(M):    # tr(fi M fi M^T), M full
        r0, r1 = (M[0], M[1]), (M[2], M[3])
        n00, n11 = nrm(r0), nrm(r1)
        m01 = fi[0]*r0[0]*r1[0]+fi[1]*(r0[0]*r1[1]+r0[1]*r1[0])+fi[2]*r0[1]*r1[1]
        return fi[0]*n00+2*fi[1]*m01+fi[2]*n11
    def trf(M): return fi[0]*M[0]+fi[1]*(M[1]+M[2])+fi[2]*M[3]
    # (1) R_nAnB
    R1 = fadd(full(sc(half*Lamj, Fjt)), full(sc(half*Lamx, Fx)), outer(Kj, Kj), outer(Kx, Kx))
    # (2) R_nA,phi psi = 1/2 sum (K_i,phi F_i,A psi - K_i,psi F_i,A phi)
    R2 = tuple(half*sum((K[0]*F[A+1]-K[1]*F[A] for F, K in ((Fj, Kj), (Fx, Kx))), arb(0)) for A in (0, 1))
    # (3) R_phi psi phi psi
    R3 = -quart*sum((F[0]*F[2]-F[1]*F[1] for F in (Fj, Fx)), arb(0))
    # (4) R_{A i B j}
    hx0, hj0 = c0(hx), c0(hj)
    Tjj = add(sc(hj0*b, Djj), sc(hj0*half*bLjj, Dj), sc(-half*hx0*Lxj, Dx))
    Txx = add(sc(hx0, Dxx), sc(hx0*half*Lxx, Dx), sc(-half*b*hj0*Ljx, Dj))
    rt = shx*shj*g.sb
    Txj = add(sc(rt, Dxj), sc(rt*half*Ljx, Dx), sc(rt*half*Lxj, Dj))
    mh = -half
    neg = lambda M: tuple(-z for z in M)
    Fs = {'j': Fj, 'x': Fx}; Ks = {'j': Kj, 'x': Kx}; Ts = {('j', 'j'): Tjj, ('x', 'x'): Txx, ('x', 'j'): Txj, ('j', 'x'): Txj}
    R4 = {}
    for (i, k), T in Ts.items():
        R4[(i, k)] = fadd(full(sc(mh, T)), neg(outer(Ks[k], Ks[i])), tuple(quart*z for z in mm(Fs[k], Fs[i])))
    # (5) R_{A i n k}
    fojj, foxx, foxj = mv(fh, ojj), mv(fh, oxx), mv(fh, oxj)
    three4 = arb(0.75)
    R5 = {}
    R5[('j', 'j')] = sc(g.sb, add(sc(hj0*three4, mv(Dj, oj)), sc(hj0*half, fojj), sc(hj0*quart*(Ljr-tj*lbj), foj), sc(-quart*hx0*Lxj, fox)))
    R5[('x', 'x')] = sc(g.sb, add(sc(hx0*three4, mv(Dx, ox)), sc(hx0*half, foxx), sc(hx0*quart*(Lxx-tx*lbx), fox), sc(-quart*hj0*Ljx, foj)))
    sxj = shx*shj
    com = add(mv(Dx, oj), sc(b, mv(Dj, ox)), foxj, sc(half*Ljx*b, fox), sc(half*Lxj, foj))
    R5[('x', 'j')] = sc(half*sxj, add(com, sc(-half*tx*lbx, foj), sc(-half*b, mv(Dj, ox))))
    R5[('j', 'x')] = sc(half*sxj, add(com, sc(-tj*blamj, fox), sc(-half, mv(Dx, oj))))
    # (7) Gauss curvature of the (x,j) metric
    g1x = -2*rx*rx+tx*tx*hjxx; g2j = -2*rj*rj+tj*tj*hxjj
    K2 = -half*(hx0*(half*Lxj*Lxj-g1x-half*Lxx*Lxj)+hj0*(half*b*Ljx*Ljx-b*g2j-half*bLjj*Ljx))
    # (6) R_{n i n k} = f^{AB} R_{A i B k} + K2 delta_ik     (vacuum)
    R6 = {ik: trf(R4[ik])+(K2 if ik[0] == ik[1] else 0) for ik in R4}
    S = 4*nrm2(R1)+8*iD*nrm(R2)+4*sq(R3*iD)+4*sq(K2)
    for ik in R4:
        S = S+4*nrm2(R4[ik])+8*nrm(R5[ik])+4*sq(R6[ik])
    d4 = tuple(u-v for u, v in zip(R4[('x', 'j')], R4[('j', 'x')]))
    d5 = tuple(u-v for u, v in zip(R5[('x', 'j')], R5[('j', 'x')]))
    S = S+4*nrm2(d4)+8*nrm(d5)
    if literal:
        return kn, r2, K02, S, (h11, h22, c0(q), iD), literal_SB(locals())
    return kn, r2, K02, S, (h11, h22, c0(q), iD)

def literal_SB(v):
    """scaled S and B of the text (5.5): Frobenius norms (constant orthonormal frame) of the first and second
    derivatives with respect to alpha, beta (x=cos alpha, j=sin^2 beta) of the spatial metric and of K.
    d_alpha -> sqrt(hx) tau_x d_x (up to sign), d_beta -> sqrt(b hj) tau_j d_j,
    d_alpha^2 -> hx (tau_x^2 d_x^2 - x W d_x),  d_beta^2 -> hj (b tau_j^2 d_j^2 + (b-j) W d_j/2)."""
    g = v['g']; nrm, mv, add, sc, fh, fi = v['nrm'], v['mv'], v['add'], v['sc'], v['fh'], v['fi']
    tj, tx, rj, rx, aj, ax, b, W = v['tj'], v['tx'], v['rj'], v['rx'], v['aj'], v['ax'], v['b'], v['W']
    hx0, hj0, shx, shj = v['hx0'], v['hj0'], v['shx'], v['shj']
    half = arb(0.5)
    def nsym(m):                                          # |M|^2 with f^{-1}, symmetric M
        r0, r1 = (m[0], m[1]), (m[1], m[2])
        n00, n11 = nrm(r0), nrm(r1)
        m01 = fi[0]*r0[0]*r1[0]+fi[1]*(r0[0]*r1[1]+r0[1]*r1[0])+fi[2]*r0[1]*r1[1]
        return fi[0]*n00+2*fi[1]*m01+fi[2]*n11
    rt = shx*shj*g.sb
    D1 = nsym(v['Fx'])+nsym(v['Fj'])
    Daa = add(sc(hx0, v['Dxx']), sc(-hx0*g.x*g.s2, v['Dx']))
    Dbb = add(sc(hj0*b, v['Djj']), sc(hj0*half*(b-g.j)*g.s1, v['Dj']))
    Dab = sc(rt, v['Dxj'])
    D2 = nsym(Daa)+nsym(Dbb)+2*nsym(Dab)
    for (h, lx, lj, lxx, ljj) in ((v['hx'], v['hxx'], v['hxj'], v['hxxx'], v['hxjj']), (v['hj'], v['hjx'], v['hjj'], v['hjxx'], v['hjjj'])):
        ih = 1/h.c[0]
        lxj = h.c[4]*ih-lx*lj
        ux, uj = -2*rx-tx*lx, -2*rj-tj*lj
        uxx, ujj, uxj = 2*rx*rx-tx*tx*lxx, 2*rj*rj-tj*tj*ljj, 2*rx*rj-tx*tj*lxj
        D1 = D1+hx0*sq(ux)+b*hj0*sq(uj)
        D2 = D2+sq(hx0*(uxx+ux*ux-g.x*g.s2*ux))+sq(hj0*(b*(ujj+uj*uj)+half*(b-g.j)*g.s1*uj))+2*sq(rt*(uxj+ux*uj))
    oj, ox, ojj, oxx, oxj = v['oj'], v['ox'], v['ojj'], v['oxx'], v['oxj']
    lbx, lbj = v['lbx'], v['lbj']
    kb = sc(half*shj, oj); ka = sc(-half*shx*g.sb, ox)
    dab = sc(half*shx*shj, add(oxj, sc(-half*tx*lbx, oj)))                                   # d_alpha kappa_beta
    dbb = sc(half*hj0*g.sb, add(sc(half*aj-half*tj*lbj, oj), ojj))                            # d_beta kappa_beta
    daa = sc(-half*hx0*g.sb, add(sc(half*ax-half*tx*lbx, ox), oxx))                           # d_alpha kappa_alpha
    dba = sc(-half*shx*shj, add(sc(half*tj-half*b*tj*lbj, ox), oxj))                          # d_beta kappa_alpha
    K1 = arb(0)
    # sign: d_alpha = - sqrt(hx) tau_x d_x ; ka, kb are the components with respect to d_alpha, d_beta
    for F, kk, dk, sg in ((v['Fx'], kb, dab, 1), (v['Fj'], kb, dbb, 1), (v['Fx'], ka, daa, 1), (v['Fj'], ka, dba, 1)):
        K1 = K1+nrm(add(mv(F, kk), mv(fh, dk)))
    K1 = 2*K1
    KK = 2*v['K02']
    u = lambda q: up(up(q).sqrt())
    G = arb(1.5)*u(D1); Kn = u(KK)
    S = up(2*u(D2)+2*G*G+2*up(KK)); B = up(2*(u(K1)+2*G*Kn))
    return S, B
