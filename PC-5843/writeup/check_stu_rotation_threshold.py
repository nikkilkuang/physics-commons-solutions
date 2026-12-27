"""Universal STU bound on the negative rotation threshold and the electric ambiguity width."""

import mpmath as mp
import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq

from check_rotation_electric_inverse import polynomial_bounds


def algebra():
    z,v,A,B,D = sp.symbols('z v A B D',positive=True)
    C = 2*v*sp.sqrt(z*(1+z))
    s = sp.sqrt((1+z)/z)
    disc = sp.sqrt(D+C*C)
    y = (A*C+B*disc)/D
    f = s*y
    assert sp.simplify(f.diff(v)-2*(1+z)*(A+B*C/disc)/D) == 0
    A = 3+4*z
    D = B*B-A*A
    assert sp.simplify((C/sp.sqrt(D+C*C)).diff(z)*(D+C*C)**sp.Rational(3,2)
                       - (D*C.diff(z)+4*A*C)) == 0
    # Check the unsquared speed reconstruction by its quadratic, exactly.
    A,B,C,D = sp.symbols('A B C D',positive=True)
    y = (A*C+B*sp.sqrt(B*B-A*A+C*C))/(B*B-A*A)
    assert sp.expand((B*B-A*A)*(B*B-A*A)*((B*B-A*A)*y*y-2*A*C*y-C*C-B*B)).cancel() == 0
    x1,x2,x3,r = sp.symbols('x1 x2 x3 r',positive=True)
    h = x1*x2+x2*x3+x3*x1
    u = x1+x2+x3
    assert sp.factor(2/(1-(x1*x1+x2*x2+x3*x3)/u**2)-u**2/h) == 0
    k = r+1/r
    # The derivative of 4u-h^2 on the ordered two-largest-reciprocals slice.
    s0 = sp.Symbol('s0',positive=True)
    assert sp.factor((2*s0*s0-k*s0-(k*k-4)).subs(s0,r)-(1-1/r**2)) == 0
    print("Scaled angular direction, monotone mixed derivative, normalized charge identity "
          "and ordered-slice endpoint sign are exact.")


def critical_coefficients(h,u,c):
    return np.array([-h/8,-u,-1.5*(h*(c+u)+6),-4*(c*u+4*h),
                     -2*(3*c*c*h+4*c*h*u-6*c+4*h*h-8*u),
                     48*h*(c+u),-8*h*(c+u)*(c*c-4*h)])


def speed(w,c,h,u):
    J = c+w*w/4
    return ((3*w+4*h)*J+4*u*(h+w))/(w*np.sqrt(J*J-4*(h+w)))


def critical_direction(h,u):
    def maximizer(c):
        derivative = np.polyder(critical_coefficients(h,u,c))
        bound = 1.0
        while np.polyval(derivative,bound) > 0:
            bound *= 2
        return brentq(lambda x: np.polyval(derivative,x),0,bound,xtol=2e-14)
    def peak(c):
        return np.polyval(critical_coefficients(h,u,c),maximizer(c))
    low = 2*np.sqrt(h)
    high = low+1
    while peak(high) > 0:
        high += high-low
    c = brentq(peak,low,high,xtol=2e-14)
    w = maximizer(c)
    return (1-speed(w,c,h,u))/2,4*(u+c),w


def regular_curve(z,B,h,u):
    A = 3+4*z
    C = 2*(u/np.sqrt(h))*np.sqrt(z*(1+z))
    D = B*B-A*A
    disc = np.sqrt(D+C*C)
    y = (A*C+B*disc)/D
    Cp = (u/np.sqrt(h))*(1+2*z)/np.sqrt(z*(1+z))
    yp = (4*y+Cp)*(A*y+C)/(B*disc)
    radial = np.sqrt((1+z)/z)
    f = radial*y
    fp = radial*(yp-y/(2*z*(1+z)))
    normalized = f-h**1.5/(8*z*z)
    derivative = fp+h**1.5/(4*z**3)
    return 4*u+8*np.sqrt(h)*normalized,derivative


