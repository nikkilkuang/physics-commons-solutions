"""Finite spherical degree tests and rational charge-area examples forcing two rotations."""
from fractions import Fraction
from itertools import combinations
from math import isqrt, lcm

import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_page_area import direct_quadrature


def pair_sum(items):
    return sum(x*y for x,y in combinations(items,2))


def algebra():
    d,S,P,R,A,z,w,k=sp.symbols("d S P R A z w k")
    C=1+d*S
    B=2*C+1
    ed=3+4*d*S+d*d*(S*S+P)
    D2=C**2+d*d*P+d**3*(S*P-R)
    dx=2*C+d*d*(P-A)
    f=(P-A)**2*d*d+4*(R-S*A)*d-4*A
    assert sp.factor(dx**2-4*D2-d*d*f)==0
    assert sp.factor((B+3)*dx-4*ed-2*d*d*(d*S*(P-A)+P-3*A))==0
    det=(C+d*z)*(C+d*z+d*d*w)-D2
    row=2*z+d*(z*z+2*S*z+w-P)+d*d*((S+z)*w-(S*P-R))
    assert sp.factor(det-d*row)==0
    M=sp.Matrix([[k/d,1-k/d],[(k-1)/d,1-(k-1)/d]])
    assert M.det()==1/d and M*sp.ones(2,1)==sp.ones(2,1)
    assert all(sp.simplify(a)==0 for a in M*sp.Matrix([z+d*w,z])-sp.Matrix([z+k*w,z+(k-1)*w]))
    # For a model reference, compare its area to the unique toric area at d.
    j1,j2=sp.symbols("j1 j2")
    Aref=P-j1-j2
    Rref=(1+S)*Aref-j1*j2
    mid,split=(j1+j2)/2,(j1-j2)/2
    diff=(C+d*d*mid)**2-D2-d**4*split**2
    assert sp.factor(diff.subs(R,Rref)-d*d*(d-1)*(Aref+d*j1*j2))==0


def candidate_degrees(q,A):
    h=list(map(Fraction,q))
    A=Fraction(A)
    a,b=pair_sum(h)-A,h[0]*h[1]*h[2]-sum(h)*A
    assert a>0 and A>0
    c=lcm(a.denominator,b.denominator,A.denominator)
    v,b0,A0=int(c*a),int(c*c*b),int(c*c*A)
    M=4*(b0*b0+v*v*A0)
    degrees=set()
    for lo in range(1,isqrt(M)+1):
        if M % lo:
            continue
        hi=M//lo
        if (hi+lo-4*b0)%(2*v*v) or (hi-lo)%(2*v):
            continue
        d,y=(hi+lo-4*b0)//(2*v*v),(hi-lo)//(2*v)
        if d>=1:
            assert y*y==v*v*d*d+4*b0*d-4*A0
            degrees.add(d)
    bound=(M+1-4*b0)//(2*v*v)
    # Compare with direct rational-square testing up to the rigorous bound,
    # for the small-denominator fixtures in this verifier.
    brute=set()
    for d in range(1,bound+1):
        F=v*v*d*d+4*b0*d-4*A0
        if F>=0 and isqrt(F)**2==F:
            brute.add(d)
    assert degrees==brute
    return sorted(degrees)


def cubics():
    x,d,k=sp.symbols("x d k")
    f=x**3+12*x*x+25*x-1
    assert sp.Poly(f,x).is_irreducible and f.subs(x,0)<0<f.subs(x,sp.Rational(1,25))
    j1=3-8*x-x*x
    assert sp.rem((4+j1)*(4+x)-27,f,x)==0
    w=j1-x
    z=j1-k*w
    row=2*z+d*(z*z+6*z+w-3)+d*d*((3+z)*w-8)
    mod=sp.Poly(sp.rem(row,f,x),x)
    assert sp.factor(mod.nth(2)-2*(k-1)*(11*d*(d-k+1)+1))==0
    assert sp.factor(sp.rem(row.subs(k,1)-2*x*(d-1)*(d-2)/2,f,x))==0
    return f


def surface_checks():
    worst=mp.mpf(0)
    for charges,area,degree in [((1,1,1),mp.mpf(1)/3,1),((1,1,1),mp.mpf(1)/3,5),
                                ((1,2,3),mp.mpf(1),1),((1,2,3),mp.mpf(1),3)]:
        h=list(map(mp.mpf,charges))
        d=mp.mpf(degree)
        C=1+d*sum(h)
        factors=[1+d*(sum(h)-v) for v in h]
        D=mp.sqrt(mp.fprod(factors))
        U=[D/v for v in factors]
        x=(2*C+d*d*(pair_sum(h)-area))/D
        s=(x+mp.sqrt(x*x-4))/2
        assert 1<s<min(U)
        c=1/(sum(U)-x)
        a,b=c/s,c*s
        kfield=[3*c*ui-1-a-b for ui in U]
        vol,q,_,_=direct_quadrature(a,b,kfield,48)
        js=intrinsic_angular_charges(a,b,kfield,48)
        low,high=sorted(-sum(js[:,i])/d for i in range(2))
        F=(pair_sum(h)-area)**2*d*d+4*(mp.fprod(h)-sum(h)*area)*d-4*area
        for kax in [-2,0,1,4]:
            w=(high-low)/d
            j1,j2=low+kax*w,low+(kax-1)*w
            z=j1-kax*(j1-j2)
            row=2*z+d*(z*z+2*sum(h)*z+w-pair_sum(h)) + d*d*((sum(h)+z)*w-(sum(h)*pair_sum(h)-mp.fprod(h)))
            worst=max(worst,abs(row)/(1+abs(high)))
        worst=max(worst,abs((high-low)**2-F)/(1+F), abs((vol/d)**2-area),
                  *(abs(qi/d-hi) for qi,hi in zip(q,h)))
    x=mp.findroot(lambda z:z**3+12*z**2+25*z-1,mp.mpf(".039"))
    j1=3-8*x-x*x
    for degree in (1,2):
        d=mp.mpf(degree)
        C=1+3*d
        D=(1+2*d)**mp.mpf("1.5")
        U=(1+2*d)**mp.mpf(".5")
        s=(C+d*(x+d*(j1-x)))/D
        c=1/(3*U-s-1/s)
        a,b=c/s,c*s
        kfield=[3*c*U-1-a-b]*3
        assert min(a,b,1-a,1-b)>0 and 1<s<U
        vol,charge,_,_=direct_quadrature(a,b,kfield,48)
        js=intrinsic_angular_charges(a,b,kfield,48)
        low,high=sorted(-sum(js[:,i])/d for i in range(2))
        A=3-j1-x+(d-1)*x
        worst=max(worst,abs(low-x),abs(low+(high-low)/d-j1),abs((vol/d)**2-A),
                  *(abs(q/d-1) for q in charge))
    return worst


if __name__=='__main__':
    algebra()
    cubics()
    fixtures=[((1,1,1),Fraction(1,3)),((1,2,3),1),((1,1,1),Fraction(1,2)),
              ((1,1,1),1),((1,2,1),Fraction(2,3))]
    lists=[candidate_degrees(q,a) for q,a in fixtures]
    assert lists[:2]==[[],[]] and 1 in lists[2]
    mp.mp.dps=68
    error=surface_checks()
    assert error<mp.mpf('1e-30'),error
    print("Lattice and area identities passed; exact rational single-circle degree lists:",lists)
    print("Cubic two-candidate reduction gives k=1, d=1 or 2.")
    print("Six independent spherical volume, Page and angular integrals; maximum scaled/respective error",mp.nstr(error,10))
