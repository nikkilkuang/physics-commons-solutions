"""Exact-curvature competitors at prescribed KLR spin ratio and charge differences."""
from fractions import Fraction
from itertools import combinations
from math import gcd, prod

import mpmath as mp
import sympy as sp

from check_nonspherical_inverse import invert, surface_flux


def spherical_labels():
    B,D,p,q,s,w,y=sp.symbols("B d p q s w y")
    H=(B*B-D)/3
    A=2*q-(B+1)*p
    C=(B+1)*q-2*p
    B0=2*(p-q)*H
    odd=A*C*y+B0*(q*q-p*p)
    assert sp.factor(sp.expand(A*q+C*p)-2*(q*q-p*p))==0
    assert sp.factor(sp.Poly(odd,B).nth(1)-2*(p*p+q*q-p*q)*y)==0
    assert sp.factor(sp.Poly(odd.subs(y,0),B).nth(2)-
                     2*(p-q)*(q*q-p*p)/3)==0
    r=sp.symbols("r",positive=True)
    # The two generator rows have sums one and determinant +/- one.
    count=0
    for ratio in (Fraction(4,7),Fraction(5,3),Fraction(3,1),Fraction(1,4)):
        for j in range(-47,48):
            for orientation in (-1,1):
                k=j-orientation
                b1,b2=(t*ratio+(1-t)/ratio for t in (j,k))
                assert b1-b2==orientation*(ratio-1/ratio)
                if b1*b2==1 and min(b1,b2)>0:
                    assert sorted((b1,b2))==sorted((ratio,1/ratio))
                count+=1
    C,e,N,lam,x,S=sp.symbols("C e N lambda x S")
    ref=sp.symbols("z0:3")
    Z=lambda x:sp.prod(x+u for u in ref)
    assert sp.Poly(Z(x)-Z(x-1),x).nth(2)==3
    m,n=sp.symbols("m n")
    assert sp.factor(r*(m*r+n/r+m+n)-(r+1)*(m*r+n))==0
    assert sp.factor((-(-4/N)**3/(4*(4/N**2)**2))-N)==0
    return count


def finite_seifert_tests():
    # The elementary denominator condition gives exactly 1 and 2, and
    # the AM-GM endpoint at each admissible cone count has the stated size.
    possible=[N for N in range(1,1001)
              if gcd(Fraction(4,N*N).denominator,N)==1]
    assert possible==[1,2]
    checks=[]
    for N,orders in [(1,[2]*12),(2,[3]*6)]:
        chi=-4//N;e=Fraction(4,N*N)
        assert 2-len(orders)+sum(Fraction(1,a) for a in orders)==chi
        b=[pow(N,-1,a) for a in orders]
        degree=-e
        integral=degree-sum(Fraction(v,a) for v,a in zip(b,orders))
        assert integral.denominator==1
        # Abelianized Seifert relations, including the central regular fiber.
        K=sp.diag(*orders,integral.numerator)
        for i,bi in enumerate(b):
            K[i,-1]=bi
            K[-1,i]=-1
        assert abs(K.det())==e*prod(orders)
        amin=2 if N==1 else 3
        mass=2-chi
        hi=mass*amin//(amin-1)
        assert hi==len(orders)
        candidates=[Fraction(k,k-mass)**k for k in range(mass+1,hi+1)]
        assert candidates==sorted(candidates,reverse=True)
        assert min(candidates)*e==abs(K.det())
        checks.append(int(abs(K.det())))
    return checks


def physical_hyperbolic_alternatives():
    mp.mp.dps=73
    worst=mp.mpf(0)
    for numerator,denominator,x,h in [
            (2,1,3,('0','.25','.5')),
            (3,1,6,('0','.125','.75')),
            (5,3,5,('-.3','.6','1.42')),
            (4,5,4,('0','0','0'))]:
        r=mp.mpf(numerator)/denominator
        m,n=(-denominator,numerator) if numerator>denominator else (denominator,-numerator)
        N=m+n
        chis=-mp.mpf(4)/N; e=mp.mpf(4)/N**2
        q=[mp.mpf(x-1)/2+mp.mpf(t) for t in h]
        S=sum(q);C=1+S
        D=mp.sqrt(mp.fprod(1+a+b for a,b in combinations(q,2)))
        j=(r*D-C,D/r-C)
        P=sum(a*b for a,b in combinations(q,2))
        reference_area=P-sum(j)
        # Select a regular scale if this spin is too unequal at the first point.
        if reference_area<=0:
            x=100
            q=[mp.mpf(x-1)/2+mp.mpf(t) for t in h]
            S=sum(q);C=1+S
            D=mp.sqrt(mp.fprod(1+a+b for a,b in combinations(q,2)))
            j=(r*D-C,D/r-C)
            P=sum(a*b for a,b in combinations(q,2))
            reference_area=P-sum(j)
        assert reference_area>0
        V=[D/(C-qi) for qi in q]
        assert min(V)>max(r,1/r)
        fields,k,delta,area,length=invert(q,e,chis)
        assert delta>0 and k<0 and min(fields)>0
        actual,angular=surface_flux(fields,delta,k,area,length)
        volume2=(length*area/(2*mp.pi**2))**2
        assert min(q)>0
        worst=max(worst,*(abs(h1-h2)/(1+abs(h2)) for h1,h2 in zip(actual,q)),
                  abs(angular-m*j[0]-n*j[1])/(1+abs(angular)),
                  abs(volume2-reference_area-(r+1/r+2)*D)/volume2)
    assert worst<mp.mpf("1e-60")
    return worst


if __name__=="__main__":
    print(spherical_labels(),"signed unit-lattice bases: the recovered positive spin pair is unique.")
    print("Admissible N=1,2 and sharp first-homology orders",finite_seifert_tests())
    print("Four independently integrated central cuts and area gaps, maximum normalized error",
          mp.nstr(physical_hyperbolic_alternatives(),9))
