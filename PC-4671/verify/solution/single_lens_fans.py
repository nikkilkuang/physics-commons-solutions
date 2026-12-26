"""Finite single-lens fan certificate, including nonspin exterior slices.

The three integer keys are lower isolating endpoints with denominator 10^12
from (32). Only rational intervals are used for inequality decisions.
"""
from fractions import Fraction
from itertools import product
from math import gcd

from spin_fans import E1, E2, add, background, det, dual_one, fan_with_cone, form_interval


EVEN = 143573873253
ODD = 287854226376
DIPOLE = 313068228783
DENOMINATOR = 10**12


def reflect(fan):
    return tuple(ray[::-1] for ray in reversed(fan))


def topology_area(fan):
    return -background(fan)[0]/2


def outside_refinements(fan, left, right, cap, symmetric):
    """Insert sums only in unimodular cones outside the horizon."""
    queue = [fan]
    seen = {fan}
    for current in queue:
        cost = 2 if symmetric else 1
        if topology_area(current) + cost >= cap:
            continue
        horizon_index = current.index(left)
        for i, (u,v) in enumerate(zip(current,current[1:])):
            if (u,v) == (left,right) or (symmetric and i >= horizon_index):
                continue
            extended = current[:i+1] + (add(u,v),) + current[i+1:]
            if symmetric:
                left_chain = extended[:horizon_index+2]
                extended = left_chain + reflect(left_chain)
            if extended not in seen:
                assert topology_area(extended) == topology_area(current) + cost
                seen.add(extended)
                queue.append(extended)
    return seen


def diagonal_pairs(order):
    lower = [(a,b) for a in range(1,order+1) for b in range(a) if gcd(a,b)==1]
    upper = [v[::-1] for v in lower]
    return [(u,v) for u,v in product(lower,upper) if det(u,v)==order]


def apply_basis(basis, vector):
    a,b = basis
    return tuple(a[i]*vector[0]+b[i]*vector[1] for i in range(2))


def sector_pairs(order, depth):
    """Possible singular pairs after the forced smooth insertions."""
    sectors = [(E1,E2)]
    pairs = set()
    for level in range(depth+1):
        for basis in sectors:
            for u,v in diagonal_pairs(order):
                pairs.add((apply_basis(basis,u),apply_basis(basis,v)))
        if level < depth:
            sectors = [pair for a,b in sectors for pair in ((a,add(a,b)),(add(a,b),b))]
    return pairs


def candidate_fans(order, symmetric):
    cap = (Fraction(72) if symmetric else Fraction(85,4))/(2*order)
    if symmetric:
        left = ((order+1)//2,(order-1)//2)
        pairs = {(left,left[::-1])}
    else:
        depth = int(cap-2)
        pairs = sector_pairs(order,depth)
        # Compare against brute enumeration of integer endpoints. Each unit
        # insertion can at most double the row sums of the sector matrix.
        bound = 2**depth * order
        rays = [(a,b) for a in range(bound+1) for b in range(bound+1) if gcd(a,b)==1]
        direct = {(u,v) for u,v in product(rays,repeat=2)
                  if det(u,v)==order and topology_area(fan_with_cone(u,v))<cap}
        assert direct == {(u,v) for u,v in pairs if topology_area(fan_with_cone(u,v))<cap}
    fans = set()
    for u,v in pairs:
        minimal = fan_with_cone(u,v)
        if topology_area(minimal) >= cap:
            continue
        for full in outside_refinements(minimal,u,v,cap,symmetric):
            fans.add(min((full,u,v),(reflect(full),v[::-1],u[::-1])))
    return fans


def charge_vectors(fan, u, v):
    """(constant, g coefficient, d coefficient) for Q', L'_1 and L'_2."""
    order = det(u,v)
    qt,lt = background(fan)
    dual = dual_one(u,v)
    electric = (qt,Fraction(1,order),0)
    angular = [(lt[i],2*(1-hi)/(3*order),-hi/order) for i,hi in enumerate(dual)]
    return (electric,*angular)


def inequalities(fan, eta):
    yield (1,0,0)
    yield (0,-1,-1)
    yield (2,-1,0)
    yield (2,0,-1)
    for u,v in ((1,0),(-1,0),(0,1),(0,-1)):
        yield (2,-1-u,-1-v)
    coefficient = 1 if all(sum(v)%2 for v in fan) else eta
    for u,v in product((-1,1),repeat=2):
        yield (2,-1-coefficient*u,-1-coefficient*v)


def passes(fan, u, v, key):
    lo = Fraction(key,DENOMINATOR)
    hi = lo + Fraction(1,DENOMINATOR)
    rows = charge_vectors(fan,u,v)
    lower = Fraction(866025403784,DENOMINATOR)
    upper = lower + Fraction(1,DENOMINATOR)
    assert lower**2 < Fraction(3,4) < upper**2
    for left,right in zip(inequalities(fan,lower),inequalities(fan,upper)):
        enclosures=[]
        for coefficients in (left,right):
            form = tuple(sum(c*x for c,x in zip(coefficients,column)) for column in zip(*rows))
            enclosures.append(form_interval(form,lo,hi))
        if all(b<0 for a,b in enclosures):
            return False
        assert all(a>=0 for a,b in enclosures)
        if left==(1,0,0):
            assert all(a>0 for a,b in enclosures)
    return True


def run():
    expected = {(EVEN,3):(23,23), (EVEN,5):(3,3), (EVEN,7):(1,1), (EVEN,9):(1,1),
                (ODD,2):(49,3), (ODD,3):(3,1), (DIPOLE,2):(49,0), (DIPOLE,3):(3,1)}
    total = 0
    for (key,order),counts in expected.items():
        candidates = candidate_fans(order,key==EVEN)
        retained = sorted((fan,u,v) for fan,u,v in candidates if passes(fan,u,v,key))
        assert (len(candidates),len(retained)) == counts
        if key==ODD and order==2:
            assert retained == [
                ((E1,(1,1),(1,3),E2),(1,1),(1,3)),
                ((E1,(1,2),E2),E1,(1,2)),
                ((E1,(1,2),(1,3),E2),E1,(1,2)),
            ]
        total += len(retained)
        print(f"k bracket {key}/{DENOMINATOR}, order {order}: {len(retained)}/{len(candidates)} retained.")
        for chain,u,v in retained:
            print(f"  {chain}; horizon {u}, {v}")
    assert total==33
    print("33 candidate (ordered normals up to exchange, marked lens, parameter) data.")
    print("The odd-parameter endpoint search agrees with independent bounded lattice enumeration.")


if __name__=="__main__":
    run()
