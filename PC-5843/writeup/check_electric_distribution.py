"""Exact inversion of the normalized electric distribution and independent metric checks."""
from itertools import combinations

import mpmath as mp
import sympy as sp


def invariant_identities():
    x, h, U, c, L, S, M = sp.symbols("x h U c L S M", nonzero=True)
    H = 1 + h*x + U*x**2 + x**3
    w = h - L*S
    C = U + L + S
    c_on_curve = C - w**2/4
    P = H - C*(x+w/(2*C))**2 - c_on_curve/C
    assert sp.factor(P-x*(x-L)*(x-S)) == 0
    w_at_L = (H.subs(x,L)-1)/L-M*L
    quad = (M*L**2-H.subs(x,L)-1)**2-4*(H.subs(x,L)-c*L**2)
    assert sp.factor(quad-4*L**2*(w_at_L**2/4+c-M)) == 0
    assert sp.factor(H.subs(x,S)-C*S*(S-L) - (1+S*(h+U*L+L**2))) == 0
    t = sp.Symbol("t")
    assert sp.integrate(t*(1-t)*(S-L*t),(t,0,1)) == S/6-L/12
    vals=[(v,H.subs(x,L*v)) for v in [0,sp.Rational(1,3),sp.Rational(2,3),1]]
    assert sp.expand(sp.interpolate(vals,t)-H.subs(x,L*t)) == 0
    print("Cubic, discriminant, four-quantile inverse and percentile gradient integral checked identically.")


def causal_polynomial():
    r, e, a, b, k, j = sp.symbols("r e a b k j")
    charges = [k,j,-k-j]
    c1 = -sum(z*z for z in charges)/6
    c2 = sp.prod(charges)
    B = (a+b+(a-b)*e)/2
    D = 1-(a+b)/2-3*(a-b)*e/2
    T = 1-2*D+a*b-a*a-b*b-c1
    K2 = (-9*a*a*b*b+6*a*b*(a+b+1)**2-(a+b+1)**3*(a+b-sp.Rational(1,3))
          +4*c2/3-2*c1*(a*a+b*b-a*b+c1/2-1))
    products = sp.prod(3*r+D+z for z in charges)
    G = (1-e*e)*B
    sigma_part = r/2+(1-B)/2-T/(12*r)
    tau_part = -(a-b)*(1/B-1/r)/4
    # Norm in the diagonal base metric, before squaring out the denominators.
    time_margin = 1-(3*r)**3/products*(4*sigma_part**2/(r*(1+r))+4*G*tau_part**2/r)
    scaled = sp.cancel(4*B*(1+r)*products*time_margin)
    target = (3*B*K2
              +4*B*(sp.prod(1+a+b+z for z in charges)-27*a*b)*r
              +108*a*b*(1-B)*r**2+108*a*b*r**3)
    assert sp.Poly(scaled-target,r,e,a,b,k,j).is_zero
    # The same identity at r=0 gives the determinant in primitive angles.
    H = products.subs(r,0)
    assert sp.expand(4*H-3*T**2-27*(a-b)**2*G-3*K2) == 0
    # Round boundary metric in primitive angles and the vanishing boundary flux.
    v1,v2,dt = sp.symbols("v1 v2 dt")
    sigma=(1-e)*v1/a+(1+e)*v2/b
    dphi=v2/b-v1/a
    spatial=((2*B+D-1)*sigma**2-(a-b)*(1-e**2)*sigma*dphi+G*dphi**2)/4
    C1,C2=(1-e)/(2*a),(1+e)/(2*b)
    assert sp.factor(spatial-dt*sigma+(C1+C2)*dt**2
                     -C1*(v1-dt)**2-C2*(v2-dt)**2) == 0
    y=C1/(C1+C2)
    assert sp.factor(y.diff(e)**2/(4*y*(1-y))-1/(4*G*(C1+C2))) == 0
    for z in charges:
        lead=(1-B)/2-(D+z)/6
        assert sp.expand(lead-(2-a-b-z)/6) == 0
        assert sp.factor(lead*sigma-(2-a-b-z)*e*dphi/6-lead*(v1/a+v2/b)) == 0
    print("Full time-function polynomial, primitive volume, round boundary and leading gauge fields verified.")


def fixtures():
    R = sp.Rational
    # The fixture includes the published squared spin parameters and traceless charges.
    return [
        ([1,1,1], R(59,4),R(1,4),[(2,R(8,21),R(7,21),[0,0,0]),
                                   (86,R(344,357),R(343,357),[0,0,0])]),
        ([R(1,2),1,2], sp.Integer(14),R(1,4),[(2,R(8,23),R(7,23),[R(-8,23),R(-2,23),R(10,23)]),
                                             (90,R(360,375),R(359,375),[R(-8,375),R(-2,375),R(10,375)])])
    ]


