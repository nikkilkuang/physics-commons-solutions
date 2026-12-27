"""Exact checks of the smooth-ring resonance in magnetic dipole variables."""

from fractions import Fraction
from math import gcd, isqrt
from itertools import product

import mpmath as mp
import sympy as sp


def horizon_pair(p, q):
    u, v = 1+2*p, 1+2*q
    M = u*u+u*v+v*v-u-v
    B = u*v*(u+v-1)
    return M, B


def symbolic_charge_map():
    x,y = sp.symbols("x y", real=True)
    shares = [x,y,1-x-y]
    delta = 2*sum(s*s for s in shares)-1
    dipoles = [s*(1-2*s)/delta for s in shares]
    b = [1+2*d for d in dipoles]
    pair_sum=sum(b[i]*b[j] for i,j in ((0,1),(1,2),(2,0)))
    assert sp.factor(sum(dipoles)+1)==0
    assert sp.factor(delta*pair_sum**2+sp.prod(b))==0
    for i,j,k in ((0,1,2),(1,2,0),(2,0,1)):
        assert sp.factor(b[j]*b[k]/pair_sum-(1-2*shares[i]))==0

    # Reconstruct positive scalars and integrate dA from the published potential.
    mp.mp.dps = 65
    residual = mp.mpf(0)
    for p0,q0 in [(1,1),(2,2),(3,10),(9,28),(97,630),(mp.mpf(2)/3,mp.mpf(13)/5)]:
        p,q = mp.mpf(p0), mp.mpf(q0)
        b=[1+2*p,1+2*q,-1-2*p-2*q]
        p2=sum(b[i]*b[j] for i,j in ((0,1),(1,2),(2,0)))
        yy=[(1-b[j]*b[k]/p2)/2 for j,k in ((1,2),(0,2),(0,1))]
        X=[s/mp.root(mp.fprod(yy),3) for s in yy]
        T=sum(X)
        L=T*T-4*(X[0]*X[1]+X[1]*X[2]+X[2]*X[0])
        assert min(X)>0 and L>0
        M,B=horizon_pair(p,q)
        dif=abs((T*T/L)/(M*M/B)-1)
        residual=max(residual,dif)
        for Xi, expected in zip(X,(p,q,-1-p-q)):
            # Unit g. The 2pi azimuthal integral leaves a factor 1/2.
            measured=mp.quad(lambda angle: Xi*(T-2*Xi)*mp.sin(angle)/(2*L),[0,mp.pi])
            residual=max(residual,abs(measured/expected-1))
    assert residual<mp.mpf("1e-58")
    print("Dipole map and scalar inverse exact; largest 65-digit direct flux/ratio error",mp.nstr(residual,8))


def finite_divisors(a,b):
    assert gcd(a,b)==1 and a>b>0
    D=a*a-b*b
    pairs=[]
    for k in sp.divisors(D):
        l=D//k
        if k>=l:
            break
        x,rx=divmod(k+l,2*a)
        y,ry=divmod(l-k,2*b)
        if not rx and not ry and x%2 and y%2 and x>1:
            pairs.append(((x-1)//2,(y-1)//2))
    return sorted(pairs)


def independent_rows(a,b):
    pairs=[]
    # Derive j by exact square root for all n in the proved necessary bound.
    for n in range(1,(a-2)//4+1):
        tri,rem=divmod(a*a*n*(n+1),b*b)
        jroot=isqrt(1+4*tri)
        if not rem and jroot*jroot==1+4*tri:
            pairs.append((n,(jroot-1)//2))
    return pairs


def exact_exclusions():
    d=sp.symbols("d",positive=True)
    for u,v,expected in [
        ((d*d+1)/2,(d*d+1)/2,(3*d*d-1)/(2*d)),
        ((3*d*d+1)/4,3*(3*d*d+1)/4,(13*d*d-1)/(4*d))
    ]:
        M=u*u+u*v+v*v-u-v
        B=u*v*(u+v-1)
        assert sp.factor(M*M/B-expected**2)==0
    nonresonant=0
    for d0 in (3,5,7,9,11,13,17,19,23,25,27,49,81,125):
        for u,v in [((d0*d0+1)//2, (d0*d0+1)//2),
                    ((3*d0*d0+1)//4, 3*((3*d0*d0+1)//4))]:
            p,q=(u-1)//2,(v-1)//2
            M,B=horizon_pair(p,q)
            rho=Fraction(M,isqrt(B))
            assert isqrt(B)**2==B and rho.denominator==d0
            assert rho.numerator<4*d0*d0-2
            assert finite_divisors(rho.numerator,d0)==[]
            assert independent_rows(rho.numerator,d0)==[]
            nonresonant+=1
    ordinary=horizon_pair(1,1)
    assert Fraction(ordinary[0]**2,ordinary[1])==Fraction(49,5)
    assert 5*48*49==49*15*16
    bounded=horizon_pair(97,630)
    assert Fraction(bounded[0]**2,bounded[1])==99**2
    assert (2,242) in finite_divisors(99,1)
    assert finite_divisors(99,1)==independent_rows(99,1)
    print("Prime-power exclusions checked separately on",nonresonant,"flux triples;",
          "resonant controls (1,1,-3): (15,48) and (97,630,-728): (2,242).")


def pell_progression():
    # For R=49/5 use D=245 and find a positive norm-one unit by direct search.
    D=245
    q=1
    while isqrt(1+D*q*q)**2!=1+D*q*q:
        q+=1
    a,b=isqrt(1+D*q*q),q
    u,v=a,b
    while (u%10,v%10)!=(1,0):
        u,v=a*u+D*b*v,b*u+a*v
    A,B=5,1
    for _ in range(6):
        A,B=u*A+D*v*B,v*A+u*B
        assert A%10==5 and B%2==1
        n,j=(B-1)//2,(A//5-1)//2
        assert n>0 and 5*j*(j+1)==49*n*(n+1)
    print("Six unbounded-family nonsquare resonances checked by direct integer recurrence.")


def density_congruences():
    for ell in sp.primerange(5,100):
        square={t*t%ell for t in range(ell)}
        failures=sum(u*v*(u+v-1)%ell not in square for u,v in product(range(ell),repeat=2))
        assert failures==(ell-1)*(ell-3)//2
    count=0
    hits=[]
    for q in range(1,701):
        for p in range(1,q+1):
            M,B=horizon_pair(p,q)
            root=isqrt(B)
            if root*root==B:
                slope=Fraction(M,root)
                from_divisors=finite_divisors(slope.numerator,slope.denominator)
                assert from_divisors==independent_rows(slope.numerator,slope.denominator)
                count+=1
                hits.extend((p,q,n,j) for n,j in from_divisors)
    assert count==285 and hits==[(97,630,2,242)]
    print("1 <= p <= q <= 700: 285 square slopes among 245350 unordered pairs;",
          "all square-slope resonances",hits)


if __name__=="__main__":
    symbolic_charge_map()
    exact_exclusions()
    pell_progression()
    density_congruences()
