"""Exact nonlinear time-curvature resonances at fixed rotation, electric peak, and area."""

import mpmath as mp
import sympy as sp

from check_rotation_electric_inverse import published_horizon


def identities():
    I,J,e,L,S,v,B = sp.symbols("I J e L S v B",nonzero=True)
    M=(e+v*v)/4
    p=L*S
    direction_relation=2*v*((-J/I-1)*S+(J/I)*L)-p*(v*v+e)
    weight=((I+J)*S-J*L)/(2*M)
    assert sp.factor(direction_relation+4*M*v*(weight/I+p/v)) == 0
    h=sp.Symbol("h")
    D=sp.Symbol("D",positive=True)
    vv=-I*h/(D-I)
    pp=D*h/(D-I)
    assert sp.factor(pp+vv-h) == 0 and sp.factor(-I*pp/vv-D) == 0
    # The constant-area equation has genuine degree five in a transcendental v.
    A=sp.Symbol("A",positive=True)
    p=-D*v/I
    P=((I+J)*A+I*p)**2-4*M**2*D**2*(A+p)
    assert sp.Poly(P,v).degree()==5 and sp.factor(sp.Poly(P,v).LC()-D**3/(4*I))==0
    kappa = 2*sp.factorial(1)*sp.factorial(12)/sp.factorial(15)
    assert kappa == sp.Rational(1,1365)
    print("Weight -I LS/v, the quadratic area field, the nonzero degree-five obstruction, "
          "and the helicity factor 1/1365 are exact.")


def interval_certificate():
    Q=sp.Rational
    elo = ehi = Q(135,4)
    vlo,vhi = -Q(7,2)-Q(1,10**6),-Q(7,2)
    plo,phi = -2*vhi,-2*vlo
    hlo,hhi = -vhi,-vlo
    mlo,mhi = (elo+vhi**2)/4,(ehi+vlo**2)/4
    slo,shi=Q(6999,1000),Q(7001,1000)
    assert 15*slo**2-8*mlo*slo-13*plo < 0
    assert 15*shi**2-8*mhi*shi-13*phi > 0
    llo,lhi=plo/shi,phi/slo
    assert Q(999,1000)<llo<lhi<Q(1001,1000)
    ulo,uhi=mlo-lhi-shi,mhi-llo-slo
    assert Q(3498,1000)<ulo<uhi<Q(3503,1000)
    for x,sign in ((Q(2,5),-1),(Q(3,5),1),(Q(9,10),1),(Q(11,10),-1),
                   (Q(19,10),-1),(Q(21,10),1)):
        bounds=[x**3-p*x*x+q*x-1 for p in (ulo,uhi) for q in (hlo,hhi)]
        assert min(sign*y for y in bounds)>0
    assert lhi<slo
    print("Six rational signs isolate three positive reciprocal scalars over the whole "
          "Liouville-parameter interval; both axes and the electric square are regular.")


def numerical_independent():
    mp.mp.dps=110
    e=mp.mpf(135)/4
    liouville=sum(mp.mpf(10)**(-int(sp.factorial(j))) for j in range(1,6))
    v=-mp.mpf(7)/2-liouville/mp.mpf(10)**6
    p,h=-2*v,-v
    M=(e+v*v)/4
    S=(8*M+mp.sqrt(64*M*M+780*p))/30
    L=p/S
    u=M-L-S
    U=sorted(mp.polyroots([1,-u,h,-1],maxsteps=200))
    a,b=S/M,(S-L)/M
    k=[(3*x-u)/M for x in U]
    d,X,_=published_horizon(a,b,k,mp.mpf(1))
    _,_,angular=published_horizon(a,b,k,mp.mpf('0.14'))
    kappa=d*mp.cbrt(mp.fprod(1-2*a+b+x for x in k))**2/3
    V=kappa/(3*a*b)
    expected=mp.sqrt(e)/(S*(S-L))
    errors=[abs(d*d-e),abs(2*angular[0]+13*angular[1])/mp.norm(angular),
            abs(2*a+13*b-8),abs(V-expected)]
    errors.extend(abs(x*y-1) for x,y in zip(U,X,strict=True))
    assert max(errors)<mp.mpf('1e-102')
    print("Independent metric: V =",mp.nstr(V,17),"spin parameters",mp.nstr(a,15),mp.nstr(b,15),
          "maximum absolute/projective discrepancy",mp.nstr(max(errors),6))


if __name__=="__main__":
    identities()
    interval_certificate()
    numerical_independent()
