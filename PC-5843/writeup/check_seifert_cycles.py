"""Exact area and adjunction obstruction for the resolution of a Seifert circle bundle."""

from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import ceil, gcd, lcm



def continued_fraction(p,q):
    chain=[]
    while q:
        b=-(-p//q)
        chain.append(b)
        p,q=q,b*q-p
    return chain


def arm(p,q,m):
    coefficients=[]
    while q:
        m=-(-(m*q)//p)
        coefficients.append(m)
        b=-(-p//q)
        p,q=q,b*q-p
    return coefficients


def chi_graph(b0,g,charts,m):
    # Compute adjunction evaluation and square independently as integer matrices.
    multiplicities=[m]
    weights=[b0]
    edges=[]
    for alpha,beta in charts:
        start=len(weights)
        segment=continued_fraction(alpha,beta)
        weights.extend(segment)
        multiplicities.extend(arm(alpha,beta,m))
        edges.append((0,start))
        edges.extend((i,i+1) for i in range(start,len(weights)-1))
    square=-sum(b*n*n for b,n in zip(weights,multiplicities))
    square+=2*sum(multiplicities[i]*multiplicities[j] for i,j in edges)
    c1=sum((2-b)*n for b,n in zip(weights,multiplicities))-2*g*m
    assert (c1-square)%2==0
    return (c1-square)//2


def chi_ceiling(b0,g,charts,m):
    return sum(1-g+j*b0-sum(ceil(Fraction(j*beta,alpha)) for alpha,beta in charts)
               for j in range(m))


def graph_tests():
    cases=0
    for charts in [((2,1),(3,1),(7,1)),((5,3),(7,2),(11,6),(8,3)),
                   ((2,1),)*4,((7,3),(11,7),(13,12)),((3,2),(3,2),(3,2))]:
        for g in (0,1,2):
            b0=1+int(sum(Fraction(beta,alpha) for alpha,beta in charts))
            for m in range(1,61):
                assert chi_graph(b0,g,charts,m)==chi_ceiling(b0,g,charts,m)
                cases+=1
    assert chi_graph(1,0,((2,1),(3,1),(7,1)),2)==0
    # A control with large central self-intersection satisfies all finite tests.
    charts=((2,1),(3,1),(7,1))
    assert min(chi_graph(6,0,charts,m) for m in range(1,60))==1
    print("Direct plumbing intersections and the ceiling expression agree on",cases,"cycles, including a passing control.")


def tangent_roots():
    checked=0
    for alpha in combinations_with_replacement(range(2,10),3):
        orb_chi=2-len(alpha)+sum(Fraction(1,h) for h in alpha)
        if orb_chi>=0:
            continue
        for r in range(1,28):
            if gcd(r,lcm(*alpha))>1:
                continue
            charts=[(h,pow(r,-1,h)) for h in alpha]
            b0=sum(Fraction(beta,h) for h,beta in charts)-orb_chi/r
            if b0.denominator!=1:
                continue
            value=chi_graph(int(b0),0,charts,r+1)
            assert value==0
            checked+=1
    assert checked>50
    # Independent lattice accounting: no class of positive area in an actual
    # blowup basis can have c1(A)-A^2<=0.
    example_areas=(Fraction(7,9),Fraction(4,13),Fraction(1,8))
    for n in product(range(-4,5),repeat=3):
        if sum(a*v for a,v in zip(example_areas,n))>0:
            assert sum(v*(v+1) for v in n)>=2
    print("Zero adjunction half-difference for",checked,"hyperbolic tangent-root bundles by their complete integral graphs.")


if __name__=="__main__":
    graph_tests()
    tangent_roots()
