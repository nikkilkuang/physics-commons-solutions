"""Affine charge-volume slices of the spherical transverse boundary problem."""
from itertools import combinations

import mpmath as mp
import sympy as sp

from check_fixed_electric_slices import truncated_reduction
from check_page_area import direct_quadrature


def pairs(values):
    return sum(x*y for x,y in combinations(values,2))


def polynomial_tests():
    q=sp.symbols("q1:4")
    t=sp.Symbol("t")
    S,P=sum(q),pairs(q)
    C=1+S
    products=[1+S-v for v in q]
    D2=sp.prod(products)
    H=pairs(products)
    X=2*C+P-t*t
    F=(P-t*t)**2+4*(sp.prod(q)-C*t*t)
    assert sp.expand(X**2-4*D2-F)==0
    assert sp.expand(H-X-C*C-t*t)==0
    # W_x D for the two actual fibration speeds, before squaring them.
    assert sp.expand((sum(products)+3)*X-4*H-2*(C*(P-t*t)-2*t*t))==0
    h=sp.symbols("h1:4",real=True)
    assert sp.expand(sp.prod(v+sp.I for v in h)
                     -(sp.prod(h)-sum(h)+sp.I*(pairs(h)-1)))==0
    c,k=sp.symbols('c k',real=True)
    pole=-c/(k+sp.I)
    assert sp.simplify((c+k*pole)**2+pole**2)==0
    assert sp.simplify(c+k*pole-sp.I*c/(k+sp.I))==0
    # A path around a third angular zero lying on the original real interval.
    x=sp.Symbol("x",real=True)
    y=x+sp.I*(1-x*x)/3
    for degree in range(7):
        endpoint=sp.Rational(1-(-1)**(degree+1),degree+1)
        assert sp.expand(sp.integrate(y**degree*sp.diff(y,x),(x,-1,1))-endpoint)==0
    assert sp.factor((3*y).subs(x,0))==sp.I
    # For h_i=sqrt(3) the ordinary homogeneous endpoint is exhibited exactly.
    h0=sp.sqrt(3)
    tau=sp.Rational(1,4)
    u=(1+h0)/2
    assert sp.expand(u*u-1-2*h0*tau)==0
    assert sp.expand(2*(1+3*tau*h0)+tau*tau*(3*h0**2-1)-2*u**3)==0
    print("The complex zero of the scale, angular ratio, branch discriminant, "
          "contour moments and the equal-density endpoint agree exactly.")


def complex_galerkin():
    fixtures=[
        (("0","0","0"),("1.9","1.15","2.4"),1),
        (("1.1","-.16",".45"),("1.8",".9","-1.2"),2),
        ((".8","-.3","-.1"),("2","-2","1"),3),
        (("-.2","-.2",".33"),("-1",".41","-1.2"),1),
    ]
    errors=[]
    for vals,slopes,n in fixtures:
        A,h=list(map(mp.mpf,vals)),list(map(mp.mpf,slopes))
        star=-(1+sum(A))/(sum(h)+mp.j)
        measured=[]
        for displacement in ("1e-5","1e-8"):
            tau=star+mp.mpf(displacement)*(1+mp.j/3)
            q=[v+tau*s for v,s in zip(A,h)]
            products=[1+sum(q)-v for v in q]
            D=mp.sqrt(mp.fprod(products))
            U=[D/p for p in products]
            z=((1+sum(q))**2+tau**2)/D
            assert abs(mp.fprod(U)-D)<mp.mpf("1e-65")*(1+abs(D))
            measured.append(truncated_reduction(U,n,z,5))
        assert measured[1]<mp.mpf("0.001") and measured[1]<measured[0]/500
        errors.append(measured[1])
    print("Order 1, 2 and 3 complex Galerkin Schur complements, scaled relative "
          "determinant errors at the smaller displacement:",
          ", ".join(mp.nstr(e,8) for e in errors))


def physical_slices():
    worst=mp.mpf(0)
    # Start with the actual five-dimensional solution, measure its observables,
    # then recover its geometry on an affine line through those measurements.
    for av,bv,values,degree in [
        (".32",".29",(".04","-.03"),1),
        (".28",".33",(".08","-.12"),3),
        (".25",".25",(".07","-.01"),2)]:
        a,b=mp.mpf(av),mp.mpf(bv)
        k=list(map(mp.mpf,values));k.append(-sum(k))
        tau,q,_,_=direct_quadrature(a,b,k,46)
        h=list(map(mp.mpf,("1.27","1.61","-.35")))
        actual_volume=tau/degree
        intercept=[q[i]/degree-actual_volume*h[i] for i in range(3)]
        Q=[degree*intercept[i]+tau*h[i] for i in range(3)]
        S=sum(Q)
        D=mp.sqrt(mp.fprod(1+S-qi for qi in Q))
        U=[D/(1+S-qi) for qi in Q]
        x=(2*(1+S)+pairs(Q)-tau**2)/D
        z=((1+S)**2+tau**2)/D
        target=[(1+a+b+v)/(3*mp.sqrt(a*b)) for v in k]
        worst=max(worst,abs(x-(a+b)/mp.sqrt(a*b)),abs(z-1/mp.sqrt(a*b)),
                  *(abs(u-t) for u,t in zip(U,target)))
    assert worst<mp.mpf("1e-44")
    print("Three direct electric/volume inversions, maximum absolute residual:",mp.nstr(worst,8))


if __name__=="__main__":
    mp.mp.dps=72
    polynomial_tests()
    complex_galerkin()
    physical_slices()
