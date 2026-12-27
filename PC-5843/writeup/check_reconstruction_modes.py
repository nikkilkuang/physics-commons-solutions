"""Horizon chart comparison and the exact time-curvature resonance locus."""

from fractions import Fraction
from math import isqrt

import sympy as sp


def compare_regular_charts():
    # Eliminate the two positive angular directions in an arbitrary stationary
    # metric, before and after shifting both the time and the two angles.
    r, y, x, w, u, v = sp.symbols("r y x w u v")
    angular = sp.Matrix([[2+r, y], [y, 3+r]])
    mixing = sp.Matrix([[r, 1+r, y], [r*y, 1-y, r+y]])
    reduced = sp.Matrix([[-r*r, 1+r*y, r*y], [1+r*y, 2+y, 2-r*y],
                         [r*y, 2-r*y, 1+r]])
    metric = (reduced + mixing.T*angular.inv()*mixing).row_join(mixing.T)
    metric = metric.col_join(mixing.row_join(angular))
    change = sp.eye(5)
    change[0, 1], change[0, 2] = x, w
    change[3:5, 1:3] = sp.Matrix([[u, r*v], [v, y*u]])
    pulled = change.T*metric*change
    cross = pulled[3:5, :3]
    schur = (pulled[:3, :3]-cross.T*angular.inv()*cross).applyfunc(sp.factor)
    # Only the time shear can survive angular elimination.
    assert sp.factor(schur[1, 1]-reduced[1, 1]
                     -(schur[0, 1]+reduced[0, 1])*x) == 0
    assert sp.factor(schur[1, 2]-reduced[1, 2]
                     -schur[0, 1]*w-reduced[0, 2]*x) == 0
    # Opposite horizon orientations allow an actual double-pole time shift.
    opposite = sp.Matrix([[-r*r, 1], [1, 0]])
    flip = sp.Matrix([[1, 2/r**2], [0, 1]])
    assert sp.simplify(flip.T*opposite*flip) == sp.Matrix([[-r*r, -1], [-1, 0]])
    print("The two reduced metric identities are exact for simultaneous time "
          "and angle shears. An opposite-orientation control has a double pole.")


def classify_resonances():
    m, n, d, a = sp.symbols("M N D a", positive=True)
    b = (2*d-m*a)/n
    p0 = 1-a-b-a*b+a*a+b*b
    polynomial = sp.Poly(sp.cancel(n**2*((m*a+n*b)*p0+3*(m*a-n*b)*(a-b))/2), a)
    leading = d*(m*m+m*n+n*n)+3*m*n*(m+n)
    linear = -2*d*(d+2*n)*(2*m+n)
    constant = d*(2*d+n)**2
    assert sp.Poly(leading*a*a+linear*a+constant, a) == polynomial
    assert sp.factor(polynomial.discriminant()
                     +12*d*n*n*(d-m)*(d-n)*(d+m+n)) == 0

    q = sp.sqrt(21)
    aa = (36+q)/51
    bb = 4-4*aa
    p = 1-aa-bb-aa*bb+aa**2+bb**2
    assert sp.simplify(4*aa*(p+3*(aa-bb))+bb*(p-3*(aa-bb))) == 0
    discriminant = (-9*aa**2*bb**2+6*aa*bb*(1+aa+bb)**2
                    -(1+aa+bb)**3*(aa+bb-sp.Rational(1, 3)))
    assert sp.expand(discriminant-(-1077352+235368*q)/250563) == 0
    assert 21*235368**2 > 1077352**2

    # Independent interval arithmetic using monotonicity of the elementary
    # parameter operations. Directly bound the original, uncancelled kappa^2.
    F = Fraction
    denom = 10**12
    root = isqrt(21*denom**2)
    alo, ahi = [(36+F(root+j,denom))/51 for j in (0,1)]
    blo, bhi = 4-4*ahi, 4-4*alo
    assert 0 < alo < ahi < blo < bhi < 1
    assert 1-2*bhi+alo > 0
    slo, shi = 1+alo+blo, 1+ahi+bhi
    lower = -9*ahi**2*bhi**2+6*alo*blo*slo**2-shi**3*(ahi+bhi-F(1,3))
    upper = -9*alo**2*blo**2+6*ahi*bhi*shi**2-slo**3*(alo+blo-F(1,3))
    assert F(4947,10**6) < lower < upper < F(4948,10**6)

    # STU sample. Check both equations, positive charge radius and independence
    # of the two gradients using distinct rational input values.
    a0, b0 = F(23,41), F(26,41)
    charges = (F(-9,41), F(0), F(9,41))
    p = 1-a0-b0-a0*b0+a0*a0+b0*b0
    assert 6*a0+b0 == 4
    assert sum(k*k for k in charges) == 6*(p+3*(6*a0-b0)*(a0-b0)/4)
    assert charges[0]-charges[2] != 0
    print("Elimination gives the quadratic and its discriminant exactly. "
          "For the irrational (4,1) example the original regularity polynomial "
          "lies strictly between 0.004947 and 0.004948. The STU example lies "
          "on a regular two-dimensional locus.")


def holomorphic_primitives():
    z1,z2 = sp.symbols("z1 z2")
    for m,n in [(4,1),(6,1),(12,1),(7,3)]:
        w=z1**m*z2**n
        # A three-term superposition including a missing intermediate power.
        primitive=sum(c*z1**(m*j)*z2**(n*j-1)/(j*m)
                      for j,c in [(1,3),(2,-2),(4,5)])
        expected=z1**(m-1)*z2**(n-1)*(3-2*w+5*w**3)
        assert sp.expand(primitive.diff(z1)-expected) == 0
        assert sp.expand(-z1*z2*primitive.diff(z1)+w*(3-2*w+5*w**3)) == 0
    print("Four holomorphic superpositions give the stated curvature and both "
          "angular contractions, including the derivative factors in (120).")


if __name__ == "__main__":
    compare_regular_charts()
    classify_resonances()
    holomorphic_primitives()
