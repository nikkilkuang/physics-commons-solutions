"""Exact interval bounds for a charge rectangle and the explicit joint STU germs."""

from fractions import Fraction as F
from math import isqrt

import mpmath as mp
import sympy as sp

from check_hopf_stu import gravitational_quartic


def integer_evaluator(poly, n, j):
    denominator, integral = sp.Poly(poly, n, j).clear_denoms(convert=True)
    evaluate = sp.lambdify((n, j), integral.as_expr(), 'math')
    return lambda order, degree: F(evaluate(order, degree), int(denominator))


def neutral_coefficients(a, n, j):
    S = 1+2*a
    L = a*j*(j+1)
    v = L-n*n
    M = v*v-S*n*n/3
    B = v*v+(1-4*L)*v-L
    grav = gravitational_quartic(v, L, 0, S)
    # D as the sum of the four monomials 1, r, r², h, each times its coefficient.
    return (
        grav*M*M,
        -8*grav*n**4/3-24*L*L*M*M+sp.Rational(8,3)*B*B*M,
        64*L*L*n**4,
        -sp.Rational(32,3)*B*B*n*n,
    )


def uniqueness_rectangle():
    n, j = sp.symbols('n j')
    a = sp.Rational(1,4)
    c0, c1, c2, c3 = neutral_coefficients(a, n, j)
    ref = sp.Rational(2,72**2)
    functions = [integer_evaluator(u,n,j) for u in
                 (c0+ref*c1+ref*ref*c2,c1+2*ref*c2,c2,c3)]
    eps = F(1,100)
    dr = (eps/2+6*eps**2)/36
    dh = (eps/16+5*eps**2/4+10*eps**3)/216
    rs = F(ref)+dr
    kappa_low = (1-a)**3*(1+3*a)/3-96*dh-12*rs*(1-a*a)-36*rs*rs
    assert kappa_low>F(23,100)
    assert F(17,25)**2<(F(3,2)-F(1,12)-2*eps)/3
    assert (F(3,2)+F(1,12)+eps)/3<F(73,100)**2
    # Signed sums of sqrt(g_i) stay separated from the half-integer lattice.
    assert 2*F(17,25)-F(73,100)>F(5,8)
    assert 2*F(73,100)-F(17,25)<F(7,8)
    assert 3*F(17,25)>2 and 3*F(73,100)<F(19,8)
    bounds=[]
    for degree in range(1,160):
        L=F(degree*(degree+1),4)
        for order in range(1,83):
            if abs(L-order**2)>F(9,8)*(degree+1)+3:
                continue
            val,linear,quad,cubic=[f(order,degree) for f in functions]
            assert val
            ratio=(abs(linear)*dr+abs(quad)*dr*dr+abs(cubic)*dh)/abs(val)
            bounds.append((ratio,order,degree))
    ratio,order,degree=max(bounds)
    assert len(bounds)==348 and (order,degree)==(2,4) and ratio<F(4,25)
    print("All",len(bounds),"rational rectangle tests pass. Largest ratio",ratio,
          "at (n,j) =",(order,degree),"; discriminant lower bound",kappa_low)


def joint_seed_checks():
    n,j=sp.symbols('n j')
    a=sp.Rational(1,20)
    S=1+2*a
    X=sp.Rational(49,100)
    r=(3*X-S)**2/24
    L=a*j*(j+1)
    v=L-n*n
    B=v*v+(1-4*L)*v-L
    Q=gravitational_quartic(v,L,0,S)
    even=(Q-24*r*L**2)*(v*v-(2*S/3-X)*n*n)+sp.Rational(8,3)*r*B*B
    roots=[]
    f=integer_evaluator(even,n,j)
    count=0
    # The largest slope for the first three chosen negative-sign seeds is 58/13.
    for order in range(1,501):
        # (386), S=11/10, sum sqrt(g_i)<2. Integer square-root bracketing
        # keeps the enumeration exact. For degree <= 58 order/13 and
        # order>=1, sqrt(L)<order+1, so |L-order²|<=2*order+21/5.
        lower=20*order**2-40*order-84
        upper=20*order**2+40*order+84
        jmin=max(0,(isqrt(max(0,1+4*lower))-1)//2)
        jmax=min((58*order)//13,(isqrt(1+4*upper)-1)//2)
        for degree in range(jmin,jmax+1):
            count+=1
            if not f(order,degree):
                roots.append((order,degree))
    assert roots==[(1,0)]
    # At n>=501 the smallest possible n²-L beats (386) throughout the cone.
    low=sp.Rational(4,845)*n*n-sp.Rational(29,130)*n-2*n-sp.Rational(21,5)
    s=sp.symbols('s')
    assert all(z>0 for z in sp.Poly(low.subs(n,501+s),s).all_coeffs())
    for order,degree in [(1,2),(15,65),(195,870)]:
        assert 20*order**2-14*order==degree*(degree+1)
    print("For degrees <= 58 n/13 the exact complementary determinant has only the radial (1,0) through n=500:",count,"tested pairs. The remaining tail has a positive polynomial bound.")


def numerical_cross_check():
    # Direct three-row determinants at four rational rectangle corners. Use an
    # orthonormal species basis instead of reducing to the invariant polynomial.
    mp.mp.dps=55
    a=mp.mpf(1)/4
    basis=mp.matrix([[1/mp.sqrt(2),1/mp.sqrt(6)],[-1/mp.sqrt(2),1/mp.sqrt(6)],
                     [0,-2/mp.sqrt(6)]])
    n,j=sp.symbols('n j')
    f=[integer_evaluator(co,n,j) for co in neutral_coefficients(sp.Rational(1,4),n,j)]
    worst=mp.mpf(0)
    for z1 in (-1,1):
        for z2 in (-1,1):
            k1=F(1,12)+F(z1,100)
            k2=F(z2,100)
            ci=[ki/6 for ki in [k1,k2,-k1-k2]]
            c=mp.matrix([mp.mpf(u.numerator)/u.denominator for u in ci])
            for order,degree in [(2,4),(14,29),(79,157)]:
                L=a*degree*(degree+1)
                p=-order**2;v=L+p;S=1+2*a
                B=p*p+(1-2*L)*p-3*L**2
                z=mp.matrix(3)
                z[0,0]=gravitational_quartic(v,L,mp.mpf(0),S)-24*mp.fdot(c,c)*L**2
                v_c=basis.T*c
                matter=(v*v+S*p/3)*mp.eye(2)-4*p*basis.T*mp.diag(c)*basis
                for i in range(2):
                    z[0,1+i]=-8*B*v_c[i]
                    z[1+i,0]=B*v_c[i]/3
                    for h in range(2):
                        z[1+i,1+h]=matter[i,h]
                r=sum(zq*zq for zq in ci)
                expected=sum(evaluate(order,degree)*val for evaluate,val in
                             zip(f,[1,r,r*r,sum(zq**3 for zq in ci)]))
                value=mp.mpf(expected.numerator)/expected.denominator
                worst=max(worst,abs(mp.det(z)-value)/(1+abs(value)))
    assert worst<mp.mpf('1e-48')
    print("Independent original three-row determinants at the four corners, maximum scaled error",mp.nstr(worst,5))


if __name__=='__main__':
    uniqueness_rectangle()
    joint_seed_checks()
    numerical_cross_check()
