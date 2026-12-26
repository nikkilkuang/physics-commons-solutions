"""Certify the stationary null-contact crossing for every angular-velocity ratio above one."""
from fractions import Fraction
from functools import lru_cache
from itertools import product

import numpy as np
import sympy as sp

from enclose_ring_onset import bounds
from verify_ring_frame import bernstein, coords, j, metric_polynomial, split, t, u, x


k, X = sp.symbols("k X")
COORDS = u, k, X, j
EARLY = (Fraction(1, 10), Fraction(1))
CONTACT = (Fraction(1, 20), EARLY[0])
FULL = ((0, 1), (), (-1, 1), (0, 1))


@lru_cache(maxsize=1)
def compact_polynomial():
    source = metric_polynomial()
    axes = [sp.Poly(s, COORDS) for s in COORDS]
    U, K, angular, J = axes
    shape = 1-(1-U)*K
    denom = 1-U*angular
    # Precompute each factor; the inputs have only 509 sparse power coefficients.
    powers = [[a**i for i in range(d+1)]
              for a,d in zip((U,shape,angular-U,denom,J),(9,5,4,4,3))]
    result = sp.Poly(0, COORDS)
    for (i,m,a,b), coeff in source.terms():
        result += coeff*powers[0][i]*powers[1][m]*powers[2][a]*powers[3][4-a]*powers[4][b]
    result = result.exquo((1-U)**6)
    assert result.degree_list() == (11,5,4,3)
    return result


def full_box(heights):
    return (FULL[0], heights, FULL[2], FULL[3])


def strict_positive(net, box):
    if np.min(net) < 0:
        return False
    # u, X, j are open at their physical ends. The two endpoints in k are included.
    for face in product((-1,0,1), repeat=4):
        if any((side == -1 and box[a][0] == FULL[a][0]) or
               (side == 1 and box[a][1] == FULL[a][1])
               for a, side in enumerate(face) if a != 1):
            continue
        sub = tuple(0 if side < 0 else -1 if side > 0 else slice(None) for side in face)
        if np.max(net[sub]) <= 0:
            return False
    return True


def cover(conditions, box):
    # Each pair consists of a polynomial and whether either strict sign is admissible.
    box = tuple(tuple(map(Fraction, interval)) for interval in box)
    stack = [(box,[bernstein(poly,box) for poly,_ in conditions],0)]
    leaves = [0]*len(conditions)
    depth_limit = 0
    while stack:
        region, nets, depth = stack.pop()
        for n, (net,(_,either_sign)) in enumerate(zip(nets,conditions)):
            if strict_positive(net,region) or (either_sign and strict_positive(-net,region)):
                leaves[n] += 1
                break
        else:
            assert depth < 60, region
            axis = depth % 4
            lo,hi = region[axis]
            mid = (lo+hi)/2
            pairs = [split(net,axis) for net in nets]
            for child,interval in enumerate(((lo,mid),(mid,hi))):
                stack.append((region[:axis]+(interval,)+region[axis+1:],[p[child] for p in pairs],depth+1))
        depth_limit = max(depth_limit,depth)
    return leaves,depth_limit


def thin_contact_monotonicity():
    # In the original x, j chart the limiting full (u,x,j) gradient vanishes.
    f = metric_polynomial().as_expr()
    region = tuple(tuple(map(Fraction, endpoints)) for endpoints in (
        ("0", ".01"), (".9375", ".9376"), ("-.022", ".012"), (".687", ".705")))
    j0 = t*(2*t+1)/(2*(1+t))
    centre = {u: 0,x: 0,j: j0}
    assert all(sp.factor(f.diff(z).subs(centre)) == 0 for z in (u,x,j))
    cubic = 4*t**3+4*t**2-3*t-4
    assert sp.factor(f.subs(centre)+t*cubic/(4*(1+t))) == 0
    assert cubic.subs(t,region[1][0]) < 0 < cubic.subs(t,region[1][1])
    assert sp.factor(j0.diff(t)-(2*t**2+4*t+1)/(2*(1+t)**2)) == 0
    assert region[3][0] < j0.subs(t,region[1][0])-3*region[0][1]/10
    assert j0.subs(t,region[1][1]) < region[3][1]
    basis = sp.Matrix([[10,0,0],[-10,10,0],[-3,0,10]])
    hessian = basis.T*sp.hessian(f,(u,x,j))*basis
    ranges = {(a,b): bounds(sp.Poly(hessian[a,b],coords),region)
              for a in range(3) for b in range(a,3)}
    for a in range(3):
        error = sum(max(map(abs,ranges[min(a,b),max(a,b)])) for b in range(3) if b != a)
        assert ranges[a,a][0]-error > 32
    for axis,z in ((2,x),(3,j)):
        for side in (0,1):
            wall = region[:axis]+((region[axis][side],)*2,)+region[axis+1:]
            lo,hi = bounds(sp.Poly(f.diff(z),coords),wall)
            assert hi < 0 if side == 0 else lo > 0
    assert bounds(sp.Poly(f.diff(t),coords),region)[1] < -1
    trial = f.subs({x: -u,j: j0-sp.Rational(3,10)*u}).subs(t,region[1][1])
    numerator,denominator = sp.together(trial).as_numer_denom()
    assert denominator.is_positive and np.max(bernstein(sp.Poly(numerator,u),region[:1])) < 0
    print("Thin contact shape increases with u. The three Hessian margins exceed 32.",flush=True)


def check():
    polynomial = compact_polynomial()
    early = cover([(polynomial,False)],full_box(EARLY))
    print("Timelike orbit plane for 1/10 <= k <= 1. Certificate leaves and depth",early,flush=True)
    sample = polynomial.as_expr().subs({X: 0,j: sp.Rational(2,3)})
    num,den = sp.together(sample).as_numer_denom()
    assert den.is_positive and min(bernstein(sp.Poly(-num,u,k), ((0,1),(0,CONTACT[0]))).flat) > 0
    print("The point X=0, j=2/3 has strictly negative angular square throughout 0 <= k <= 1/20",flush=True)
    U,K,_,_ = [sp.Poly(s,COORDS) for s in COORDS]
    T = 1-(1-U)*K
    # The fixed-ratio t derivative of f at a critical zero is negative when S>0.
    b = 2*T*(1+T)*(1+U)
    c = U*(1+U**2)*K
    S = (b-K*c)*polynomial.diff(k)-(1-U)*c*polynomial.diff(u)
    for name, derivative in (("fixed ratio", S), ("fixed u", polynomial.diff(k))):
        conditions = [(polynomial,True),(derivative,False),(polynomial.diff(X),True),(polynomial.diff(j),True)]
        counts = cover(conditions,full_box(CONTACT))
        print(f"Strictly negative shape derivative at every critical zero ({name}). Leaves and depth",counts,flush=True)
    E = K*polynomial.diff(k)+(1-U)*polynomial.diff(u)
    monotone = [(polynomial,True),(E,False),(polynomial.diff(X),True),(polynomial.diff(j),True)]
    counts = cover(monotone,((Fraction(1,100),1),CONTACT,(-1,1),(0,1)))
    print("Critical shape increases for u >= 1/100. Certificate leaves and depth",counts,flush=True)
    thin_contact_monotonicity()


if __name__ == "__main__":
    check()
