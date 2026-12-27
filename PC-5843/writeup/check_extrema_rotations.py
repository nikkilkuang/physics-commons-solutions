"""Quadratic conjugation of the primitive angular direction from electric extrema."""
from fractions import Fraction
from math import gcd, isqrt

import sympy as sp


def algebra():
    S,T,h,U,L,c=sp.symbols("S T h U L c",nonzero=True)
    f=lambda s:s*(h+2*U*L+2*L**2+L*s)
    g=lambda s:(s-L)*(h-L*s)
    delta=c+h**2/4-U
    skew=sp.cancel((f(S)*g(T)-f(T)*g(S))/(S-T))
    symmetric,rest,variables=sp.symmetrize(skew,[S,T],formal=True)
    assert rest==0
    xy={variables[0][0]:2*(2+h*L)/L**2,variables[1][0]:4*(delta-L)/L**2}
    test=4*(3*L**2+2*U*L+2*h)*(delta-L)-h*L*(4+3*h*L+2*U*L**2+2*L**3)
    assert sp.cancel(L*symmetric.subs(xy)-test)==0
    # Independent symbolic comparison to the drift from the unified stationary one-form.
    u,v=sp.symbols("u v",nonzero=True)
    a3=1/(u*v); values=[u,v,a3]
    H=sum(1/q for q in values); V=sum(values)
    M=V+L+S
    a,b=S/M,(S-L)/M
    k=[(3*q-V)/M for q in values]
    star=1-a-b-a*b+a*a+b*b-sum(q**2 for q in k)/6
    assert sp.factor(a*(star+3*(a-b))*g(S).subs(h,H)-b*(star-3*(a-b))*f(S).subs({h:H,U:V}))==0
    print("Quadratic conjugation determinant, unique exceptional strength, and independent unified drift checked exactly.")


def models():
    d=sp.symbols("d",positive=True)
    for u,L,maxsq,exception in [
        ([1,1,1],sp.Rational(1,2),54,sp.Rational(171,26)),
        ([sp.Rational(1,2),1,2],sp.Rational(1,4),135,sp.Rational(7881,2288))
    ]:
        u=list(map(sp.sympify,u))
        h=sum(1/x for x in u); U=sum(u)
        H=sp.prod(v+L for v in u)
        assert 4*H/L**2==maxsq
        delta_star=L+h*L*(4+3*h*L+2*U*L**2+2*L**3)/(4*(3*L**2+2*U*L+2*h))
        assert 4*(delta_star+U-h*h/4)==exception
        assert (sp.factorint(sp.numer(H)).get(3,0)-sp.factorint(sp.denom(H)).get(3,0))%2
        assert not sp.sqrt(exception).is_rational
        for p in [1,3] if u[0]==1 else [1,4]:
            D=H-L**2*p**2/4
            roots=[sp.factor((2+h*L+sgn*2*sp.sqrt(D))/L**2) for sgn in [-1,1]]
            sl=[sp.radsimp(S*(h+2*U*L+2*L**2+L*S)/((S-L)*(h-L*S))) for S in roots]
            assert all(x.is_rational is False for x in sl)
            print("d/g",p,"L",L,"largest roots",roots,"; slopes",*[sp.N(x,12) for x in sl])
    # Equality case with a genuinely irrational conjugate pair and exactly rational drift.
    h=U=sp.Integer(3); L=sp.Rational(1,2); d2=sp.Rational(171,26)
    D=(1+L)**3-d2*L**2/4
    assert not sp.sqrt(D).is_rational
    roots=[(2+h*L+sgn*2*sp.sqrt(D))/L**2 for sgn in [-1,1]]
    R=[sp.radsimp(S*(h+2*U*L+2*L**2+L*S)/((S-L)*(h-L*S))).simplify() for S in roots]
    assert R[0]==R[1] and R[0].is_rational
    assert roots[0]<L<roots[1]
    print("Exceptional nonsquare with rational primitive direction:",d2,R[0])


def rational_circle():
    # Direct denominator enumeration and a separately generated rational parameterization.
    # For the unit circle take the base point (1,0): q >= (m^2+n^2)/2.
    B=160
    points=set()
    for q in range(1,B+1):
        for a in range(1,q):
            if gcd(a,q)!=1:
                continue
            w=q*q-a*a
            if isqrt(w)**2==w:
                points.add(Fraction(a,q))
    by_map=set()
    for n0 in range(1,isqrt(2*B)+1):
        for m in range(1,n0):
            if gcd(m,n0)==1:
                val=Fraction(n0*n0-m*m,n0*n0+m*m)
                if val.denominator<=B:
                    by_map.add(val)
    assert points==by_map
    print("Direct unit-circle and height enumeration agree through denominator",B,"at",len(points),"positive strengths.")


if __name__=="__main__":
    algebra()
    models()
    rational_circle()
