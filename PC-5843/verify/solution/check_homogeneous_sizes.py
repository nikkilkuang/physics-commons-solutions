"""Exact exceptional-order tests for a homogeneous equal-field horizon.

With a rational C>1 on the command line, print its gravitational and matter
resonance lists. 'infinite' is an exact classification of the matter list.
"""
from fractions import Fraction
from math import isqrt
import sys

import sympy as sp

from check_linearized_base import C, L, s, curvature_linearization


def square_root(value):
    value = Fraction(value)
    if value < 0:
        return None
    a, b = isqrt(value.numerator), isqrt(value.denominator)
    return Fraction(a, b) if a*a == value.numerator and b*b == value.denominator else None


def grav_polynomial(size, order_squared, angular):
    shift = angular-size*order_squared
    scale = size*(size+2)*order_squared
    return (3*shift**2*(shift-2)**2
            -2*scale*(5*shift**2+2*(2*size-3)*shift+2*size**2)
            +3*scale**2)


def degree(angular):
    root = square_root(1+4*angular)
    if root is not None and root.denominator == 1 and root.numerator % 2 == 1:
        return (root.numerator-1)//2
    return 0


def gravity_modes(size):
    c, e = size.numerator, size.denominator
    product = 3*(c+3*e)*(c-e)
    modes = set()
    for first in sp.divisors(product):
        other = product//first
        Y = Fraction(first+other, 4)
        D = (Fraction(other-first, 2)-c+3*e)/4
        if Y.denominator != 1 or D.denominator != 1:
            continue
        d, r = D/e, Y/e
        coefficient = 5*d**2+2*(2*size-3)*d+2*size**2
        for sign in (-1, 1):
            value = (coefficient+2*sign*(d+size)*r)/(3*size*(size+2))
            n = square_root(value)
            if n is None or n <= 0 or n.denominator != 1:
                continue
            j = degree(size*n*n+d)
            if j > 0:
                assert grav_polynomial(size, n*n, j*(j+1)) == 0
                modes.add((int(n), j))
    assert all(n <= c+1 for n,j in modes)
    return sorted(modes)


def matter_modes(size):
    c, e = size.numerator, size.denominator
    root = square_root(Fraction(c*(c+2*e), 3))
    if root is None:
        return []
    assert root.denominator == 1
    b = int(root)
    d = c*e
    h = isqrt(d)
    if h*h != d:
        return 'infinite'
    product = b*b-d
    modes = set()
    for first in sp.divisors(product):
        other = product//first
        X, Y = Fraction(first+other, 2), Fraction(other-first, 2*h)
        j = (Y-1)/2
        if j.denominator != 1 or j < 1:
            continue
        for sign in (-1, 1):
            n = (X-sign*b)/(2*c)
            if n.denominator == 1 and n >= 1:
                assert 3*(size*n*n-j*(j+1))**2 == size*(size+2)*n*n
                modes.add((int(n), int(j)))
    return sorted(modes)


def exact_identities():
    n, d, v, N = sp.symbols('n d v N')
    U = C*(C+2)
    original = curvature_linearization()[0].subs(s, n+1)
    assert sp.expand(3*original-grav_polynomial(C, n*n, L)) == 0
    H = 5*d**2+2*(2*C-3)*d+2*C**2
    assert sp.factor(H**2-9*d**2*(d-2)**2
                     -4*(d+C)**2*(4*d*d+2*(C-3)*d+C*C)) == 0
    assert sp.factor(4*(4*d*d+2*(C-3)*d+C*C)-(4*d+C-3)**2
                     -3*(C+3)*(C-1)) == 0
    assert sp.factor(grav_polynomial(C, N, C*N-C)-3*U**2*(N-1)**2) == 0
    assert sp.Poly(grav_polynomial(C, N, v*N), N).LC() == sp.expand(3*(v-C)**4)
    test = sp.Poly(original, C)
    assert sp.factor(test.nth(0)-L**2*(L-2)**2) == 0
    assert sp.factor(test.nth(1).subs(L, 2)+32*n**2/3) == 0
    c,e = sp.symbols("c e", positive=True)
    assert sp.expand(4*c**2-3*(c+3*e)*(c-e)-(c-3*e)**2) == 0
    upper = (5*(c+1)**2/4+2*(c+1)+2+c*(c+3))/3
    assert sp.factor((c+2)**2-upper-(c+3)**2/4) == 0
    print("The curvature linearization gives the shifted quartic, its exact "
          "discriminant, exceptional shift and limiting conjugate roots.")


def quadratic_example():
    N = sp.symbols("N")
    minimal = 2*C**2-32*C+75
    for matter in (False, True):
        poly = (3*(L-C*N)**2-C*(C+2)*N if matter
                else grav_polynomial(C, N, L))
        remainder = sp.Poly(sp.rem(poly, minimal, C), C)
        resultant = sp.Poly(sp.resultant(remainder.nth(0), remainder.nth(1), L), N)
        rational_roots = sp.polys.polytools.ground_roots(resultant)
        candidates = [k for k in rational_roots if k.is_Integer and k > 0
                      and isqrt(int(k))**2 == k]
        assert candidates == [1]
        angular_gcd = sp.gcd(remainder.nth(0).subs(N, 1), remainder.nth(1).subs(N, 1))
        angular_roots = sp.polys.polytools.ground_roots(sp.Poly(angular_gcd, L))
        physical = [degree(Fraction(l)) for l in angular_roots if l.is_Integer and l > 0]
        assert [j for j in physical if j] == ([] if matter else [3])
    print("For both roots of 2*C^2-32*C+75, elimination leaves only (n,j)=(1,3) "
          "in gravity and no traceless matter orders.")


