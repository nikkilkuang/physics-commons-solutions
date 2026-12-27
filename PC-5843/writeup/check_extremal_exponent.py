"""Largest radial exponent over STU scalar ratios and the sharp cubic threshold."""
import itertools

import numpy as np
import sympy as sp

from check_fixed_moduli_strength import A, spectral_polynomial, triples
from check_positive_size_roots import symmetric


def equal_layer(size, j):
    S = 1+2*size
    L = size*j*(j+1)
    matrix = np.diag([1.,4*S/3,S,-2*size])
    edges = [np.sqrt(S*L),2*np.sqrt(S*L/3),np.sqrt(S*(L-2*size))]
    for i,edge in enumerate(edges):
        matrix[i,i+1]=matrix[i+1,i]=edge
    return L+np.linalg.eigvalsh(matrix)[-1]


def matrix_bounds():
    x,y,z = sp.symbols("x y z",positive=True)
    S = x+y+z
    # The matrix Cauchy inequality is equivalent to this nonnegative
    # rational quantity. Jensen uses the strictly negative second derivative.
    v = sp.Symbol("v",positive=True)
    shape = sp.Symbol("S",positive=True)
    assert sp.factor(sp.diff(v/(shape/3+2*v),v,2)+36*shape/(shape+6*v)**3)==0
    b = [sp.sqrt(u) for u in [x,y,z]]
    cube = sp.Matrix([[0,b[2],b[1]],[b[2],0,b[0]],[b[1],b[0],0]])
    lam = sp.Symbol("lambda")
    assert sp.expand(cube.charpoly(lam).as_expr()-(lam**3-S*lam-2*sp.prod(b)))==0
    cases = 0
    for j,size in itertools.product((1,2,3,9,40),(0.02,0.14,0.38,0.97,1.0,1.25,3.0)):
        upper=equal_layer(size,j)
        equal=np.linalg.eigvalsh(symmetric(size,triples[0],j))[-1]
        assert abs(upper-equal)<4e-12
        for t in (triples[1],triples[2],(0.001,0.49,0.509),(0.0001,0.0002,0.9997)):
            current=np.linalg.eigvalsh(symmetric(size,t,j))[-1]
            if size!=1:
                assert current<upper-1e-11,(j,size,current,upper)
            else:
                assert abs(current-upper)<1e-12
            cases+=1
    print("Layer compression and strict equal-scalar extremum checked at",cases,
          "ordered degree, size and scalar choices, including J=2 and formal sizes above one.")


def sharp_threshold():
    P=spectral_polynomial(triples[0],2,2)
    cubic=sp.Poly(6*A**3-22*A**2+10*A-1,A)
    quotient,remainder=P.div(cubic)
    assert remainder.is_zero
    assert sp.factor(quotient.as_expr()/((27*A-11)**2*(A-1)**3)).is_Rational
    assert sp.Poly(cubic.as_expr(),A,modulus=5).is_irreducible
    # The two larger conjugates are deliberately isolated by broad intervals.
    intervals=((sp.Rational(143573,10**6),sp.Rational(143574,10**6)),
               (sp.Rational(36,100),sp.Rational(38,100)),(sp.Rational(31,10),sp.Rational(32,10)))
    for l,h in intervals:
        assert cubic.eval(l)*cubic.eval(h)<0
    assert intervals[0][1]<sp.Rational(3,20)
    # Bounds exclude all n>=max(2,j) below the cubic except its j=n=2 equality.
    bound=sp.Rational(3,20)
    assert 2*bound+2*sp.sqrt(2*bound)+2*(1+2*bound)<4
    assert sp.Rational(1,5)+2/(3*sp.sqrt(5))+sp.Rational(13,45)<1
    assert 4*sp.Rational(1,36)>sp.Rational(11,36)**2
    golden=9-4*sp.sqrt(5)
    assert 0<golden<sp.Rational(1,16)<intervals[0][0]
    assert sp.expand(golden**2-18*golden+1)==0
    assert sp.expand((9+4*sp.sqrt(5))*golden)==1
    # Direct eight-dimensional check of the crossing and its nonzero metric sector.
    for side,expected in ((intervals[0][0],-1),(intervals[0][1],1)):
        assert np.sign(np.linalg.eigvalsh(symmetric(float(side),triples[0],2))[-1]-4)==expected
    print("Sharp obstruction at the smallest root of 6 A^3-22 A^2+10 A-1. "
          "Its three conjugates are isolated in (0.143573,0.143574), "
          "(0.36,0.38), (3.1,3.2). The rational estimates exclude every higher product.")


if __name__=="__main__":
    matrix_bounds()
    sharp_threshold()
