"""Exact full-interval sign certificate for the breaking mode at any finite k>1."""
from math import comb

import sympy as sp


def check_family():
    x, h = sp.symbols('x h', real=True)
    A = 1-h*x
    # h = 1-k^-2. The constant angular measure is divided out.
    B = A**2/(4*(1-h))
    b2 = 3*(1-h)**2/A**4
    Ix = 4*(1-h)*x*(1-x)/A**2
    Ipsi = (1-h)*A/x
    Y = x*sp.exp(-h*x)
    lap = sp.diff(Ix*sp.diff(Y,x),x)-4*Ipsi*Y
    assert sp.simplify(lap+4*(1-h)**2*(1+A**-2)*Y) == 0
    assert sp.factor(sp.diff(Ix*sp.diff(B,x),x)+2-8*B*b2/3) == 0
    grad2 = Ix*sp.diff(Y,x)**2+4*Ipsi*Y**2
    reduced = 9*B*grad2-6*Y**2-sp.Rational(9,4)*B/b2*lap**2
    P = 3*(3*x*A**2*(1-x+A)-2*x**2-(1-h)*A**2*(1+A**2)**2*x**2)
    assert sp.simplify(reduced*sp.exp(2*h*x)-P) == 0

    # Exact polynomial times order-11 Taylor expansion. Integrate in x.
    order = 11
    taylor = sum((-2*h*x)**n/sp.factorial(n) for n in range(order+1))
    integrated = sum(c*h**j/(i+1) for (i,j),c in sp.Poly(P*taylor,x,h).terms())
    assert integrated.subs(h,0) == 0
    scaled = sp.Poly(sp.expand(integrated/h),h)
    degree = scaled.degree()
    bernstein = [sum(scaled.nth(j)*sp.Rational(comb(i,j),comb(degree,j))
                     for j in range(i+1)) for i in range(degree+1)]
    assert degree == 17 and min(bernstein) == sp.Rational(394252,70945875)
    # |P| <= 3 (6+2+4) = 36; the remainder after division by h is uniform.
    error = 36*2**(order+1)/sp.factorial(order+1)
    assert error == sp.Rational(16,51975)
    assert min(bernstein)-error > sp.Rational(1,200)
    print('Integral/h is at least',min(bernstein),'-',error,'> 1/200 for all 0<h<=1.')


def check_conformal_variation():
    # Integrate by parts only in the last step; use independent symbols for
    # Re(w*Delta w), |grad w|^2, |Delta w|^2 and |w|^2.
    B,b,s,w,dw,g2=sp.symbols('B b s w dw g2',nonzero=True,real=True)
    ell = (2+6*s/b**2)*w-3*dw/(4*b**2)
    Q = -3*B*g2+(-18+48*s*B+32*B*b**2)*w**2-4*B*b**2*(ell-4*w)**2
    flat = sp.expand(Q.subs(s,0))
    cross = flat.coeff(dw,1)
    assert sp.factor(cross+12*B*w) == 0
    lapB = -2+sp.Rational(8,3)*B*b**2
    after_parts = flat-cross*dw+12*B*g2-6*lapB*w**2
    assert sp.expand(after_parts-(9*B*g2-6*w*w-sp.Rational(9,4)*B/b**2*dw**2)) == 0
    print('Conformal constrained variation and integration by parts verified.')


if __name__ == '__main__':
    check_conformal_variation()
    check_family()
