"""Finite-fiber and uniform regularity controls for exact collars at fixed area."""

import mpmath as mp
import sympy as sp

from check_fixed_area_collars import interval_certificate
from check_rotation_electric_inverse import published_horizon


def identities():
    S,v,s,e,R,H=sp.symbols("S v sigma e R H",nonzero=True)
    M=(e+v*v)/4
    hres=-(S*S-s)/v
    rotation=(S*S-2*M*hres*S)/s
    jac=sp.factor(sp.det(sp.Matrix([rotation,hres]).jacobian([S,v])))
    values={S:7,v:-sp.Rational(7,2),s:42,e:sp.Rational(135,4)}
    j0=jac.subs(values)
    assert j0!=0 and rotation.subs(values)==-sp.Rational(13,2) and hres.subs(values)==2
    quintic=(s*(1-R)-H*v)**2-4*M**2*H**2*(s-H*v)
    assert sp.factor(quintic.subs({H:hres,R:rotation},simultaneous=True))==0
    assert sp.Poly(quintic,v).LC()==H**3/4
    T=sp.Symbol("T")
    assert sp.Poly(T**17-2,T).is_irreducible
    print("Exact map Jacobian in (S,v) at the physical rational fixture:",j0)
    print("Positive quintic leading term H^3/4 and degree-17 field fixture verified.")


def physical(R,H,e,sigma,v,S,field):
    M=(e+v*v)/4
    L=(S*S-sigma)/S
    p=L*S
    h,u=p+v,M-L-S
    U=mp.polyroots([1,-u,h,-1],maxsteps=100)
    assert all(mp.im(x)==0 and x>0 for x in U) and 0<L<S
    a,b=S/M,(S-L)/M
    k=[(3*x-u)/M for x in U]
    d,X,_=published_horizon(a,b,k,mp.mpf(1))
    _,_,drift=published_horizon(a,b,k,mp.mpf('-0.217'))
    kappa=d*mp.cbrt(mp.fprod(1-2*a+b+q for q in k))**2/3
    measured_area=kappa/(3*a*b)
    errors=[abs(d*d-e),abs(measured_area-mp.sqrt(e)/sigma),abs(drift[0]/drift[1]-R),
            abs((a-R*b)/2-H),abs(p+v-h)]
    errors.extend(abs(xx*uu-1) for xx,uu in zip(X,U,strict=True))
    if field:
        print("P=17 fixed-weight algebraic example: dimensionless area",
              mp.nstr(measured_area,19),"maximum direct discrepancy",mp.nstr(max(errors),6))
    return max(errors)


def independent():
    mp.mp.dps=100
    e=mp.mpf(135)/4
    s=mp.mpf(42)
    worst=mp.mpf(0)
    # Rational targets on both sides of each coordinate of a real open image.
    for ir,ih in ((-2,-1),(-2,1),(0,0),(3,-1),(3,1)):
        rr=-mp.mpf(13)/2+mp.mpf(ir)/2000
        hh=2+mp.mpf(ih)/1000
        def residual(S):
            v=-(S*S-s)/hh
            return (S*S-(e+v*v)*hh*S/2)/s-rr
        S=mp.findroot(residual,(mp.mpf('6.99'),mp.mpf('7.01')))
        v=-(S*S-s)/hh
        worst=max(worst,physical(rr,hh,e,s,v,S,False))
    v=-mp.mpf(7)/2-mp.mpf(2)**(-mp.mpf(1)/17)/10**6
    p=-2*v
    M=(e+v*v)/4
    S=(8*M+mp.sqrt(64*M*M+780*p))/30
    worst=max(worst,physical(-mp.mpf(13)/2,mp.mpf(2),e,S*S-p,v,S,True))
    assert worst<mp.mpf('1e-90')
    print("Five rational weight-direction targets verified in original primitive angle "
          "coordinates. Worst absolute residual, all six controls:",mp.nstr(worst,6))


if __name__=="__main__":
    identities()
    interval_certificate()
    independent()
