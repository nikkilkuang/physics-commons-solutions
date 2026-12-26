"""Exact Gram-determinant and Bernstein certificates for the black-ring result in Section 21."""
from fractions import Fraction as Fr
from itertools import product
from math import comb, lcm

import numpy as np
import sympy as sp


u, t, x, j = coords = sp.symbols("u t x j")
v, y = sp.symbols("v y")
threshold_polynomial = 4*t**3+4*t**2-3*t-4
top = Fr(9375649, 10**7)
local_box = ((Fr(0), Fr(1, 512)), (Fr(15, 16), top),
             (Fr(-1, 256), Fr(1, 256)), (Fr(177, 256), Fr(179, 256)))


def metric_polynomial():
    lam, nu = u*(1+v*v), u*u*v*v
    def G(z):
        return (1-z*z)*(1+u*z)*(1+u*v*v*z)
    def F(a, b):
        first = G(a)*(1-b*b)*(((1-nu)**2-lam**2)*(1+nu)+b*lam*(1-lam**2+2*nu-3*nu**2))
        second = G(b)*(2*lam**2+a*lam*((1-nu)**2+lam**2)+a*a*((1-nu)**2-lam**2)*(1+nu)
                       +a**3*lam*(1-lam**2-3*nu**2+2*nu**3)-a**4*(1-nu)*nu*(-1+lam**2+nu**2))
        return first+second
    J = (1-x*x)*(1-y*y)*lam*u*v*(x-y)*(1+lam**2-nu**2+2*(x+y)*lam*nu-x*y*nu*(1-lam**2-nu**2))
    A, B = u*(1+v*v), v*(1+u*u)
    raw = sp.Poly(-A*A*F(x, y)-2*A*B*J+B*B*F(y, x), u, v, x, y)
    reduced = raw.exquo(sp.Poly((1+u*y)*(1-u*u*v*v)**2, u, v, x, y))
    # Substitute v^2=t and y=-(u+(1-u)j)/u by exact integer binomial expansion.
    terms = {}
    for (a, b, c, d), value in reduced.terms():
        assert b % 2 == 0 and a >= d
        for e in range(d+1):
            for k in range(e+1):
                power = (a-e+k, b//2, c, e)
                coeff = int(value)*comb(d, e)*comb(e, k)*(-1)**(d+k)
                terms[power] = terms.get(power, 0)+coeff
    f = sp.Poly.from_dict(terms, coords)
    # An independent direct substitution into the original metric polynomials at rational points.
    for U, V, X, Z in ((Fr(1,5), Fr(99,100), 0, Fr(3,4)), (Fr(2,3), Fr(1,3), Fr(1,4), Fr(2,5))):
        Y = -(U+(1-U)*Z)/U
        pt = {u:U, v:V, x:X, y:Y}
        expected = raw.as_expr().subs(pt)/((1+U*Y)*(1-U*U*V*V)**2)
        assert sp.factor(f.as_expr().subs({u:U,t:V*V,x:X,j:Z})-expected) == 0
    return f


def bernstein(poly, box):
    """Integer multiple of each tensor Bernstein coefficient on this rational box."""
    degree = poly.degree_list()
    coeff = np.zeros(tuple(n+1 for n in degree), dtype=object)
    for exponent, value in poly.terms():
        coeff[exponent] = int(value)
        assert coeff[exponent] == value
    for ax, n in enumerate(degree):
        src = np.moveaxis(coeff, ax, 0)
        powers = np.zeros_like(src)
        lo, hi = (Fr(v) for v in box[ax])
        den = lcm(lo.denominator, hi.denominator)
        a, delta = int(lo*den), int((hi-lo)*den)
        for k in range(n+1):
            for e in range(k+1):
                powers[e] += src[k]*(den**(n-k)*comb(k,e)*a**(k-e)*delta**e)
        dest = np.zeros_like(powers)
        scale = lcm(*(comb(n, e) for e in range(n+1)))
        for k in range(n+1):
            for e in range(k+1):
                dest[k] += powers[e]*(comb(k,e)*scale//comb(n,e))
        coeff = np.moveaxis(dest, 0, ax)
    return coeff


def split(net, axis):
    """de Casteljau at 1/2, both nets multiplied by 2^degree along this axis."""
    rows = np.moveaxis(net, axis, 0)
    left = np.empty_like(rows)
    right = np.empty_like(rows)
    n = len(rows)-1
    for k in range(n+1):
        left[k] = rows[0]*2**(n-k)
        right[n-k] = rows[-1]*2**(n-k)
        rows = rows[:-1]+rows[1:]
    return np.moveaxis(left, 0, axis), np.moveaxis(right, 0, axis)


def strict_on_faces(net, box, original):
    # u,x,j are open, and t (or t/u^2) may attain its upper endpoint.
    for face in product((-1, 0, 1), repeat=4):
        if any((side == -1 and box[k][0] == original[k][0])
               or (side == 1 and k != 1 and box[k][1] == original[k][1])
               for k, side in enumerate(face)):
            continue
        indices = tuple(slice(None) if side == 0 else 0 if side < 0 else -1 for side in face)
        assert np.max(net[indices]) > 0


def certify(poly, initial, convex=False):
    initial = tuple(tuple(Fr(a) for a in bounds) for bounds in initial)
    degree = poly.degree_list()
    boxes = [initial]
    if convex:
        # Isolate the thin-limit minimum explicitly, including the common faces.
        # This avoids resolving a short parameter interval by repeated bisection.
        boxes = [(initial[0], (Fr(0),local_box[1][0]), initial[2], initial[3])]
        bounds = []
        for k, (lo, hi) in enumerate(initial):
            interior = [v for v in local_box[k] if lo < v < hi]
            cuts = sorted(set([lo, *interior, hi]))
            bounds.append(list(zip(cuts[:-1], cuts[1:])))
        bounds[1] = [local_box[1]]
        boxes.extend(product(*bounds))
    stack = [(bernstein(poly, box), box, 0) for box in boxes]
    leaves = convex_leaves = maxdepth = 0
    while stack:
        net, box, level = stack.pop()
        maxdepth = max(level, maxdepth)
        if min(net.flat) >= 0:
            strict_on_faces(net, box, initial)
            leaves += 1
            continue
        if convex and all(a <= c <= d <= b for (c, d), (a, b) in zip(box, local_box)):
            convex_leaves += 1
            continue
        assert level < 128, (level, box)
        best = None
        for axis in range(4):
            left, right = split(net, axis)
            score = min(min(left.flat), min(right.flat))*2**(max(degree)-degree[axis])
            rank = (score, -((axis-level) % 4))
            # Enforce shrinking in all variables once close to the small convex certificate.
            if level >= 25:
                rank = (int(axis == level % 4), 0)
            if best is None or rank > best[0]:
                best = (rank, axis, left, right)
        _, axis, left, right = best
        a, b = box[axis]
        mid = (a+b)/2
        for child, bounds in ((left,(a,mid)),(right,(mid,b))):
            stack.append((child, box[:axis]+(bounds,)+box[axis+1:], level+1))
    return leaves, convex_leaves, maxdepth


def convex_certificate(f):
    expr = f.as_expr()
    critical_j = t*(2*t+1)/(2*(1+t))
    center = {u:0, x:0, j:critical_j}
    assert sp.factor(expr.subs(center)+t*threshold_polynomial/(4*(1+t))) == 0
    assert all(sp.factor(expr.diff(z).subs(center)) == 0 for z in (u,x,j))
    assert threshold_polynomial.subs(t, Fr(15,16)) < 0 < threshold_polynomial.subs(t, top)
    assert sp.factor(critical_j.diff(t)-(2*t*t+4*t+1)/(2*(t+1)**2)) == 0
    assert local_box[3][0] < critical_j.subs(t,local_box[1][0])
    assert critical_j.subs(t,top) < local_box[3][1]
    basis = sp.Matrix([[10,0,0],[-10,10,0],[-3,0,10]])
    # Test diagonal dominance after the rational basis change. Computing Bernstein
    # bounds for six Hessian entries once is faster than rebuilding twelve polynomials.
    Hess = basis.T*sp.hessian(expr,(u,x,j))*basis
    bounds = {}
    for a in range(3):
        for b in range(a,3):
            P = sp.Poly(Hess[a,b], coords)
            # The representation has a common, known positive scale per polynomial.
            coeff = bernstein(P, local_box)
            scale = 1
            for degree,(lo,hi) in zip(P.degree_list(),local_box):
                scale *= lcm(lo.denominator,hi.denominator)**degree*lcm(*(comb(degree,i) for i in range(degree+1)))
            bounds[a,b] = (Fr(min(coeff.flat),scale), Fr(max(coeff.flat),scale))
    margins = []
    for a in range(3):
        off = sum(max(map(abs,bounds[min(a,b),max(a,b)])) for b in range(3) if b != a)
        margins.append(bounds[a,a][0]-off)
    assert min(margins) > 0, margins
    return min(margins)


if __name__ == "__main__":
    f = metric_polynomial()
    g = f.exquo(sp.Poly(1-u, coords))
    extreme_test = (u-1)**6*(u+1)**3*(u**4-6*u**2-12*u-3)/27
    assert sp.factor(f.as_expr().subs({t:1, x:-u, j:Fr(2,3)})-extreme_test) == 0
    print("PASS  strictly spacelike extremal test point at every 0 < u < 1", flush=True)
    margin = convex_certificate(f)
    print("PASS  stationary thin-limit minimum and positive Hessian; least row margin exceeds",
          margin.numerator//margin.denominator, flush=True)
    cert = certify(g, ((0,1),(0,top),(-1,1),(0,1)), convex=True)
    print("Uniform transverse-spin certificate: ordinary leaves, convex leaves, maximum depth", *cert, flush=True)
    low_ratio = sp.Poly(g.as_expr().subs(t,u*u*t), coords)
    cert = certify(low_ratio, ((0,1),(0,1),(-1,1),(0,1)))
    print("Ratio at most one certificate: ordinary leaves, convex leaves, maximum depth", *cert, flush=True)
