"""Independent test (reviewer G) of B3 items 4-5 with a theta-dependent jump of qbar at r=R and critical points ON r=R (order 1 and 2, on and off the equator).
Chart w (Lemma B.1): outside w=Z, q=|dZ|^2, b=rho (flat).  Inside qbar=e^{2s}|dw|^2, b=x(1+g E), E=1-|w|^2/R^2, s=log(1+gE)+x^2 E k, w=x+iz,
with g,k arbitrary smooth functions of (x^2,z): tangential parts agree on r=R, normal derivatives of s and b jump, alpha=0 on the axis.
rhobar=Re h(w), h holomorphic.  Identity to be tested (Lemma 2.3 + item 5), a<|w|:
  flux(inf)-flux(a)-Int(e^U Rbar dV+2|dU|^2dx)-2 oint_{r=R} e^U(H_in-H_out)dA = 8 pi^2 Sum k rhobar(x_i).
"""
import sympy as sp, numpy as np
r, t = sp.symbols('r t', positive=True); x, z = r*sp.sin(t), r*sp.cos(t); w = x+sp.I*z; R = 1
def lap(F): return sp.diff(F, r, 2)+sp.diff(F, r)/r+sp.diff(F, t, 2)/r**2
def g2(F): return sp.diff(F, r)**2+sp.diff(F, t)**2/r**2
def reim(coef):                                    # h=sum c_n w^n ; Re h and |h'|^2 as real expressions; w = r e^{i(pi/2-t)}
    ps = sp.pi/2-t; re = 0; dr = 0; di = 0
    for n, c in coef.items():
        a, b = sp.re(c), sp.im(c); re += r**n*(a*sp.cos(n*ps)-b*sp.sin(n*ps))
        dr += n*r**(n-1)*(a*sp.cos((n-1)*ps)-b*sp.sin((n-1)*ps)); di += n*r**(n-1)*(a*sp.sin((n-1)*ps)+b*sp.cos((n-1)*ps))
    return re, dr**2+di**2
def test(name, coef, crit, g, k, a, n=80):
    rb, hp2 = reim(coef); E = 1-r**2; bi = x*(1+g*E); si = sp.log(1+g*E)+x**2*E*k
    def pieces(b, s):
        U = sp.log(rb)-sp.log(b); dens = 2*sp.pi*rb*(-2*lap(s)-2*lap(b)/b+2*g2(U))*r
        al = U+s-sp.log(hp2)/2; Xr = 4*sp.diff(U, r)-2*sp.diff(al, r)+2*al*sp.diff(rb, r)/rb
        H = 1/r+sp.diff(s, r)+sp.diff(b, r)/b
        return [sp.lambdify((r, t), q, 'numpy') for q in (dens, 2*sp.pi*rb*Xr*r, H)]
    di, fi, Hi = pieces(bi, si); do, fo, Ho = pieces(x, sp.Integer(0))
    X, W = np.polynomial.legendre.leggauss(n); th = (X+1)*np.pi/2; wt = W*np.pi/2
    # near the axis the quotients are 0/0 only in floating point; Gauss nodes avoid the axis
    rr = a+(X+1)*(1-a)/2; wr = W*(1-a)/2; Rg, Tg = np.meshgrid(rr, th, indexing='ij')
    Vin = wr@(di(Rg, Tg)*np.ones_like(Rg))@wt
    ta = (X+1)/2; wta = W/2; Rg, Tg = np.meshgrid(1/ta, th, indexing='ij'); Vout = (wta/ta**2)@(do(Rg, Tg)*np.ones_like(Rg))@wt
    Fa = (fi(a*np.ones_like(th), th))@wt; Fi = fo(1e5*np.ones_like(th), th)@wt
    rbf = sp.lambdify((r, t), rb, 'numpy'); one = np.ones_like(th); eUb = rbf(one, th)            # e^U b = rhobar
    J = 2*(2*np.pi*eUb*(Hi(one, th)-Ho(one, th)))@wt
    lhs = Fi-Fa-Vin-Vout-J; rhs = 0
    for (rad, tt, kk) in crit: rhs += 8*np.pi**2*kk*float(rbf(np.array(rad), np.array(tt)))
    mn = rbf(*np.meshgrid(np.linspace(a, 3, 200), np.linspace(.01, np.pi-.01, 200))).min()
    hv = [float(sp.sqrt(hp2.subs({r: rad, t: tt})).evalf()) for (rad, tt, kk) in crit]
    print(f'{name:34s} lhs {lhs:.8f}  8pi^2 Sum k rhobar {rhs:.8f}  diff {lhs-rhs:.1e}   (jump term {J:.4f}, bulk {Vin+Vout:.4f}, flux(a) {Fa:.4f}, min rhobar {mn:.3f}, |h\'(x_i)| {max(hv+[0]):.0e})')
Q = sp.Rational
g1 = Q(3, 5)+Q(1, 2)*z-Q(1, 3)*x**2; k1 = Q(1, 2)-Q(4, 5)*z; g2_ = -Q(2, 5)+Q(3, 10)*z**2+Q(2, 5)*z; k2 = 1+z
for n in (60, 110):
    print('Gauss points per direction', n)
    for nm, g, k in (('A', g1, k1), ('B', g2_, k2)):
        test(nm+': k=1 on the equator', {1: sp.Integer(1), -1: sp.Integer(1)}, [(1., np.pi/2, 1)], g, k, .6, n)
        test(nm+': k=2 on the equator', {1: sp.Integer(1), -1: sp.Integer(2), -3: -Q(1, 3)}, [(1., np.pi/2, 2)], g, k, .7, n)
        y = Q(1, 5); test(nm+': k=1 off the equator, z=0.2', {1: sp.Integer(1), -1: 1-4*y**2, -2: sp.I*y}, [(1., float(sp.acos(y)), 1)], g, k, .6, n)
        test(nm+': no critical point', {1: sp.Integer(1), -1: Q(1, 5)}, [], g, k, .6, n)
