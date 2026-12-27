"""Rational intervals for edge resonances and exact scalar-independent tests."""
import numpy as np
import sympy as sp

from check_fixed_moduli_strength import A, e2, e3, determinant, gravitational_quartic, spectral_polynomial, triples
from check_positive_size_roots import symmetric


def universal(size, degree, order):
    one=sp.S.One
    j=sp.sympify(degree)
    n=sp.sympify(order)
    a=sp.sympify(size)
    ell=a*j*(j+1)
    return determinant(ell-n**2,ell,n,1+2*a,
                       (1-a)**2*(one/6-e2/2),(1-a)**3*(one/36-e2/8+3*e3/8))


def all_positive_coefficients(expr,variable,minimum):
    values=sp.Poly(expr.subs(variable,variable+minimum),variable).all_coeffs()
    return min(values)>=0 and max(values)>0 and values[-1]>0


def certified_endpoints():
    j=sp.Symbol("j")
    for size,order,minimum,pref,upper in [
        (j/(j+2),j+1,1,256*j**2*(j+1)**6/(j+2)**7,False),
        ((j+1)/(j-1),j,2,256*j**6*(j+1)**2/(j-1)**7,False),
        (j/(j-2),j,3,256*j**6*(j+1)**2/(j-2)**8,True),
    ]:
        f=sp.Poly(sp.cancel(universal(size,j,order)/pref),e2,e3)
        coeff={m:c for m,c in f.terms()}
        a0=coeff.get((0,0),sp.S.Zero)
        a1=coeff[(1,0)]
        a2=coeff[(2,0)]
        a3=coeff[(0,1)]
        if not upper:
            assert a0==0
            assert all_positive_coefficients(a2,j,minimum)
            if order==j:
                assert all_positive_coefficients(a3,j,minimum)
                assert all_positive_coefficients(-a1-a2-a3,j,minimum)
            else:
                assert all_positive_coefficients(-a3,j,minimum)
                assert all_positive_coefficients(-a1-a2,j,minimum)
        else:
            assert all(all_positive_coefficients(c,j,minimum) for c in (a0,a2,a3,-a1,a0+a1))
    # At the separating rational between successive lower sizes, the
    # equal-scalar quartic and Maxwell factor are strictly positive.
    a=j/(j+2)
    l=j*(j+1)
    v=l-(j+2)**2
    Q=gravitational_quartic(v,l,0,1+2*a)
    assert sp.factor(Q-16*(j+1)**2*(6*j**3+31*j**2+48*j+24)/(j+2)**2)==0
    assert sp.factor(v**2-(1+2*a)*(j+2)**2/3-4*(6*j**2+16*j+11)/3)==0
    print("All integer-degree endpoint signs certified as coefficient identities "
          "on the entire scalar simplex.")


def test_sequence():
    u,b=sp.symbols("u b")
    # n=1/u and j=n-1. Clear all eight Laurent poles before specializing.
    poly=sp.Poly(sp.expand(u**8*universal(1-u*b,1/u-1,1/u)),u)
    p0=b**3*(b-2)*(b+2)**3*(b+4)
    assert sp.expand(poly.nth(0)-p0)==0
    assert sp.diff(p0,b).subs(b,2)==3072
    bs=(2,-2,2+e2,-(4*e2-3*e3+4)/2)
    bsmall=sum(c*u**i for i,c in enumerate(bs))
    for k in range(len(bs)):
        coefficient=sum(poly.nth(i).subs(b,bsmall).series(u,0,k-i+1)
                        .removeO().expand().coeff(u,k-i) for i in range(k+1))
        assert sp.expand(coefficient)==0
    # Independent matrix bisection, with no spectral polynomial evaluation.
    for t in triples:
        for j in [1,2,5,40,80,160]:
            lo,hi=(j-1)/(j+1),j/(j+2)
            n=j+1
            for _ in range(52):
                mid=(lo+hi)/2
                if np.linalg.eigvalsh(symmetric(mid,t,j))[-1]>n*n:
                    hi=mid
                else:
                    lo=mid
            assert abs(np.linalg.eigvalsh(symmetric(hi,t,j))[-1]-n*n)<1e-9
            if j>=40:
                elem2=float(sum(t[i]*t[k] for i in range(3) for k in range(i)))
                elem3=float(sp.prod(t))
                approx=1-2/n+2/n**2-(2+elem2)/n**3+(4*elem2-3*elem3+4)/(2*n**4)
                assert abs(mid-approx)*n**5<4
    print("Positive branch b=2 has derivative 3072. The first four terms of A "
          "agree symbolically; 18 independent symmetric-matrix bisections passed.")


def unit_and_moduli_checks():
    one=sp.S.One
    for j,w,fac,c in [
        (2,one*7/2,2250,1960*e2**2-257355*e2+145161*e3+259920),
        (3,one*5/2,78732,75*e2**2-17200*e2+6728*e3+107008),
    ]:
        assert sp.expand(universal(w,j,j)-fac*c)==0
        assert c.subs({e2:one/3,e3:0})>0 and c.coeff(e2)<0
    for j,a,answer in [(1,one*3/10,one*55983088/234375),(2,one*2/5,one*220699489536/390625)]:
        assert spectral_polynomial(triples[0],j,j+1).eval(a)==answer>0
    # For the companion n=j branch, its root >1 has v^2/n^2 greater
    # than both eigenvalues of the centered Maxwell block.
    z,j=sp.symbols("z j",positive=True)
    gap=sp.expand((1+(j+1)*z)**2-(1+4*z/3))
    assert all(c>0 for c in sp.Poly(gap,j,z).coeffs())
    for t in triples:
        p=spectral_polynomial(t,40,41)
        f=max((f for f,m in p.factor_list()[1]),key=lambda f:f.degree())
        # Both formulas for the integer candidates use rational brackets
        # for the physical root and for the largest conjugate.
        lo,hi=one*952376/10**6,one*952377/10**6
        assert 39<2*lo/(1-lo)<2*hi/(1-hi)<40
        for k in range(1,44):
            assert spectral_polynomial(t,k,k+1).rem(f).is_zero==(k==40)
    print("Two scalar-independent high-conjugate signs, two equal-scalar lower "
          "endpoint signs and the single order 41 in each of three fixtures passed.")


if __name__=="__main__":
    from edge_physical_control import control

    certified_endpoints()
    test_sequence()
    unit_and_moduli_checks()
    control()