def exact_models():
    for u,d2,L,entries in fixtures():
        u=list(map(sp.sympify,u))
        U=sum(u); h=sum(1/z for z in u)
        HL=sp.prod(L+v for v in u)
        expected=[sp.simplify((2+h*L+sign*2*sp.sqrt(HL-d2*L**2/4))/L**2)
                  for sign in (-1,1)]
        assert expected == [row[0] for row in entries]
        areas=[]
        for S,a,b,charges in entries:
            C=U+L+S
            assert a==S/C and b==(S-L)/C
            assert charges==[sp.cancel(3*(v-U/3)/C) for v in u]
            assert min(1-2*a+b+v for v in charges)>0
            # Original KLR angular-momentum/area convention (AreaUcubed in hep-th/0601156).
            R=sp.sqrt(a/b)
            T=[(1+a+b+z)/(3*sp.sqrt(a*b)) for z in charges]
            mu=[z-1 for z in T]
            pair=sum(i*j for i,j in combinations(mu,2))
            klr=(1+sum(mu))*sp.prod(mu)-pair**2/4-(R+1/R-2)*sp.prod(T)
            intrinsic=d2/(4*S**2*(S-L)**2)
            assert sp.radsimp(sp.expand(klr-intrinsic)) == 0
            areas.append(sp.factor(1/(S*(S-L))))
        ratio=areas[0]/areas[1]
        print("Pole scalars (inverse)",u,"; squared maximum",d2,
              "; normalized areas A/(pi^2 d)",areas,"; area ratio",ratio)
    print("Both roots and all four physical areas also agree exactly with the original KLR area formula.")


def numeric_metric():
    mp.mp.dps=80
    to_mp=lambda value:mp.mpf(str(sp.N(value,90)))
    maxerr=mp.mpf(0)
    for u_in,d2_in,L_in,entries in fixtures():
        u=list(map(to_mp,u_in));d=mp.sqrt(to_mp(d2_in));L=to_mp(L_in)
        for S_in,a_in,b_in,k_in in entries:
            a,b,S=map(to_mp,(a_in,b_in,S_in)); k=list(map(to_mp,k_in))
            c1=sum(i*j for i,j in combinations(k,2))/3
            K=mp.sqrt(-9*a*a*b*b+6*a*b*(1+a+b)**2-(1+a+b)**3*(a+b-mp.mpf(1)/3)
                      +4*mp.fprod(k)/3-2*c1*(a*a+b*b-a*b+c1/2-1))

            def fields(e):
                B=(a+b+(a-b)*e)/2
                G=(1-e**2)*B
                D=1-(a+b)/2-3*(a-b)*e/2
                T=1-2*D+a*b-a*a-b*b-c1
                Hroot=mp.root(mp.fprod(D+z for z in k),3)
                sigma=mp.matrix([(1-e)/a,(1+e)/b]); tau=G*mp.matrix([1/a,-1/b])
                ang=(T**2+K**2)/(16*G*Hroot**2)*(tau*tau.T)
                ang+=(4*Hroot**3-3*T**2)/(48*Hroot**2)*(sigma*sigma.T)
                ang+=3*T*(a-b)/(16*Hroot**2)*(sigma*tau.T+tau*sigma.T)
                gee=Hroot/(12*G)
                return 3*K/Hroot**2,[Hroot/(D+z) for z in k],mp.sqrt(mp.det(ang)*gee),gee

            dens=K/(24*a*b)
            # Reconstruct distribution and energy using the primitive-angle three-metric,
            # without using the s-coordinate volume and inverse metric.
            for e in [mp.mpf(i)/9 for i in range(-8,9)]:
                value,scalar,vol,gee=fields(e)
                s=L*(1-e)/2
                H=mp.fprod(s+z for z in u)
                errors=[abs(value/d*H**(mp.mpf(2)/3)-1), abs(vol/dens-1)]
                errors.extend(abs(scalar[i]*(s+u[i])/mp.root(H,3)-1) for i in range(3))
                maxerr=max(maxerr,*errors)
            def integrand(e):
                el,_,rho,grr=fields(e)
                return mp.sqrt(d/el)*rho/(16*grr*dens)
            grad=mp.quad(integrand,[-1,0,1])/2
            maxerr=max(maxerr,abs(6*grad+L/2-S))
    assert maxerr<mp.mpf('1e-68')
    print("Primitive metric densities, fields, and independent integration of the percentile gradient:",mp.nstr(maxerr,6))


if __name__=="__main__":
    invariant_identities()
    causal_polynomial()
    exact_models()
    numeric_metric()
