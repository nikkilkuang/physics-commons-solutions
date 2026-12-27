"""Flux-corrected equal-spin recognition, including sign and identity branches."""

from itertools import combinations
from math import gcd
import mpmath as mp
import sympy as sp

from check_angular_charge_transfer import intrinsic_angular_charges
from check_page_area import kappa_squared
from check_nonspherical_inverse import surface_flux


def determinant_coefficients():
    # Coefficients of a polynomial in t, formed before any charge specialization.
    t=sp.Symbol("t")
    a,p,q,Y0,Y2,Y3=sp.symbols("a p q Y0 Y2 Y3")
    shift=sp.symbols("b1:4")
    pair=[sp.Poly(a*t*t+b,t) for b in shift]
    B=sum(pair[1:],pair[0])
    H=sum((u*v for u,v in combinations(pair,2)),sp.Poly(0,t))
    Z=pair[0]*pair[1]*pair[2]
    A=2*q-(B+1)*p
    b=2*(p-q)*H
    c=q*(B+1)-2*p
    y=sp.Poly(Y3*t**3+Y2*t**2+Y0,t)
    R=Z*(A*q-c*p)**2+(A*y+b*p)*(b*q+c*y)
    assert R.degree()==10
    assert sp.factor(R.nth(10)-9*a*a*p*q*(4*a**3*p*q-Y3**2))==0
    assert sp.factor(R.nth(9)+18*a*a*p*q*Y3*Y2)==0
    axis=-(B+1)*y*y+2*p*H*y-2*p*p*Z
    assert sp.factor(axis.nth(8)+3*a*Y3**2)==0
    z=sp.Symbol("z")
    assert sp.factor(axis.nth(6).subs({Y3:0,Y2:a*p*z})+
                     a**3*p**2*(3*z*z-6*z+2))==0
    assert [3*n*n-6*n+2 for n in (1,2)]==[-1,2]
    n1,n2,eps,sgn,d=sp.symbols("N1 N2 epsilon sigma d")
    f=lambda n,cc: d*n*t**3+d*(3+sgn)*(eps-n)*t*t/2+cc
    torus=sp.Poly(f(n1,shift[0])*f(n2,shift[1]),t)
    assert sp.factor(torus.nth(5)-d*d*(3+sgn)*(eps*(n1+n2)-2*n1*n2)/2)==0
    assert sp.factor(torus.nth(6)-d*d*n1*n2)==0
    x=sp.Symbol("x")
    assert sp.factor(sp.discriminant(x*x-2*d*x+eps*d,x)-4*d*(d-eps))==0
    assert sp.Poly(x**11-2,x).is_irreducible
    return R,(t,a,p,q,Y0,Y2,Y3,*shift)


def tensor_and_flat_connections():
    v1,v2,v3=sp.symbols("J1 J2 J3",real=True)
    Phi=sp.Matrix([[v1+sp.I*v2,-sp.I*v3],[-sp.I*v3,v1-sp.I*v2]])
    U=sp.diag(sp.I,-sp.I)
    flipped=-U*Phi*U.T
    j2=(flipped[0,0]-flipped[1,1])/(2*sp.I)
    j3=sp.I*flipped[0,1]
    assert sp.expand(j2+sp.I*j3)==v2-sp.I*v3
    # At the linear CP2 fixed points the determinant weight is the sum of
    # the two tangent rates. Independently integrate the anticanonical
    # curvature 3 omega_FS along the joining orbit cylinder.
    mp.mp.dps=60
    gap=mp.mpf(0)
    for weights in [(-3,1,4),(-2,0,5),(0,2,3)]:
        for i,j in combinations(range(3),2):
            rate=weights[j]-weights[i]
            integral=mp.quad(lambda r: rate*6*r/(1+r*r)**2,[0,1,mp.inf])
            wi,wj=[sum(weights)-3*weights[k] for k in (i,j)]
            gap=max(gap,abs(integral-(wi-wj)))
    assert gap<mp.mpf("1e-53")
    # The rate of the charged determinant is fractional downstairs even
    # though it is integral over the correct common lifted period.
    covers=0
    for d in range(2,13):
        for b in range(1,d):
            if gcd(b,d)!=1: continue
            for j,k in ((0,0),(1,-2),(-3,2)):
                p,q=sp.Rational(1,d)+j,sp.Rational(b,d)+k
                assert ((p+q)*d).is_integer
                assert sp.simplify((p+q)*d-(1+b+d*(j+k)))==0
                covers+=1
    chi,e,A=sp.symbols("chi e A",nonzero=True)
    curvature=2*sp.pi*chi/A
    fiber=-2*sp.pi*e/A
    assert sp.cancel(curvature+(chi/e)*fiber)==0
    return covers,gap


def positive_magnetic_plane():
    x,y,b=sp.symbols("x y b",positive=True)
    fields=sp.Matrix([x,y,1/(x*y)])
    p=[b*v*(sum(fields)-2*v) for v in fields]
    B=sp.Matrix([[0,p[2],p[1]],[p[2],0,p[0]],[p[1],p[0],0]])
    assert (B*fields-2*b*sp.ones(3,1)).applyfunc(sp.factor)==sp.zeros(3,1)
    # A singular but genuine magnetic scalar ratio. The null covector
    # has zero sum and fails to detect an equal charge triple.
    singular=sp.Matrix([[0,2,2],[2,0,0],[2,0,0]])
    assert singular*sp.Matrix([0,1,-1])==sp.zeros(3,1)
    assert singular*sp.Matrix([2,1,1])==4*sp.ones(3,1)


