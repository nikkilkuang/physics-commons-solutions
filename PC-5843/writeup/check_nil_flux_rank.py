"""Integral bulk flux rank and the four order-two fibers of a Nil cut."""

from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

import mpmath as mp
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

from check_nonspherical_inverse import invert, surface_flux


def plumbing(e):
    matrix=sp.diag(-(e+2),-2,-2,-2,-2)
    for i in range(1,5):
        matrix[0,i]=matrix[i,0]=1
    return matrix


def boundary_form():
    e=sp.symbols("e",positive=True,integer=True)
    q=plumbing(e)
    assert sp.factor(q.det()+16*e)==0
    x=sp.Matrix(sp.symbols("x:5"))
    y=sp.Matrix(sp.symbols("y:5"))
    u=2*x[0]+sum(x[1:])
    v=2*y[0]+sum(y[1:])
    expanded=-(u*v)/(4*e)-sum(x[i]*y[i] for i in range(1,5))/2
    assert sp.factor((x.T*q.inv()*y)[0]-expanded)==0
    # The canonical transverse class and e times the central class differ
    # by the central plumbing row. Its order is checked in the actual cokernel.
    core=sp.eye(5)[:,0]
    tangent=sp.Matrix([-2,1,1,1,1])
    assert tangent-e*core==q[:,0]
    for value in range(1,33):
        q=plumbing(value)
        snf=smith_normal_form(q,domain=sp.ZZ)
        assert [abs(int(snf[i,i])) for i in range(5)] == [1,1,2,2,4*value]
        lift=q.inv()*tangent
        assert all(v.q in [1,2] for v in lift) and any(v.q==2 for v in lift)


def valuation_two(n):
    n=abs(n)
    assert n
    return (n & -n).bit_length()-1


def rank_two_search():
    """Compare actual fractional products with the elementary-divisor tests."""
    # Representatives include both parities of each cone weight. Their only
    # effect on squares modulo one, at fixed fiber coordinate, is via parity.
    pairs=[(a,b) for a in range(-4,5) for b in range(-4,5) if gcd(abs(a),abs(b))==1]
    cases=hits=0
    examples={}
    for e in range(1,33):
        # The presentation lets the fiber numerator be shifted by 2e. Using
        # one representative for each value tests every possible fractional square.
        for B in range(2*e):
            bit=B%2
            a2=F(-e)
            au=F(-B,2)
            u2=-F(B*B,4*e)-F(bit,2)
            for a,b in pairs:
                d=(a,b,-a-b)
                for L,c in [(1,(0,0,1)),(3,(1,-2,4))]:
                    assert sum(c)==L
                    pair_values=[]
                    for i,j in [(1,2),(2,0),(0,1)]:
                        value=c[i]*c[j]*a2+(c[i]*d[j]+c[j]*d[i])*au+d[i]*d[j]*u2
                        pair_values.append(value)
                    cases+=1
                    # Necessary condition on the integer lifts of the three
                    # products; the independent test below uses only residues.
                    if (sum(pair_values)-F(3*L*L,2)).denominator!=1:
                        continue
                    hits+=1
                    D=a*a+a*b+b*b
                    assert B%2==0 and B and valuation_two(e)==1+2*valuation_two(B//2)
                    den=u2.denominator
                    assert den%4==2 and (2*D)%den==0 and e%den==0
                    odd=den//2
                    odd_denominators=[v.denominator//gcd(v.denominator,2) for v in pair_values]
                    assert odd_denominators==[odd]*3
                    assert sum(v.denominator%2==0 for v in pair_values)==1
                    assert all(gcd(di,odd)==1 for di in d)
                    assert all(p%3==1 or (p==3 and mult==1) for p,mult in sp.factorint(odd).items())
                    if odd>1:
                        residues=[int(den*v)%odd for v in pair_values]
                        assert all(gcd(n,odd)==1 for n in residues)
                        a1,a2res=residues[:2]
                        assert (a1*a1+a1*a2res+a2res*a2res)%odd==0
                    delta=[v/(L*L) for v in pair_values]
                    changes=[v-F(1,2) for v in delta]
                    assert sum(v.denominator%4==2 for v in changes)==2
                    examples.setdefault(e,(B,d))
    print("Rank-two cap configurations with two integral scales checked, fractional matches:",cases,hits)
    print("Euler numbers in the finite test admitting a fractional match:",sorted(examples))


def surviving_fixture():
    # Ordinary negative plumbing with an additional -1 summand and a ball
    # removed. These data test topology only. No exterior metric is asserted.
    q=sp.diag(plumbing(2),sp.Integer(-1))
    base=sp.Matrix([2,0,0,0,0,1])
    alpha=base+q*sp.Matrix([0,1,0,1,0,0])
    magnetic=sp.Matrix([0,1,1,0,0,0])
    pairing=lambda a,b:(a.T*q.inv()*b)[0]
    assert all((alpha[i]-q[i,i])%2==0 for i in range(6))
    assert gcd(*map(abs,map(int,alpha)))==1
    assert pairing(magnetic,magnetic)==-sp.Rational(3,2) and pairing(alpha,magnetic)==0
    flux=(magnetic,-magnetic,alpha)
    shifts=[pairing(flux[j],flux[k]) for j,k in [(1,2),(2,0),(0,1)]]
    assert shifts==[0,0,sp.Rational(3,2)]
    h=list(map(sp.Rational,[0,sp.Rational(-1,2),-1]))
    assert [h[i]+shifts[i] for i in range(3)]==[h[(i+1)%3]+sp.Rational(1,2) for i in range(3)]
    assert alpha==sum(flux,sp.zeros(6,1))
    print("An abstract primitive characteristic rank-two fixture at e=2 has shifts",shifts)
    # Independent reconstruction on the physical Nil cover of the Page charges
    # picked by this multiset test, including the centrally projected spin.
    mp.mp.dps=72
    worst=mp.mpf(0)
    e=mp.mpf(2)
    r=1/mp.sqrt(e)+mp.sqrt(1+1/e)
    for common in (5,12,29):
        charges=[mp.mpf(common),mp.mpf(common)-mp.mpf(".5"),mp.mpf(common)-1]
        intrinsic=[charges[0],charges[1],charges[2]+mp.mpf("1.5")]
        fields,k,delta,area,length=invert(intrinsic,e,0)
        assert delta>0 and all(t>0 for t in fields)
        direct,spin=surface_flux(fields,delta,k,area,length)
        reference_root=mp.sqrt(mp.fprod(1+charges[j]+charges[k] for j,k in combinations(range(3),2)))
        tol=[abs(x-y) for x,y in zip(direct,intrinsic)]
        tol.append(abs(spin-(-r+1/r)*reference_root))
        worst=max(worst,*tol)
    assert worst<mp.mpf("1e-62"),worst
    print("Largest absolute error in the independent Nil electric and angular integrals:",mp.nstr(worst,11))


if __name__=="__main__":
    boundary_form()
    rank_two_search()
    surviving_fixture()
