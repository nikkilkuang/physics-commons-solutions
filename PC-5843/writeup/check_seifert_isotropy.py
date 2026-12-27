"""Isotropy bounds for a four-dimensional circle action and the order-one electric resonance."""

from collections import Counter
from functools import lru_cache
from math import gcd, prod

import mpmath as mp
import sympy as sp

from check_hopf_stu import gravitational_quartic


def obligatory(charts):
    counts=Counter(charts)
    left=[]
    for (a,b),n in sorted(counts.items()):
        assert a>=2 and 0<b<a and gcd(a,b)==1
        if b==a-b:
            left.extend([(a,b)]*(n%2))
        else:
            left.extend([(a,b)]*max(n-counts[a,a-b],0))
    return left


def can_meet(first,second):
    a,b=first
    h,d=second
    return (gcd(a,h)==1 and h*b%a in {1,a-1} and a*d%h in {1,h-1})


def min_vertices(charts):
    left=obligatory(charts)

    @lru_cache(None)
    def cover(rest):
        if not rest:
            return 0
        i=rest[0]
        tail=rest[1:]
        values=[1+cover(tail)]
        for pos,j in enumerate(tail):
            if can_meet(left[i],left[j]):
                values.append(1+cover(tail[:pos]+tail[pos+1:]))
        return min(values)
    return cover(tuple(range(len(left))))


def slices():
    # Weighted ball, actual isotropy seen directly on its two axes.
    total=0
    for a in range(2,43):
        for b in range(a+1,46):
            if gcd(a,b)!=1:
                continue
            weights=[(-pow(b,-1,a))%a,(-pow(a,-1,b))%b]
            for sign in (-1,1):
                charts=[(a,sign*weights[0]%a),(b,sign*weights[1]%b)]
                assert min_vertices(charts)==1
                t=(1+b*weights[0]+a*weights[1])
                assert t%(a*b)==0
                total+=1
    # Products of oriented slices can pair complementary weights. A single
    # sign reversal can force a fixed point even when the orders match.
    for k in range(2,50):
        for beta in range(1,k):
            if gcd(k,beta)==1:
                assert min_vertices([(k,beta),(k,k-beta)])==0
                assert min_vertices([(k,beta)]*2)==(0 if k==2 else 2)
    print("Checked both orientations on",total,"weighted-ball boundaries and complementary product slices.")


def tangent_examples():
    primes=list(sp.primerange(3,48))
    for n in range(3,len(primes)+1):
        alpha=primes[:n]
        assert min_vertices([(p,1) for p in alpha])==n
        # Integral star plumbing intersection / abelianization presentation
        # with central self-intersection -(n-2). Compare with the orbifold degree.
        mat=sp.diag(-(n-2),*[-p for p in alpha])
        for i in range(1,n+1):
            mat[0,i]=mat[i,0]=1
        order=abs(mat.det())
        det=(n-2)*prod(alpha)-sum(prod(alpha)//p for p in alpha)
        assert det==order and gcd(det,prod(alpha))==1
        assert gcd(*[int(prod(alpha)//p) for p in alpha])==1
    assert min_vertices([(2,1),(3,1),(7,1)])==2
    print("Distinct odd tangent weights through",primes[-1],"require",len(primes),
          "separate isolated points; three weights (2,3,7) pass the two-point incidence test.")


def spectral_control():
    a,mu,L=sp.symbols("a mu L")
    pencil=gravitational_quartic(L-1,L,0,1+2*a)
    bracket=3*(mu+2)**2*a*a+(12*mu+16)*a+8
    assert sp.expand(3*pencil.subs(L,-a*mu)-a*a*mu*mu*bracket)==0
    assert sp.factor(sp.discriminant(bracket,a)-16*(3*mu*mu-8))==0
    assert sp.factor(bracket.subs(a,-2/mu)-4*(1-6/mu)*(-1-2/mu))==0
    mp.mp.dps=60
    worst=mp.mpf("0")
    for val in ("6.0001","13.46","175.12","3456.345","528493.83"):
        m=mp.mpf(val)
        root=(-(6*m+8)+2*mp.sqrt(3*m*m-8))/(3*(m+2)**2)
        # Independent bisection on the original nonzero-L minimal quartic.
        def scalar(s):
            l=-s*m
            # Divide by L² on the open interval and continue to zero.
            return (12*s*s-12*s*l+16*s+3*l*l-12*l+8)/3
        lo,hi=-2/m,mp.mpf(0)
        for _ in range(160):
            mid=(lo+hi)/2
            if scalar(mid)>0:
                hi=mid
            else:
                lo=mid
        err=abs((lo+hi)/2-root)
        worst=max(worst,err)
        delta2=12/(1-root)-9
        assert -mp.mpf(1)/3<root<0 and 0<delta2<3
    assert worst<mp.mpf("1e-48")
    print("Exact first-order resonance on each hyperbolic orbifold. "
          "Independent bisection discrepancy on five spectral inputs:",mp.nstr(worst,4))


if __name__=="__main__":
    slices()
    tangent_examples()
    spectral_control()
