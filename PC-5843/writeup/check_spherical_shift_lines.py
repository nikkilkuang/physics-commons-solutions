"""Spherical competitors along lines of fixed electric differences at any spin."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_charge_line_continuation import signed_galerkin
from check_page_area import direct_quadrature


def algebra():
    b,D,p,q,c = sp.symbols("B D p q y")
    u = 2*q-(b+1)*p
    v = (b+1)*q-2*p
    H = (b*b-D)/3
    radical = u*v*c + 2*(p-q)*H*(q*q-p*p)
    assert sp.factor(sp.Poly(radical,b).nth(1)-2*(p*p+q*q-p*q)*c) == 0
    assert sp.discriminant(3*c*c-6*c+2,c) == 12
    assert not sp.sqrt(12).is_rational

    V = sp.symbols("v:3",positive=True)
    U = [V[(i+1)%3]*V[(i+2)%3] for i in range(3)]
    h = [v-1 for v in V]
    D = sp.prod(V)
    spin = sp.symbols("r",positive=True)
    regular = ((1+sum(h))*sp.prod(h) -
               sum(a*b for a,b in combinations(h,2))**2/4 -
               (spin+1/spin-2)*D)
    other = (sum(a*b for a,b in combinations(U,2)) -
             (sum(U)-1)**2/4 - (spin+1/spin)*D)
    assert sp.factor(regular-other)==0
    y = sp.symbols("y",positive=True)
    limit = 3*y/4+3/(2*y)-1/(4*y**3)
    assert sp.factor(sp.diff(limit,y)-3*(1-1/y**2)**2/4)==0
    assert sp.factor(4*regular.subs(dict.fromkeys(V,y)) -
                     4*y**3*(limit-spin-1/spin))==0
    S, J = sp.symbols("S J", positive=True)
    total_pair = 3+2*S
    area_constant = S**2/3+2*(1+S)
    assert sp.factor(area_constant**2-4*(total_pair/3)**3 -
                     S**3*(4+3*S)/27) == 0
    assert sp.factor(y+1/y-limit-(y*y-1)**2/(4*y**3)) == 0
    assert 16**2 > 3*9**2
    delta = spin-1/spin
    assert sp.factor(2*delta**2+1+2*delta*(spin+1/spin) - (4*spin**2-3))==0

    x = sp.symbols("x")
    Ue,Vh = sp.symbols("u:3"),sp.symbols("p:3")
    d,a0,a1 = sp.symbols("d h k",nonzero=True)
    rev = (sp.prod(x+u for u in Ue)-(a0+a1*x)**2 -
           sp.prod(x-pi/d for pi in Vh))
    assert sp.factor(sp.Poly(rev,x).nth(2) - (sum(Ue)+sum(Vh)/d-a1**2))==0


def lattice_search():
    # P/Q is the square of the spin ratio. Each comparison reduces to
    # integer arithmetic before testing the sign-reversed bound.
    counts = {1:0,-1:0}
    nonconstant = {1:0,-1:0}
    for P,Q in ((4,1),(3,1),(9,4),(1,4),(2,1),(5,2),(7,3)):
        rows=[(m,n,P*m+Q*n) for m,n in product(range(-10,11),repeat=2)
              if gcd(abs(m),abs(n))==1 and P*m+Q*n]
        for (m,n,a),(u,v,b) in product(rows,repeat=2):
            d=abs(m*v-n*u)
            if not d or abs(a*b)!=d*P*Q: continue
            eps=1 if a*b>0 else -1
            if a*(eps-u-v)+b*(eps-m-n): continue
            if eps==1 and min(a,b)<0: continue
            counts[eps]+=1
            slope2=F((eps-m-n)**2*P*Q,a*a)
            if slope2:
                nonconstant[eps]+=1
            if eps==-1:
                # Upper bound at either allowed determinant-line convention.
                assert 4*slope2 - F(3,d) <= 4*max(F(P,Q),F(Q,P))-3
    assert min(nonconstant.values())>0
    return counts,nonconstant


def area_checks():
    tested=0
    for R in (F(1),F(9,8),F(4,3),F(7,4),F(2),F(7,2),F(6)):
        for h in product((F(1,10),F(1,3),F(1),F(3),F(7)),repeat=3):
            V=[R+t for t in h]
            # Original physical mu variables, independent of the alternate
            # pair-factor area equation used in smoothing.
            mu=[v-1 for v in V]
            area = ((1+sum(mu))*mu[0]*mu[1]*mu[2] -
                    sum(a*b for a,b in combinations(mu,2))**2/4 -
                    (R+1/R-2)*V[0]*V[1]*V[2])
            if area<=0: continue
            B=sum(v*w for v,w in combinations(V,2))
            assert B>4*R*R-3
            i,j,k=sorted(range(3),key=lambda i:V[i])
            U=[V[(i+1)%3]*V[(i+2)%3] for i in range(3)]
            # Compare the squared product before and after averaging two
            # complementary pair factors, checking the strict derivative sign.
            assert 4*U[i]*U[k]>(R+1/R)**2*U[j]
            qsum=(B-3)/2
            split=(R-1/R)*V[0]*V[1]*V[2]
            assert split**2<qsum**3*(4+3*qsum)/27
            const=qsum**2/3+2*(1+qsum)
            assert const-area>0 and (const-area)**2>=split**2+4*(B/3)**3
            assert ((const-area)**2==split**2+4*(B/3)**3) == (V[0]==V[1]==V[2])
            p_new=(U[i]+U[k])**2/4
            assert p_new>=U[i]*U[k]
            tested+=1
    return tested


def physical_fixtures():
    mp.mp.dps = 72
    worst=mp.mpf(0)
    loop_error=mp.mpf(0)
    eigenvalues=0
    # These integral matrices pass the product and sum tests. The roots
    # below define local spherical data with a genuinely affine shift.
    # No exterior or magnetic-bundle realization is assumed for this test.
    for r,rows,sigma in [(mp.sqrt(3),((1,-1),(1,3)),-1),
                         (mp.mpf(2),((1,2),(5,-8)),1)]:
        (m,n),(p,q)=rows
        d=abs(m*q-n*p)
        b1,b2=m*r+n/r,p*r+q/r
        slope=(3+sigma)*(1-m-n)/(2*b1)
        assert abs(b1*b2-d)<mp.mpf("1e-68")
        assert abs(slope+(3+sigma)*(1-p-q)/(2*b2))<mp.mpf("1e-68")
        discr=mp.sqrt(slope**4+576)
        roots=[(slope**2-discr)/2,mp.mpf(0),(slope**2+discr)/2]
        sstar=b1/mp.sqrt(d)
        def parameters(X,sheet):
            pairs=[d*(X-z) for z in roots]
            wo=sheet*mp.sqrt(X*(X*X-144))
            wh=sheet*mp.sqrt(mp.fprod(pairs))
            s=d*b1*(wo+slope*X)/wh
            return pairs,wo,wh,s,[wh/z for z in pairs]

        x=mp.mpf(50)
        pairs,wo,wh,s,V=parameters(x,1)
        shifts=[d*b1*(wo+slope*x),d*b2*(wo-slope*x)]
        charges=[(sum(pairs)-2*z-1)/2 for z in pairs]
        C=1+sum(charges)
        spins=[t-C for t in shifts]
        area=sum(u*v for u,v in combinations(charges,2))-sum(spins)
        assert area>0 and min(V)>max(s,1/s)
        t=1/(sum(V)-s-1/s)
        a,b=t/s,t*s
        centers=[3*t*z-1-a-b for z in V]
        vol,flux,_,_=direct_quadrature(a,b,centers,54)
        terms=intrinsic_angular_charges(a,b,centers,56)
        angular=[-sum(terms[:,i]) for i in range(2)]
        worst=max(worst,abs(vol**2-area)/area,
                  *(abs(u-v)/(1+abs(v)) for u,v in zip(flux,charges)),
                  *(abs(u-v)/(1+abs(v)) for u,v in zip(angular,spins)))

        radius=mp.mpf(10)**7
        previous=None
        for step in range(129):
            angle=2*mp.pi*step/128
            X=radius*mp.exp(mp.j*angle)
            candidate=[mp.sqrt(X*(X*X-144)),mp.sqrt(mp.fprod(d*(X-z) for z in roots))]
            if previous:
                candidate=[-w if abs(w+last)<abs(w-last) else w
                           for w,last in zip(candidate,previous)]
            else:
                start=candidate[:]
            wo,wh=candidate
            shape=d*b1*(wo+slope*X)/wh
            assert shape.real>0 and (1/shape).real>0
            norm=abs(wh)**2/d**3
            loop_error=max(loop_error,abs(wh**2/d**3-(wo**2-(slope*X)**2))/norm)
            previous=candidate
        for w,initial in zip(previous,start):
            loop_error=max(loop_error,abs(w/initial+1))
        pairs,wo,wh,s,V=parameters(radius,-1)
        assert abs(s/sstar-1)<mp.mpf('.001')
        for nmode,order in ((1,8),(3,9)):
            count,_=signed_galerkin(float(s),list(map(float,V)),nmode,order)
            eigenvalues+=count
    assert worst<mp.mpf("1e-56") and loop_error<mp.mpf("1e-66"), (worst, loop_error)
    return worst,loop_error,eigenvalues


if __name__=='__main__':
    algebra()
    counts,slopes=lattice_search()
    samples=area_checks()
    err,loops,eigs=physical_fixtures()
    print("Spherical area and single-axis identities, mean-value bound and reversed cubic: exact.")
    print("Positive and reversed lattice solutions:",counts[1],counts[-1],
          "with nonconstant slopes:",slopes[1],slopes[-1])
    print("Regular unequal-field area tests:",samples)
    print("Two five-dimensional fixtures with affine shifts; maximum scaled discrepancy",mp.nstr(err,10))
    print("Two loops flip both square roots; maximum residual",mp.nstr(loops,10),
          "and number of tested angular eigenvalues",eigs)
