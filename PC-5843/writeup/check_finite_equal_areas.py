"""Certify the finite-cover discriminant and the fully rational equal-spin example."""
from itertools import combinations
from math import isqrt

import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_homogeneous_sizes import gravity_modes, matter_modes
from check_page_area import direct_quadrature


def quartic(d, total, pair, spin):
    area = pair - 2*spin
    quadratic = (2 + (4*total+3*spin)*d
                 + (2*total**2 + total*spin - pair)*d**2)
    return quadratic**2 + 4*area*(2*total+spin+2)*d**3*(1+total*d)


def symbolic_checks():
    d, S, P, j, y = sp.symbols('d S P j y')
    I = j**2 + 2*(1+S)*j - P
    k, b = 2+2*d*S, 6+2*d*S
    H = 3+4*d*S+d*d*(S*S+P)
    Z = 1+2*d*S+d*d*(S*S+P)+d**3*I
    ell = 1+d*(S+j)
    F = ((b*b*y-k*k)*ell**2 - 16*H*y*ell + Z*(b*y-k)**2
         + 4*H*H*y*(1-y))
    f = sp.Poly(sp.cancel(F/(4*d)), y)
    a, b1, c = f.all_coeffs()
    assert sp.expand(sp.discriminant(F,y)-4*(b*ell-2*H)**2*quartic(d,S,P,j))==0
    assert sp.expand(c-(1+d*S)**2*(d-1)*(2*j+d*I))==0
    assert sp.expand(sp.diff(a,d).subs(d,0)-3*P)==0
    assert sp.expand(f.as_expr().subs(d,0)-2*j*(3*y-1))==0
    assert sp.degree(f.eval(1),d)==2 and sp.degree(f.diff().eval(1),d)==3
    assert sp.degree(a,d)==4
    assert sp.expand(b*ell-2*H-2*d*(3*j+(S*j-P)*d))==0
    assert sp.factor((b*ell-2*H).subs(d,-2*j/I) + 4*j*j*(3*I-2*(S*j-P))/I**2)==0
    assert sp.factor(b1.subs(d,-1/S)*(-4/S)-(4*(-j/S)-2*P/S**2)**2)==0

    t, A, C, x, z = sp.symbols('t A C x z', positive=True)
    reciprocal = ((2*t*t+(4*S+3*j)*t+2*S*S+S*j-P)**2
                  +4*(P-2*j)*(2*S+j+2)*(t+S))
    assert sp.cancel(t**4*quartic(1/t,S,P,j)-reciprocal)==0
    discriminant = sp.discriminant(reciprocal.subs({S:C-1,P:A+2*j}),t)
    positive = (z*(32*z*z-9*x*z+27*x*x) + (84*z*z-48*z+256)
                +108*z*z/x +45*x*z+288*x+81*x*x)
    expr = discriminant/(-4096*A*A*(2*C+j)**2*C**3*j**3)
    assert sp.cancel(expr.subs(A,z*C*j).subs(j,x*C)-positive)==0
    assert sp.discriminant(32*z*z-9*x*z+27*x*x,z)<0
    assert sp.discriminant(84*z*z-48*z+256,z)<0
    print('Exact angular discriminant, polynomial content tests, degrees at '
          'infinity and strict genus-one discriminant certificate passed.')


def rational_example():
    from fractions import Fraction
    d = sp.symbols('d')
    q, j = sp.Rational(3,2), sp.Rational(5,2)
    S, P, I = 3*q, 3*q*q, 8*q**3
    N = 9801*d**4+9558*d**3+3321*d**2+408*d+16
    approx = 99*d*d+sp.Rational(531,11)*d+sp.Rational(6660,1331)
    assert sp.expand(4*quartic(d,S,P,j)-N)==0
    assert sp.expand(1331**2*(approx**2-N)-896*(148467*d+17869))==0
    shifted = sp.Poly(sp.expand(1331**2*(N-(approx-1/sp.Integer(1331))**2)).subs(d,d+505),d)
    assert all(v>0 for v in shifted.all_coeffs())
    assert sp.factor(2*d*(3*j+(S*j-P)*d))==3*d*(3*d+5)
    squares=[]
    for degree in range(1,505):
        value = ((9801*degree+9558)*degree+3321)*degree**2+408*degree+16
        if isqrt(value)**2==value:
            squares.append((degree,isqrt(value)))
    assert squares==[(1,152)]
    assert (P-2*j, I/(2*j), P+I)==(sp.Rational(7,4), sp.Rational(27,5), sp.Rational(135,4))
    assert gravity_modes(Fraction(4))==[] and matter_modes(Fraction(4))==[]
    print('Rational T=2: no squares above 504, integer squares through 504:', squares,
          '; spherical and hyperbolic squared volumes:',P-2*j,P+I,
          '; nonradial gravitational/matter resonance lists both empty.')


def integrated_fixtures():
    worst=mp.mpf(0)
    for entries in [('2','2','2'),('1.5','1.55','1.51'),('2.07','2.7','3.1')]:
        u=list(map(mp.mpf,entries))
        a=1/(sum(u)-2)
        k=[3*a*ui-1-2*a for ui in u]
        vol, q, _, _=direct_quadrature(a,a,k,32)
        angular=intrinsic_angular_charges(a,a,k,36)
        j=-sum(angular[:,0]); total=sum(q)
        pair=sum(v*w for v,w in combinations(q,2))
        prod=mp.fprod(v+w for v,w in combinations(q,2))
        for degree in (1,2,13):
            k0=2+2*degree*total; b=k0+4
            H=3+4*degree*total+degree**2*(total**2+pair)
            Z=mp.fprod(1+degree*(v+w) for v,w in combinations(q,2))
            ell=1+degree*(total+j)
            # Evaluate the actual pair of angular equations by a numerical
            # Sylvester determinant. Recover its quadratic coefficients from
            # three evaluations, with no use of the symbolic discriminant.
            def resultant(m):
                D=mp.sqrt(Z);E=H/D
                row1=[-(k0+b*m),4*E*m,k0-b*m]
                row2=[D*(1+m),-2*ell,D*(1-m)]
                return mp.det(mp.matrix([row1+[0],[0]+row1,row2+[0],[0]+row2]))/4
            c=resultant(0);u1=resultant(1)-c;u4=resultant(2)-c
            a2=(u4-4*u1)/12;b1=u1-a2
            disc=b1*b1-4*a2*c
            target=4*(b*ell-2*H)**2*quartic(degree,total,pair,j)
            worst=max(worst,abs(disc-target)/(1+abs(target)))
        worst=max(worst,abs(vol**2-(pair-2*j)),abs(prod-(j**2+2*(1+total)*j-pair)))
    assert worst<mp.mpf('1e-52')
    print('Three direct five-dimensional measurements and nine numerical '
          'Sylvester determinants, maximum discrepancy:',mp.nstr(worst,9))


if __name__=='__main__':
    mp.mp.dps=75
    symbolic_checks()
    rational_example()
    integrated_fixtures()
