"""Uniform indicial inverse and finite-angular-band checks for the STU collar."""
from fractions import Fraction as F
from math import sqrt

import sympy as sp
import numpy as np
from scipy.special import eval_legendre
from numpy.polynomial.legendre import leggauss

from check_homogeneous_sizes import grav_polynomial


def coefficients(a, w, n, j):
    d=w/6
    z=a*j*(j+1)
    shift=z-n*n
    H=(shift**2*(shift-2*a)**2
       -F(2,3)*(1+2*a)*n*n*(5*shift**2+2*(2-3*a)*shift+2)
       +(1+2*a)**2*n**4)/48
    mixed=n**4-n*n+2*n*n*z-3*z*z
    grav=H-3*d*d*z*z
    common=shift*shift-n*n*(1+2*a)/3
    even,odd=common-4*d*n*n,common+4*d*n*n
    return grav,even,odd,mixed,grav*even+d*d*mixed*mixed/3


def all_orders():
    a=F(1,20)
    w=(1+2*a-3*(6*a-1)**2)/2
    d=w/6
    assert w==F(-37,200)
    disc=(1-a)**3*(1+3*a)/3-2*(1-a*a)*w*w-F(8,3)*w**3-w**4
    assert disc==F(441751239,1600000000) and 1-a+w>0 and 1-a-2*w>0
    assert coefficients(a,w,1,2)[2]==0
    target=F(1,40000)
    low=[coefficients(a,w,2,j) for j in range(5)]
    first=min(row[0]/2**8 for row in low)
    assert first>target
    # For n>=3 and z<=n²/4, |shift|>=3n²/4 and shift<=0.
    high=(F(81,256)*(1-F(176,243))-F(22,15)/3**6)/48-3*d*d/(16*3**4)
    assert high>F(1,1000)>target
    assert F(9,16)-F(49,100)/4>F(2,5)
    for n in range(2,32):
        for j in range(2*n+1):
            h,me,mo,b,det=coefficients(a,w,n,j)
            z=a*j*(j+1)
            original=a**4*grav_polynomial(1/a,n*n,j*(j+1))/144
            assert h==original-3*d*d*z*z
            assert h>target*n**8 and min(me,mo)>F(2,5)*n**4
            assert det>target*F(2,5)*n**12
    print("At (a,w)=(1/20,-37/200), kappa² =",disc,"and the order-one j=2 odd row vanishes.")
    print("Exact worst n=2 gravitational ratio:", first,
          "; all n>=3 lower bound:", high)
    print("Uniform h/n^8>1/40000, both Maxwell rows/n^4>2/5; determinant has a positive square.")


def resonance_surface():
    A,z,n,l=sp.symbols('A z n l')
    w=(1+2*A-3*(6*A-1)**2)/2
    g,me,mo,B,det=coefficients(A,w,n,sp.Symbol('j'))
    j=sp.Symbol('j')
    leading=sp.factor(sp.Poly(det,A).nth(8))
    # With c=d*(1,1,-2), d has leading term -9 A².
    assert sp.factor(leading-12*n*n*(-9)**3*j**2*(j+1)**2)==0
    assert sp.factor(sp.Poly(det.subs(j,0),A).nth(4)
                     -27*n**4*(n*n-1)**2)==0
    assert sp.factor(mo-((A*j*(j+1)-n*n)**2-n*n*(6*A-1)**2))==0
    assert sp.expand(mo.subs(A,0)-n*n*(n*n-1))==0
    print("The degree-eight and monopole degree-four coefficients of the even determinant"
          " are nonzero for n>=2; the odd polynomial has nonzero constant term.")


def angular_products():
    # Use independent quadrature to check the output band on products of zonal harmonics.
    # The exact selection rule follows from multiplying spherical polynomials.
    x,weight=leggauss(90)
    largest=0.
    for i,j in [(2,2),(4,6),(7,12),(15,19)]:
        product=eval_legendre(i,x)*eval_legendre(j,x)
        for k in range(i+j+1,i+j+8):
            coef=(2*k+1)*np.dot(weight,product*eval_legendre(k,x))/2
            largest=max(largest,abs(coef))
    assert largest<1e-11
    # A nonaxisymmetric quadratic harmonic has a trivial continuous SO(3) stabilizer.
    v1,v2,v3=sp.symbols('v1 v2 v3')
    J=sp.Matrix([[0,-v3,v2],[v3,0,-v1],[-v2,v1,0]])
    D=sp.diag(1,-1,0)
    assert sp.linsolve(list(J*D-D*J),(v1,v2,v3))=={(0,0,0)}
    print("Independent angular product check, largest out-of-band coefficient",
          f"{largest:.2e}","; the chosen quadratic has no continuous sphere rotation.")


if __name__=="__main__":
    all_orders()
    resonance_surface()
    angular_products()
