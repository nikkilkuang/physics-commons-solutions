"""Monotone hyperbolic areas, tangent-bundle roots, and the orbifold gaps."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd

import mpmath as mp
import sympy as sp

from check_nonspherical_inverse import surface_flux


def pair_sum(items):
    return sum(a*b for a,b in combinations(items,2))


def reciprocal_lists(target,count,minimum=2):
    """Sorted cone orders using an exact finite Egyptian-fraction recursion."""
    if count==0:
        if target==0:
            yield ()
        return
    if target<=0:
        return
    stop=int(count/target)
    for a in range(max(minimum,-(-target.denominator//target.numerator)),stop+1):
        for rest in reciprocal_lists(target-F(1,a),count-1,a):
            yield (a,)+rest


def root_types(lam):
    lam=F(lam)
    ans=[]
    for n in range(1,int(168/lam)+1):
        chi=-4/(lam*n)
        for k in range(3,int(2*(2-chi))+1):
            for orders in reciprocal_lists(k-2+chi,k):
                if any(gcd(n,a)>1 for a in orders):
                    continue
                weights=[pow(n,-1,a) for a in orders]
                gluing=-chi/n+sum(F(b,a) for a,b in zip(orders,weights))
                if gluing.denominator==1:
                    ans.append((n,orders))
    return ans


def algebra():
    t=sp.symbols("t",positive=True)
    h=sp.symbols("h1:4",real=True)
    p=[a+b for a,b in combinations(h,2)]
    f=t*sp.prod(t+v for v in p)
    for i in range(3):
        a,b,c=h[i],h[(i+1)%3],h[(i+2)%3]
        left=pair_sum(h)+a*a+2*t*(t+sum(h))
        right=(t+a+b)*(t+a+c)+t*(t+b+c)
        assert sp.expand(left-right)==0
    assert sp.expand(sp.diff(f,t)-sum(sp.prod(t+p0 for j,p0 in enumerate([0,*p]) if j!=i)
                                      for i in range(4)))==0
    x=sp.Rational(3,8)
    assert 1-3*x+(1-2*x)**sp.Rational(3,2)==0
    a,b,d=sp.symbols("a b d",real=True)
    rot=lambda z:sp.Matrix([[sp.cos(z),sp.sin(z)],[-sp.sin(z),sp.cos(z)]])
    trans=sp.diag(sp.exp(d/2),sp.exp(-d/2))
    prod=rot(a)*trans*rot(b)*trans.inv()
    assert sp.simplify(sp.expand(prod.trace()/2)-(sp.cos(a)*sp.cos(b)-sp.cosh(d)*sp.sin(a)*sp.sin(b)))==0
    assert 5**3==125 and 11**2<125<12**2


def direct_checks():
    worst=mp.mpf(0)
    for scalars,delta0,chi,n in [
        (("1","1"),".93",-F(1,42),1),(("1","1"),"1.54",-F(1,24),1),
        (("1.27",".9"),"1.17",-F(1,6),1),((".82","1.04"),".55",-F(5,6),5)]:
        xs=list(map(mp.mpf,scalars));xs.append(1/mp.fprod(xs))
        delta=mp.mpf(delta0)
        K=delta**2+sum(xs)**2-4*pair_sum(xs)
        chi=mp.mpf(chi.numerator)/chi.denominator
        e=-chi/n
        area=2*mp.pi*chi/K
        length=area*delta/e
        assert K<0 and area>0
        h,_=surface_flux(xs,delta,K,area,length)
        v2=(area*length/(2*mp.pi**2))**2
        t=-n*chi/4
        av=lambda u:pair_sum(h)+2*u*(sum(h)+u)+2*mp.sqrt(u*mp.fprod(u+a+b for a,b in combinations(h,2)))
        assert mp.diff(av,t)>0
        worst=max(worst,abs(av(t)-v2)/(1+v2))
    # The small-charge universal bound is attained at the intrinsic metric
    # level, even on the negative-electric comparison branch.
    q=mp.mpf(1)/1000
    for M,chi in ((168,-mp.mpf(1)/42),(24,-mp.mpf(1)/6)):
        t=1/mp.mpf(M)
        w=-1-mp.sqrt(1-2*q/t)
        K=4/w
        delta=mp.sqrt(3+K)
        area=2*mp.pi*chi/K
        length=area*delta/(-chi)
        h,_=surface_flux([mp.mpf(1)]*3,delta,K,area,length)
        lower=3*q*q+2*t*t*(1-3*q/t+(1-2*q/t)**mp.mpf('1.5'))
        numerical=(area*length/(2*mp.pi**2))**2
        worst=max(worst,max(abs(hi+q) for hi in h),abs(numerical-lower))
    return worst


if __name__=="__main__":
    algebra()
    # The exact enumeration includes all smooth root weights, including n>1.
    for lam,first in [(168,(2,3,7)),(96,(2,3,8)),(80,(2,4,5)),(72,(2,3,9))]:
        assert root_types(lam)==[(1,first)]
    assert not root_types(100) and not root_types(169)
    types=root_types(24)
    assert (1,(2,2,2,3)) in types
    assert all(len(o)==3 for n,o in types if len(o)!=4)
    low=F(1,42)
    second=F(1,24)
    for a in range(2,11):
        for b in range(a,13):
            for c in range(b,101):
                deficit=1-F(1,a)-F(1,b)-F(1,c)
                if 0<deficit<second:
                    assert deficit==low and (a,b,c)==(2,3,7)
    mp.mp.dps=69
    error=direct_checks()
    assert error<mp.mpf('1e-54'),error
    print("Exact area identity, radical monotonicity, triangle trace and both positive gap thresholds passed.")
    print("Rigid signatures at lambda=168,96,80,72 and empty lists at 100,169.")
    print("Root bundles at lambda=24:",types)
    print("Four 5D area evaluations and two sharp small-charge intrinsic endpoints; maximum error",mp.nstr(error,10))
