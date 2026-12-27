"""Electric projection on the flat magnetic STU branch, from two boundary models."""
from fractions import Fraction as F
from itertools import product
from math import gcd

import sympy as sp


def maxwell_identity():
    a,b=sp.symbols('a b',integer=True)
    m=(a,b,-a-b)
    H=sp.Symbol('H')
    z=sp.symbols('z0:3')
    eta=[v*H+x for v,x in zip(m,z)]
    charge=[-eta[(i+1)%3]*eta[(i+2)%3] for i in range(3)]
    mixed=sum(m[i]**2*z[(i+1)%3]*z[(i+2)%3] for i in range(3))
    assert sp.expand(sum(v*v*q for v,q in zip(m,charge))-sp.prod(m)*H*sum(z)+mixed)==0
    print('Exact flux-square projection, including the full mixed relative terms.')


def flat_cap_residues():
    # Quotient of T^2 by a primitive rotation of order e. Fiber weights are
    # +1 in each local chart. Compute all individual transverse characters.
    cases=0
    summary={}
    for e,orders in [(2,(2,2,2,2)),(3,(3,3,3)),(4,(2,4,4)),(6,(2,3,6))]:
        entries=set()
        local=[[(x,y,(1-x-y)%c) for x in range(c) for y in range(c)] for c in orders]
        for weights in product(*local):
            degrees=tuple(sum((e//c)*v[i] for c,v in zip(orders,weights))%e for i in range(3))
            pairs=tuple(sum((e//c)*v[(i+1)%3]*v[(i+2)%3]
                            for c,v in zip(orders,weights))%e for i in range(3))
            entries.add((degrees,pairs))
            cases+=1
        images=set()
        for a,b,k in product(range(e),repeat=3):
            if gcd(a,b,e)!=1:
                continue
            m=(a,b,-a-b)
            target=tuple(k*u%e for u in m)
            projected={sum(s*s*x for s,x in zip(m,v))%e
                       for degree,v in entries if degree==target}
            assert projected
            for residue in projected:
                denominator=(e//gcd(e,residue))
                assert {2:1,3:3,4:2,6:3}[e]%denominator==0
            if e==2:
                assert projected=={0}
            if e==6:
                assert projected=={(-sp.prod(m)*k)%e}
            images.update(projected)
        summary[e]=sorted(images)
    assert summary=={2:[0],3:[0,1,2],4:[0,2],6:[0,2,4]}
    print(cases,'complete local cone-character assignments; projected numerators modulo',
          'the four holonomy orders:',summary)


def half_turn_link():
    # A(torus)-I sends a swept cycle to its boundary. Intersect the swept
    # rational chain with a displaced cycle in a torus fiber of the mapping torus.
    A=sp.Matrix([[-1,0],[0,-1]])
    sweep=(A-sp.eye(2)).inv()
    cycles=[sp.Matrix(v) for v in product(range(2),repeat=2)]
    def link(v,w):
        return sp.Matrix.hstack(sweep*v,w).det()%1
    assert all(link(v,v)==0 for v in cycles)
    assert link(cycles[1],cycles[2])==F(1,2)
    for v,w in product(cycles,repeat=2):
        c=[v,w,-v-w]
        for m in ((1,1,-2),(1,2,-3),(2,1,-3)):
            total=sum(m[i]**2*link(c[(i+1)%3],c[(i+2)%3]) for i in range(3))
            assert total%1==0
    print('All half-turn self-linkings vanish while a mutual linking is 1/2;',
          'three parity patterns and all 16 pairs of torsion classes passed.')


def denominator_and_example():
    from sympy import primerange
    from itertools import combinations
    inert=list(primerange(5,130))
    inert=[p for p in inert if p%3==2]
    count=0
    for a in range(1,123):
        for b in range(1,123):
            if gcd(a,b)!=1: continue
            norm=a*a+a*b+b*b
            assert norm%2==1 and norm%9!=0
            assert all(norm%p!=0 for p in inert)
            count+=1
    assert F(819,6050).denominator%25==F(819,6050).denominator%121==0
    # Extract the rational coefficients in the explicit measured charges,
    # without assuming either of their two independent radicals is rational.
    A,B=sp.symbols('A B')
    base=sp.Rational(1,4)
    q=sp.Matrix([base+A/1000,base+B/1000,base-(A+B)/4000])
    rows=sp.Matrix([[sp.expand(s).coeff(t) for s in q] for t in [A,B]])
    assert rows.nullspace()==[sp.Matrix([1,1,4])/4]
    assert sp.expand(sp.Matrix([1,1,4]).dot(q))==sp.Rational(3,2)
    values=q.subs({A:sp.sqrt(2),B:sp.sqrt(3)})
    assert all(v>0 for v in values)
    S=sum(q)
    pair_sum=sum(s*t for s,t in combinations(q,2))
    Z=sp.prod(1+s+t for s,t in combinations(q,2))
    assert sp.expand((pair_sum+2*(1+S))**2-4*Z-pair_sum**2-4*sp.prod(q))==0
    print(count,'primitive flux pairs checked; excluded prime factors 5 and 11',
          'at 819/6050, and a positive three-charge example with unique projection 3/2.')


if __name__=='__main__':
    maxwell_identity()
    half_turn_link()
    flat_cap_residues()
    denominator_and_example()