def threshold_certificate():
    w,c = sp.symbols('w c')
    h = u = sp.Rational(7,2)
    J = c+w*w/4
    D = J*J-4*(h+w)
    N = (3*w+4*h)*J+4*u*(h+w)
    H = 2*D*(w*N.diff(w)-N)-w*N*D.diff(w)
    resultant = sp.Poly(sp.resultant(H,H.diff(w),w),c)
    assert resultant.count_roots(0,sp.oo) == 1
    cbox = tuple(sp.Rational(k,10**14) for k in (403263981230848,403263981230850))
    wbox = tuple(sp.Rational(k,10**10) for k in (7028850155,7028850158))
    assert resultant.eval(cbox[0])*resultant.eval(cbox[1]) < 0
    assert polynomial_bounds(H.diff(w).subs(w,wbox[0]),[c],[cbox])[0] > 0
    assert polynomial_bounds(H.diff(w).subs(w,wbox[1]),[c],[cbox])[1] < 0
    assert polynomial_bounds(D,[c,w],[cbox,wbox])[0] > 0
    for magnitude,sign in ((131,1),(132,-1)):
        assert polynomial_bounds(sign*(N*N-(1+2*magnitude)**2*w*w*D),[c,w],[cbox,wbox])[0] > 0
    print("For reciprocal scalars (1/2,1,2), exact rational bounds give -132 < R_cusp < -131.")


def independent_checks():
    mp.mp.dps = 65
    worst = mp.mpf(0)
    for B in (5,81,257,1025):
        for h,u in ((3,3),(3.5,3.5),(5.25,5.25),(7.1,10.7)):
            hmp,ump = mp.mpf(h),mp.mpf(u)
            def from_slope(z):
                w = hmp/z
                p = hmp+w
                D = B*B*w*w-(hmp+3*p)**2
                J = (4*ump*p*(hmp+3*p)+2*B*w*mp.sqrt(p*(D+4*ump*ump*p)))/D
                return 4*(ump+J)-w*w
            for part in ('0.001','0.1','0.5','0.9'):
                z = (B-3)*mp.mpf(part)/4
                e,derivative = regular_curve(float(z),B,h,u)
                exact = from_slope(z)
                alternate = mp.diff(from_slope,z)/(8*mp.sqrt(hmp))
                worst = max(worst,abs(e-exact)/(1+abs(exact)),
                            abs(derivative-alternate)/(1+abs(alternate)))
    assert worst < mp.mpf('2e-12')
    print("Independent reconstruction of energies and slopes at 64 points: largest scaled error",
          mp.nstr(worst,5))

    B = 1025
    widths = []
    for x in (1.0,1.25,1.6,2.0,3.0,4.0):
        h = u = 1+x+1/x
        zmax = (B-3)/4
        # Bracket the two folds without differentiating the critical-point polynomial.
        grid = np.linspace(1e-3,zmax-1e-3,1200)
        ds = regular_curve(grid,B,h,u)[1]
        roots = [brentq(lambda z:regular_curve(z,B,h,u)[1],left,right)
                 for left,right,dl,dr in zip(grid[:-1],grid[1:],ds[:-1],ds[1:],strict=True)
                 if dl*dr < 0]
        assert len(roots)==2
        z1,z2 = roots
        emax = regular_curve(z1,B,h,u)[0]
        emin = regular_curve(z2,B,h,u)[0]
        width = quad(lambda z:-regular_curve(z,B,h,u)[1],z1,z2,epsabs=1e-12)[0]
        assert abs(width-(emax-emin)/(8*np.sqrt(h))) < 2e-13
        # Evaluate the physical speed directly at each extremum, and the degree-six
        # derivative independently, to distinguish the two fold branches.
        for z,e in ((z1,emax),(z2,emin)):
            w,c = h/z,e/4-u
            co = critical_coefficients(h,u,c)
            assert abs(speed(w,c,h,u)-B)/B < 3e-11
            assert abs(np.polyval(co,w))/np.polyval(np.abs(co),w) < 2e-11
        widths.append(width)
    assert all(a>b>0 for a,b in zip(widths[:-1],widths[1:],strict=True))
    print("Six normalized widths from independent fold evaluations and quadrature at R=-512:",
          [round(v,9) for v in widths])
    root = brentq(lambda x: -critical_direction(1+x+1/x,1+x+1/x)[0]-128,1,3)
    assert 1.94 < root < 1.95
    print("Numerical reciprocal-pair transition at R=-128: s =",format(root,'.12g'))


if __name__ == '__main__':
    algebra()
    threshold_certificate()
    independent_checks()
