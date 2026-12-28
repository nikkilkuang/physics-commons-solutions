"""Exterior certificate (B2) in Arb ball arithmetic, own implementation from the exact polynomials of ringadm.py.
For a box [x0,x1]x[j0,j1] and a parameter ball t it encloses, for every base point in the box, the scaled invariants
   Phat = (d0/R)^2 P,  rhat = (d0/R)^2 r,  K0hat^2 = (d0/R)^2 K0^2,  Riemhat >= (d0/R)^2 |Riem|_+ ,   d0 = min(sin alpha, sin beta), x = cos alpha, j = sin^2 beta,
of the form bound (A1), using frozen scaled coordinates (Part 5).  Scale k_PS = 1/u."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from arbring import *
Z, ONE = arb(0), arb(1)
def hull(lo, hi): return ball(lo, hi)
def lo(z): return z.lower()
def hi(z): return z.upper()
def amin(a, b): return arb.min(a, b)
def amax(a, b): return arb.max(a, b)
class J2:
    """2-jet (f, f_1, f_2, f_11, f_12, f_22) in the scaled coordinates z1, z2 at the base point"""
    __slots__ = ('v',)
    def __init__(self, *v): self.v = v
    def __add__(a, b): return J2(*(p+q for p, q in zip(a.v, b.v)))
    def __sub__(a, b): return J2(*(p-q for p, q in zip(a.v, b.v)))
    def scale(a, c): return J2(*(p*c for p in a.v))
    def __mul__(a, b):
        f, f1, f2, f11, f12, f22 = a.v; g, g1, g2, g11, g12, g22 = b.v
        return J2(f*g, f1*g+f*g1, f2*g+f*g2, f11*g+2*f1*g1+f*g11, f12*g+f1*g2+f2*g1+f*g12, f22*g+2*f2*g2+f*g22)
    def inv(a):
        f, f1, f2, f11, f12, f22 = a.v; h = 1/f; h1, h2 = -h*h*f1, -h*h*f2
        return J2(h, h1, h2, -h*h*f11-2*h*h1*f1, -h*h*f12-2*h*h1*f2, -h*h*f22-2*h*h2*f2)
    def d(a, i): return J2(a.v[1+i], a.v[3+i], a.v[4+i], None, None, None)      # first-order jet of the derivative
def mul1(a, b):                                                                # product of first-order jets
    f, f1, f2 = a.v[:3]; g, g1, g2 = b.v[:3]; return J2(f*g, f1*g+f*g1, f2*g+f*g2, None, None, None)
def add1(a, b): return J2(a.v[0]+b.v[0], a.v[1]+b.v[1], a.v[2]+b.v[2], None, None, None)
def sq(z): return z*z
def possq(z):                                                                  # enclosure of z^2; abs_lower() is 0 if z contains 0 (abs(z).lower() would be negative)
    m = z.abs_upper(); l = z.abs_lower(); return hull(l*l, m*m)
FACT = [1, 1, 2]
def ranges(C, hx, hj):
    """enclosures of p, p_x, p_j, p_xx, p_xj, p_jj on the box from the shifted table C (X, Y in [-1,1])"""
    nx, nj = C.nrows(), C.ncols(); out = []
    for a, b in ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)):
        c0 = Z; rad = Z
        for i in range(a, nx):
            fi = 1
            for q in range(a): fi *= i-q
            for l in range(b, nj):
                fl = fi
                for q in range(b): fl *= l-q
                z = C[i, l]
                if i == a and l == b: c0 = fl*z
                elif (i-a) % 2 == 0 and (l-b) % 2 == 0: m = (fl*z); c0 += m/2; rad += abs(m).upper()/2        # even monomials lie in [0,1]
                else: rad += (fl*abs(z)).upper()
        out.append((c0+arb(0, rad.upper()))/(hx**a*hj**b))
    return out
class Exterior:
    NEED = ('H', 'A1', 'A2', 'A3', 'E5', 'W3', 'W2', 'y1', 'y2', 'PN', 'd1', 'd2')
    def __init__(self, tlo, thi):
        S = self.S = Seed(tlo, thi, self.NEED); c = S.c; self.c = c
        self.isq2c = 1/(2*c).sqrt(); self.ic = 1/c; self.d1 = S.coef['d1'][0, 0]; self.d2 = S.coef['d2'][0, 0]
        sc = S.scal
        self.kA = sc(lambda t, w, u: 2/(u*u*(1-u*u*t)*(1-u*u*t)))                       # A = kA H/s0
        self.kB = sc(lambda t, w, u: 8/(u*u*u*(1-u*u*t)*(1-u*u*t)))                     # B = kB H/((2+cj)(1+ut y))
        self.k2 = sc(lambda t, w, u: 1/(u*u*(1-u*u*t)*(1-u*u*t)))                       # F2 = k2 A2/H ; F12 = k2/d A3/H ; F1 = k2/d^2 A1/H
        self.kl = sc(lambda t, w, u: u*(1-u)*(1-u)*(1-u*t))                             # lb2 = kl s0 (2+cj)(1+ut y) H/E5
        self.C0k = sc(lambda t, w, u: u*(1+t)*((1-u*u)*(1-u*u*t*t)).sqrt()*u*u)         # C0/k
        self.kP = sc(lambda t, w, u: u*u*u/(4*(1-u)*(1-u)))                             # F_p = kP PN/(s0 (2+cj)(1-j)(1+ut y) H)
    def __call__(self, x0, x1, j0, j1, ell, detail=False, phase_only=False):
        S = self.S; x0, x1, j0, j1 = arb(x0), arb(x1), arb(j0), arb(j1); xc, hx, jc, hj = (x0+x1)/2, (x1-x0)/2, (j0+j1)/2, (j1-j0)/2
        c = self.c; X, Jv = hull(x0, x1), hull(j0, j1)
        ax = lambda z: (1-z)*(1+z)
        alo = amin(ax(x0), ax(x1)); ahi = ONE if (x0 <= 0 and x1 >= 0) else amax(ax(x0), ax(x1))
        slo, shi, vlo, vhi, wlo, whi = alo.sqrt(), ahi.sqrt(), j0.sqrt(), j1.sqrt(), (1-j1).sqrt(), (1-j0).sqrt()
        s, v, w = hull(slo, shi), hull(vlo, vhi), hull(wlo, whi); d0lo, d0hi = amin(slo, vlo), amin(shi, vhi); d0 = hull(d0lo, d0hi)
        def rel(plo, phi, qlo, qhi):                                         # min(1, q/p), p, q >= 0
            h_ = ONE if not (plo > 0) else amin(ONE, hi(qhi/plo)); l_ = amin(ONE, lo(qlo/phi)) if phi > 0 else Z; return hull(amax(Z, l_), h_)
        ds, dv = rel(slo, shi, vlo, vhi), rel(vlo, vhi, slo, shi)
        if bool(shi <= vlo): ds = ONE
        if bool(vhi <= slo): dv = ONE
        Rlo, Rhi = lo(1+x0+c*j0), hi(1+x1+c*j1); Rlo = amax(Z, Rlo)
        def capped(plo, phi, cap):
            h_ = hi(cap); 
            if Rlo > 0: h_ = amin(h_, hi(phi/Rlo))
            return hull(amax(Z, lo(plo/Rhi)), h_)
        dsr, dvr = capped(d0lo*slo, d0hi*shi, self.isq2c), capped(d0lo*vlo, d0hi*vhi, self.ic); ddr = capped(d0lo*d0lo, d0hi*d0hi, self.ic)
        dd = hull(d0lo*d0lo, d0hi*d0hi)
        x_1, x_11, j_2, j_22 = -d0*s, -dd*X, 2*d0*v*w, 2*dd*(1-2*Jv)
        T = {nm: ranges(shifted(S.coef[nm], xc, hx, jc, hj), hx if hx > 0 else ONE, hj if hj > 0 else ONE) for nm in ('H', 'PN')}
        s0 = (1+S.u*X)*(1+S.ut*X); two = 2+c*Jv; yy = 1-S.ut*(1+c*Jv)
        # separated lower bound for Phat (usable away from the horizon)
        Pmaxaj = hull(amax(alo, j0), amax(ahi, j1)); Psep = None
        if j1 < 1 and Pmaxaj > 0:
            Psep = self.kP*T['PN'][0]/(s0*two*(1-Jv)*yy*T['H'][0]*Pmaxaj)
        if phase_only: return Psep
        for nm in ('A1', 'A2', 'A3', 'E5', 'W3', 'W2', 'y1', 'y2'): T[nm] = ranges(shifted(S.coef[nm], xc, hx, jc, hj), hx if hx > 0 else ONE, hj if hj > 0 else ONE)
        def jet(r): return J2(r[0], r[1]*x_1, r[2]*j_2, r[3]*sq(x_1)+r[1]*x_11, r[4]*x_1*j_2, r[5]*sq(j_2)+r[2]*j_22)
        def jx(f, f1, f2): return J2(f, f1*x_1, Z, f2*sq(x_1)+f1*x_11, Z, Z)
        def jj(f, f1, f2): return J2(f, Z, f1*j_2, Z, Z, f2*sq(j_2)+f1*j_22)
        H = jet(T['H']); iH = H.inv(); S0 = jx(s0, S.u+S.ut+2*S.u*S.ut*X, 2*S.u*S.ut); TW = jj(two, c, Z); YY = jj(yy, -S.ut*c, Z); G2 = TW*YY
        A = (H*S0.inv()).scale(self.kA); B = (H*G2.inv()).scale(self.kB)
        F1 = (jet(T['A1'])*iH).scale(self.k2/sq(S.d)); F12 = (jet(T['A3'])*iH).scale(self.k2/S.d); F2 = (jet(T['A2'])*iH).scale(self.k2)
        iE = jet(T['E5']).inv(); LB2 = (S0*G2*H*iE).scale(self.kl)
        Wf = (jet(T['W3'])*iE).scale(-self.C0k); Wp = (TW*jet(T['W2'])*iE).scale(-self.C0k*S.w)
        Yf = (jet(T['y1'])*iE).scale(self.C0k/self.d1); Yp = (jet(T['y2'])*iE).scale(self.C0k/self.d2)
        # frozen factors
        RR = J2(ONE, -dsr, 2*c*w*dvr, -ddr*X, Z, 2*c*ddr*(1-2*Jv)); iR = RR.inv(); iR2 = iR*iR
        sr = J2(ONE, ds*X, Z, -dd, Z, Z); vr = J2(ONE, Z, dv*w, Z, Z, -dd); sr2, vr2 = sr*sr, vr*vr
        g1, g2 = A*iR2, B*iR2; ga = F1*vr2*iR2; gb = (F12*vr2*sr2*iR2).scale(s*v); gc = F2*sr2*iR2
        h1, h2, fa, fb, fc = g1.v[0], g2.v[0], ga.v[0], gb.v[0], gc.v[0]
        cr = fb/fa; sch = fc-fb*cr; det = fa*sch
        ok = bool(h1 > 0) and bool(h2 > 0) and bool(fa > 0) and bool(sch > 0) and bool(LB2.v[0] > 0) and bool(det > 0)
        if not ok: return None
        e1, e2 = (1/h1).sqrt(), (1/h2).sqrt(); E = (e1, e2); sfa, ssc, sdt = fa.sqrt(), sch.sqrt(), det.sqrt()
        lb = LB2.v[0].sqrt(); LB = J2(lb, LB2.v[1]/(2*lb), LB2.v[2]/(2*lb), None, None, None); iLB = J2(1/lb, -LB.v[1]/sq(lb), -LB.v[2]/sq(lb), None, None, None)
        near = bool(j0 >= arb("0.5")); wj = J2(w, Z, -d0*v, None, None, None); vj = J2(v, Z, d0*w, None, None, None)
        zs = [[], []]                                                          # d_{z_i} om^B/(R_base L) as first-order jets
        if near:
            for Y in (Yf, Yp):
                for i in (0, 1):
                    q = mul1(wj, Y.d(i))
                    if i == 1: q = add1(q, mul1(vj, Y).scale1(-2*d0))
                    zs[i].append(mul1(q, iLB).scale1(1/hull(Rlo, Rhi)))
            R_ = hull(Rlo, Rhi); kn = d0*w*(2*Yf.v[0]-Yp.v[0])/(R_*lb)
        else:
            R_ = hull(Rlo, Rhi); SEP = J2(R_, x_1, c*j_2, x_11, Z, c*j_22); iw = J2(1/w, Z, d0*v/sq(w), None, None, None)
            for W in (Wf, Wp):
                for i in (0, 1):
                    q = add1(mul1(SEP.d(i), W).scale1(arb(2)), mul1(SEP, W.d(i))); zs[i].append(mul1(mul1(RR, q), mul1(iLB, iw)))
            kn = d0*R_*(2*Wf.v[0]-Wp.v[0])/(w*lb)
        k = (2*dv/sfa, (-ds-cr*(2*dv))/ssc)
        Pg = possq(k[0])+possq(k[1])-possq(kn); Pa = 1/(fa+fc)-possq(kn); cand = [lo(Pg), lo(Pa)]
        if Psep is not None: cand.append(lo(Psep))
        Plo = max(cand, key=lambda z: float(z)); Phi = hi(Pg) if Psep is None else amin(hi(Pg), hi(Psep))
        def ortho(b0, b1, b2, wt): return (b0/fa*wt, (b1-cr*b0)/sdt*wt, (b2-2*cr*b1+sq(cr)*b0)/sch*wt)
        K0 = Z; fk = Z; dK = Z; Kc = []
        for i in (0, 1):
            b1, b2 = zs[i]
            ka = add1(mul1(ga, b1).scale1(v), mul1(gb, b2).scale1(s)).scale1(arb("0.5")); kb = add1(mul1(gb, b1).scale1(v), mul1(gc, b2).scale1(s)).scale1(arb("0.5"))
            pr = lambda p, q: (E[i]*p/sfa, E[i]*(q-cr*p)/ssc)
            ki = pr(ka.v[0], kb.v[0]); K0 += possq(ki[0])+possq(ki[1]); Kc.append(ki)
            for m in (0, 1):
                rw = pr(ka.v[1+m], kb.v[1+m]); dK += possq(rw[0]*E[m])+possq(rw[1]*E[m])
            m0, m1, m2 = ortho(ga.v[1+i], gb.v[1+i], gc.v[1+i], E[i])
            fk += possq(m0*k[0]+m1*k[1]+2*kn*ki[0])+possq(m1*k[0]+m2*k[1]+2*kn*ki[1])
        rh = hi(fk).sqrt()/2
        def dsz(sl, wt):
            z0, z1, z2 = ortho(ga.v[sl], gb.v[sl], gc.v[sl], wt); return possq(z0)+2*possq(z1)+possq(z2)+possq(wt*g1.v[sl]/h1)+possq(wt*g2.v[sl]/h2)
        D1 = hi(dsz(1, e1)+dsz(2, e2)).sqrt(); D2 = hi(dsz(3, 1/h1)+2*dsz(4, e1*e2)+dsz(5, 1/h2)).sqrt()
        G = D1*arb("1.5"); Kn2 = 2*hi(K0); Sp = 2*D2+2*G*G+2*Kn2; Bm = 2*((2*hi(dK)).sqrt()+2*G*Kn2.sqrt()); Rm = (17*Sp*Sp+4*Bm*Bm).sqrt()
        loss = hi(4*rh+(12*hi(K0)+2*Rm)/ell)
        res = dict(P=Plo, Phi=Phi, r=hi(rh), K2=hi(K0), Riem=hi(Rm), loss=loss, ratio=(hi(loss/(ell*Plo)) if Plo > 0 else None))
        if detail: res.update(R=R_, d0=d0, scale2=(sq(R_/d0) if d0 > 0 else None), D1=D1, D2=D2, kn=kn, s=s, v=v, near=near)
        return res
def scale1(a, c): return J2(*(None if p is None else p*c for p in a.v))
J2.scale1 = scale1
