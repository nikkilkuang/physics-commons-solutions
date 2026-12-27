"""Exact toricity certificates from area and electric data alone."""

import mpmath as mp
import sympy as sp

from check_peak_area_bound import direct_geometry, finite_field_certificate
from check_rotation_electric_inverse import published_horizon


def algebra():
    S,p,s,R,e,h,u,W=sp.symbols('S p sigma R e h u W')
    P=sp.expand(S*(S**2-h-s)**2+(e-4*u)*S-8*S**2+4*s)
    assert sp.Poly(P,S).degree()==5
    assert sp.factor(sp.discriminant(P,s)-16*(S**3+(u-e/4)*S**2+h*S+1))==0
    slope_poly=(R-2)*p**2-((R+1)*S**2+2*u*S+R*h)*p+(R-1)*h*S**2
    volume_poly=W*S*(S**2-p)**2-4*S*(u+S)-4*p+S*(h-p)**2
    physical_R=(S*S*(h-p)+2*(u*S+S*S+p)*p)/((S*S-p)*(h-p))
    assert sp.factor(slope_poly.subs(R,physical_R))==0
    assert sp.factor(volume_poly.subs({p:S**2-s,W:e/s**2},simultaneous=True)-P)==0
    resultant=sp.Poly(sp.resultant(slope_poly,volume_poly,p),S)
    assert resultant.degree()==10 and resultant.TC()==0
    assert sp.factor(resultant.LC()-W*((R+1)**2+9*W))==0
    rv=sp.factor(physical_R.subs(p,S**2-s))
    X,Y=sp.fraction(rv)
    assert sp.degree(X,S)==4 and sp.degree(Y,S)==2
    print("Area quintic discriminant, rational direction quartic, and degree-nine "
          "nonzero resultant certificate all verified exactly.")


def rational_fixture(U,lower,polynomial):
    S=sp.Symbol('S')
    h=sum(1/x for x in U)
    u=sum(U)
    e,s=sp.Integer(36),sp.Integer(30)
    P=sp.Poly(S*(S*S-h-s)**2+(e-4*u)*S-8*S*S+4*s,S).clear_denoms()[1].primitive()[1]
    assert sp.expand(P.as_expr()-polynomial)==0
    finite_field_certificate(P,17)
    L=lower*(lower*h+3)/(lower**3+1)
    w=(3*lower**2-h)/(lower**3+1)
    sig=lower*(lower-L)
    peak=4*(u+lower+L)-w*w
    assert lower**3-h*lower-2>0 and sig>15 and peak<36
    # The excluded homogeneous cover is smaller than the physical area 1/5.
    assert 16*6*5 < (36+h**2-4*u)**2
    assert (e+h*h-4*u)**2>16*s
    # At S^2=s+h, the positive square root can be cleared directly.
    assert (4*s+8*h)**2 > (e-4*u)**2*(s+h) and e>4*u
    intervals=P.intervals(eps=sp.Rational(1,10**80))
    positive=[(a,b) for ((a,b),m) in intervals if a>0 and a*a>s]
    assert len(positive)==2
    print("h,u =",h,u,"certificate at S =",lower,"gives sigma =",sig,"and e =",peak,
          "; degree-five horizon equation irreducible modulo 17.")
    return positive


def raw(field,intervals):
    U=[mp.mpf(x.p)/int(x.q) for x in field]
    h=sum(1/x for x in U);u=sum(U)
    errors=[]
    directions=[]
    for lo,hi in intervals:
        s=(lo+hi)/2
        S=mp.mpf(int(s.p))/int(s.q)
        L=S-30/S
        M=u+L+S
        a,b=S/M,(S-L)/M
        electric,volume,k=direct_geometry(a,b,U)
        d,X,theta=published_horizon(a,b,k,mp.mpf('0.283'))
        dmax,xmax,_=published_horizon(a,b,k,mp.mpf(1))
        direction=theta[0]/theta[1]
        expected=(S+2*M*L*S/(h-L*S))/(S-L)
        errors.extend([abs(electric-36),abs(volume-mp.mpf(1)/5),abs(expected-direction),
                       abs(dmax-6),*(abs(x*y-1) for x,y in zip(xmax,U,strict=True))])
        assert d<dmax and min(a,b)>0 and max(a,b)<1
        directions.append(direction)
    assert directions[0]>1 and directions[1]<-1
    assert max(errors)<mp.mpf('1e-72'),max(errors)
    print("Direct primitive metric directions",*[mp.nstr(k,17) for k in directions],
          "maximum discrepancy",mp.nstr(max(errors),6))


def control_families():
    # Deliberately test reducible specializations as well as irreducible ones.
    T=sp.Symbol("T")
    stats=[]
    for h,u,e in ((sp.Integer(3),sp.Integer(3),36),
                  (sp.Rational(7,2),sp.Rational(7,2),36)):
        degrees=[]
        for n in range(1,17):
            sigma=30+sp.Rational(1,n)
            poly=sp.Poly(T*(T*T-sigma-h)**2+(e-4*u)*T-8*T*T+4*sigma,T)
            degrees.append(max(f.degree() for f,_ in sp.factor_list(poly)[1]))
        stats.append(degrees)
        # A regular degree-1 root from L=1,S=7, h=u=7/2, sigma=42 is rational.
    h=u=sp.Rational(7,2);e=sp.Rational(135,4);s=sp.Integer(42)
    P=sp.Poly(T*(T*T-s-h)**2+(e-4*u)*T-8*T*T+4*s,T)
    assert P.eval(7)==0
    print("Largest factor degrees at the first 16 rational area specializations about 30:",stats)
    print("The rational exceptional control at S=7 has a linear factor.")


if __name__=="__main__":
    algebra()
    T=sp.Symbol('S')
    mp.mp.dps=100
    U=[sp.Integer(1)]*3
    P=T**5-66*T**3-8*T**2+1113*T+120
    raw(U,rational_fixture(U,sp.Integer(5),P))
    U=[sp.Rational(1,2),sp.Integer(1),sp.Integer(2)]
    P=4*T**5-268*T**3-32*T**2+4577*T+480
    raw(U,rational_fixture(U,sp.Rational(9,2),P))
    control_families()