def brute_check():
    # Independent finite-window evaluation of the unshifted polynomial.
    # Integer Horner coefficients avoid any rational-root roundoff.
    n = sp.symbols('n')
    expanded = sp.Poly(3*curvature_linearization()[0].subs(s, n+1), C)
    def primitive_evaluator(size):
        c, e = size.numerator, size.denominator
        return sp.lambdify((n, L), sp.expand(sum(
            term*c**power[0]*e**(expanded.degree()-power[0])
            for power, term in expanded.terms())), 'math')
    sizes = [Fraction(a, b) for a, b in [(2,1),(3,1),(6,1),(25,1),(96,1),
             (3,2),(5,4),(7,3),(17,4),(9,8),(529,25),(121,6)]]
    for size in sizes:
        original = primitive_evaluator(size)
        measured = [(k, j) for k in range(1, 41) for j in range(1, 401)
                    if original(k, j*(j+1)) == 0]
        assert measured == [p for p in gravity_modes(size) if p[0] <= 40 and p[1] <= 400]
        c,e = size.numerator,size.denominator
        traceless = [(k, j) for k in range(1, 41) for j in range(1, 401)
                     if 3*(c*k*k-e*j*(j+1))**2 == c*(c+2*e)*k*k]
        allowed = matter_modes(size)
        if allowed != 'infinite':
            assert traceless == [p for p in allowed if p[0] <= 40 and p[1] <= 400]
    print("Independent unshifted operator checks on 12 sizes, 40 orders "
          "and 400 angular degrees agree with the finite divisor tests.")


def infinite_checks():
    # A norm-one unit for d=6 is 5+2 sqrt(6). Its power giving (1,0)
    # modulo 12 produces one subsequence in the n>=1, j>=1 problem.
    U, W = 5, 2
    while (U % 12, W % 12) != (1, 0):
        U, W = 5*U+12*W, 2*U+5*W
    X,Y = 4,1
    for _ in range(3):
        X,Y=U*X+6*W*Y, W*X+U*Y
        assert X % 12 == 4 and Y % 2 == 1
        n,j=(X-4)//12,(Y-1)//2
        assert n>0 and j>0 and 3*(6*n*n-j*(j+1))**2==48*n*n
    assert matter_modes(Fraction(6)) == 'infinite'
    assert gravity_modes(Fraction(6)) == [(1,2)]
    assert gravity_modes(Fraction(25)) == matter_modes(Fraction(25)) == []
    assert gravity_modes(Fraction(2)) == matter_modes(Fraction(2)) == []
    positive = [(n,j) for n in range(1, 101) for j in range(1, 252)
                if (6*n*n-j*(j+1))**2==16*n*n]
    print("First C=6 matter modes with n<=100:", positive)
    assert all(matter_modes(Fraction(2*2**(2*k),3*m*m-2**(2*k))) == 'infinite'
               for k in range(2, 8) for m in range(1, 2**k, 2)
               if 3*m*m > 2**(2*k))
    print("Congruence-preserving unit iteration and dyadic density samples passed.")


def unequal_charge_seed():
    t = sp.symbols('t')
    a = sp.Rational(1, 2)
    c1 = -t**2/3
    kappa_min = (1-a)**3*(1+3*a)/3
    kappa = kappa_min-2*c1*(a**2+c1/2-1)
    assert sp.expand(kappa) == sp.Rational(5,48)-t**2/2-t**4/9
    assert kappa.subs(t,sp.Rational(1,100)) > sp.Rational(1,10)
    for dimension in (1, 2, 6, 36):
        d = dimension-1
        raising, lowering = sp.zeros(dimension), sp.zeros(dimension)
        for r in range(dimension):
            if r > 0:
                raising[r-1,r] = r
            if r < d:
                lowering[r+1,r] = d-r
        weights = sp.diag(*(d-2*r for r in range(dimension)))
        assert raising*lowering-lowering*raising == weights
        assert weights**2+2*(raising*lowering+lowering*raising) == d*(d+2)*sp.eye(dimension)
    # Every polynomial coefficient of this product is harmonic on R^4.
    z,w,zb,wb,u,v = sp.symbols('z w zb wb u v')
    poly = (z*u+w*v)**3*(-wb*u+zb*v)**2
    assert sp.expand(sp.diff(poly,z,zb)+sp.diff(poly,w,wb)) == 0
    print("The unequal-charge seed discriminant and integral angular "
          "ladder basis, including both parities, are checked.")


if __name__ == '__main__':
    if len(sys.argv) == 2:
        size = Fraction(sys.argv[1])
        if size <= 1:
            raise SystemExit('C must be greater than one.')
        print('C =', size, 'gravity', gravity_modes(size), 'traceless matter', matter_modes(size))
    else:
        exact_identities()
        quadratic_example()
        brute_check()
        infinite_checks()
        unequal_charge_seed()
