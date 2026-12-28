"""Enclosures of the base functions G_ab, H_1, H_2 (and P) and of their derivatives on boxes of D.

For every base function f(z,t):  three evaluations of the raw metric formulas in Taylor arithmetic
  (i)   at the centre z_c with thin t_m               (all Taylor coefficients of degree < D),
  (ii)  at z_c with t in the ball T, one t-derivative (mean value theorem in t for the same coefficients),
  (iii) on the whole box with t in the ball T         (degree D: Lagrange remainder).
"""
from rig import *
from ops_d import *
from tay import recenter

class Base:
    """jets of the eight base functions G_ab (a<=b), H_1, H_2 on a box  |z-z_c|<=h, |t-tm|<=dt.
       thin : at (z_c,tm), degree D-1
       der  : d/dt of the same Taylor coefficients, at z_c, valid for all t in T
       cen  : thin+(t-tm) der : the coefficients at z_c for all t in T
       box  : coefficients on the whole box for all t in T, degree D (Lagrange remainder in z)"""
    def __init__(self, zc, h, tm, T, dt, D, box=True):
        x, j = xj_jets(zc[0], zc[1], D-1)
        self.thin = base_list(frame_metric(x, j, params(tm, asqrt)))
        R = Ring(2, D-1, 1)
        xe = R.var(0, arb(XC)+arb(F33)*zc[0], one=arb(F33))
        je = R.var(1, arb(JC)+arb(F44)*zc[1], one=arb(F44))
        self.der = [f.part(1) for f in base_list(frame_metric(xe, je, params_jet(R, T)))]
        w = UNIT*dt
        self.cen = [Jet(f.R, [a+b*w for a, b in zip(f.c, g.c)]) for f, g in zip(self.thin, self.der)]
        if box:
            x, j = xj_jets(zc[0]+h[0]*UNIT, zc[1]+h[1]*UNIT, D)
            top = base_list(frame_metric(x, j, params(T, asqrt)))
            self.box = [recenter(c, t, h, UNIT, ZERO1) for c, t in zip(self.cen, top)]
    def geo_thin(self, d):
        return Geo(None, None, None, d, base=base_unlist([f.trunc(d) for f in self.thin]))
    def geo_box(self, d):
        return Geo(None, None, None, d, base=base_unlist([f.trunc(d) for f in self.box]))
    def geo_dt(self, d):
        """jets in (z1,z2,S), degree <=1 in S=t-t0, valid at z_c for every base value t0 in T"""
        R = Ring(2, d, 1)
        L = []
        for c, g in zip(self.cen, self.der):
            c = c.trunc(d); g = g.trunc(d)
            L.append(Jet(R, [(c if a[2] == 0 else g).c[c.R.pos[a[:2]]] for a in R.idx]))
        return Geo(None, None, None, d, base=base_unlist(L))

def P_center_box(z1c, z2c, h, t, D):
    """center jet (degree D-1) and top coefficients (degree D, box) of P at a thin parameter t"""
    p = params(t, asqrt)
    x, j = xj_jets(z1c, z2c, D-1)
    cen = P_raw(x, j, p)
    x, j = xj_jets(z1c+h[0]*UNIT, z2c+h[1]*UNIT, D)
    top = P_raw(x, j, p)
    return cen, top

def dtP_box(z1, z2, T):
    R = Ring(2, 0, 1)
    x = R.var(0, arb(XC)+arb(F33)*z1); j = R.var(1, arb(JC)+arb(F44)*z2)
    return P_raw(x, j, params_jet(R, T)).part(1).c[0]