def transfer_fixtures(poly,variables):
    t,a,p,q,Y0,Y2,Y3,*bs=variables
    ref=sp.Rational(5,3)
    q_ref=(ref**2-1)/2
    j_ref=ref**3-1-3*q_ref
    mp.mp.dps=62
    as_mp=lambda z: mp.mpf(str(sp.N(z,65)))
    error=mp.mpf(0)
    for eps,d,core,s,N,sign in [(1,2,(2,2,2),sp.Rational(8,9),-1,1),
                                 (-1,3,(2,sp.Rational(9,4),sp.Rational(11,5)),
                                  sp.Rational(9,10),2,-1)]:
        u=list(map(sp.Rational,core))
        h=[(u[i]*u[(i+1)%3]+u[i]*u[(i+2)%3]-u[(i+1)%3]*u[(i+2)%3]-1)/2
           for i in range(3)]
        deltas=[eps*v/d-q_ref for v in h]
        B=sum(i*j for i,j in combinations(u,2))
        weight=lambda z: 2*z*z-2*sum(u)*z+B+1
        p0,q0=weight(s),s*s*weight(1/s)
        lam=sign*(N-eps*(p0+q0))
        D=sp.prod(u)
        C=1+sum(h)
        horizon=(p0*(D*s-C)+q0*(D/s-C))/d
        gamma=N*j_ref-lam*q_ref-horizon
        P=[1+eps*d*(t*t-1+i+j) for i,j in combinations(deltas,2)]
        Y=sp.Poly(d*(N*(t**3-1-3*(t*t-1)/2)-lam*(t*t-1)/2-gamma)+
                  (p0+q0)*(sum(P)-1)/2,t)
        subs={a:eps*d,p:p0,q:q0,Y0:Y.nth(0),Y2:Y.nth(2),Y3:Y.nth(3),
              **dict(zip(bs,[v.subs(t,0) for v in P]))}
        residual=sp.Poly(poly.as_expr().subs(subs),t)
        assert residual.eval(ref)==0 and not residual.is_zero
        c=1/(sum(u)-s-1/s)
        aa,bb=c/s,c*s
        k=[3*c*val-1-aa-bb for val in u]
        assert kappa_squared(aa,bb,k)>0
        direct=intrinsic_angular_charges(as_mp(aa),as_mp(bb),list(map(as_mp,k)),36)
        measured=-(as_mp(p0)*sum(direct[:,0])+as_mp(q0)*sum(direct[:,1]))/d
        error=max(error,abs(measured-as_mp(horizon)))
    assert error<mp.mpf("1e-38")
    return error


def central_relations():
    # The neutral shift in the measured charge derivative is the sum of
    # the three gauge moments, on either intrinsic branch.
    N,lam,c,L,eps,chi,e,t,shift=sp.symbols("N Lambda c L epsilon chi e t shift")
    q=(t*t-1)/2
    j=t**3-1-3*q
    left=sp.Poly(N*j-lam*q+c*(1+eps*L*(3*q+shift)),t)
    assert sp.factor(2*left.nth(2)-(3*c*eps*L-3*N-lam))==0
    assert sp.factor((-chi**3/(4*e**2))*(4*e/chi**2)+chi/e)==0
    assert sp.factor((-chi**3/(4*e**2))**2*(4*e/chi**2)**3-4/e)==0
    # Determine the sign from a five-dimensional, regular local metric
    # with positive electric parameter, also away from equal scalar values.
    worst=mp.mpf(0)
    for xy,delta,chi,e in [(("1","1"),"1.12","-0.5","0.25"),
                            ((".85","1.09"),".64","-2","0.75")]:
        fields=list(map(mp.mpf,xy));fields.append(1/mp.fprod(fields))
        delta,chi,e=map(mp.mpf,(delta,chi,e))
        k=delta*delta+sum(fields)**2-4*sum(v*w for v,w in combinations(fields,2))
        A=2*mp.pi*chi/k
        charges,J=surface_flux(fields,delta,k,A,delta*A/e)
        L=4*e/chi**2;c=-chi**3/(4*e**2)
        radical=mp.sqrt(mp.fprod(1+L*(i+j) for i,j in combinations(charges,2)))
        exterior=J+c*(1+L*sum(charges))
        assert exterior<0
        worst=max(worst,abs(exterior+c*radical))
    assert worst<mp.mpf("1e-55")
    return worst


if __name__=="__main__":
    poly,variables=determinant_coefficients()
    count,integral=tensor_and_flat_connections()
    positive_magnetic_plane()
    sphere=transfer_fixtures(poly,variables)
    central=central_relations()
    print("Degree ten/nine, zero axis, two-torus, magnetic normal and degree-eleven identities passed.")
    print(count,"fractional-cover character tests and nine projective-plane orbit integrals;",
          "maximum orbit integral discrepancy",mp.nstr(integral,10))
    print("Two independently integrated spherical projection errors, maximum",mp.nstr(sphere,10))
    print("Two independently checked negative hyperbolic radicals, maximum discrepancy",mp.nstr(central,10))
