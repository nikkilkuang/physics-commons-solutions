"""Pointwise lower bound and the two polar curvature/electric identities."""
import sympy as sp

from check_homogeneous_sizes import gravity_modes, matter_modes
from fractions import Fraction


def axis_polynomial():
    s,h,U,L,S = sp.symbols('s h U L S')
    H=1+h*s+U*s*s+s**3
    P=s*(s-L)*(s-S)
    D=sp.expand(H-P)
    C=sp.expand(D*D.diff(s,2)/2-D.diff(s)**2/4)
    N=(18*D.diff(s,2)-12*H.diff(s,2))*H**2+(
        5*H.diff(s)**2-15*D.diff(s)*H.diff(s)-6*D*H.diff(s,2)-9*C)*H+10*D*H.diff(s)**2
    Y=h*h-4*U; p=L*S; T=L+S
    r=sp.factor(4*N.subs(s,0)/18)
    e=4*C
    assert sp.expand(r-(Y/2+6*T+7*h*p/3+p*p/2))==0
    assert sp.expand(r-3*e/2-2*Y-2*p*p+2*h*p/3)==0
    l=sp.Symbol('l')
    assert sp.expand(e.subs(L,-l)-(-Y-4*l+(4-2*h*l)*S-l*l*S*S))==0
    u,v,w=sp.symbols('u v w',nonnegative=True)
    # Schur in the three ordered positive horizon scalars, without product normalization.
    vals=(u,u+v,u+v+w)
    x=sum(vals); q=sum(vals[i]*vals[j] for i in range(3) for j in range(i))
    schur=sp.Poly(x**3+9*sp.prod(vals)-4*x*q,u,v,w)
    assert all(cf>0 for cf in schur.coeffs())
    print('Both axis identities, electric discriminant and positive sorted Schur polynomial:',schur.as_expr())


def sharp_sequences():
    eps=sp.symbols('eps',positive=True)
    l=sp.Rational(3,4)-eps; S=eps**2
    L=-l; p=L*S; T=L+S
    e=3+4*T+6*p-p**2
    r=-sp.Rational(3,2)+6*T+7*p+p*p/2
    assert sp.limit(e/eps,eps,0)==4
    assert sp.limit((r+6)/eps,eps,0)==6
    assert sp.limit(e/(r+6),eps,0)==sp.Rational(2,3)
    assert sp.limit((1-l)**-2,eps,0)==16
    # At the other sharp end the small positive interval stays the physical one.
    L=eps**2;S=eps;T=L+S;p=L*S
    assert sp.limit(-sp.Rational(3,2)+6*T+7*p+p*p/2,eps,0)==-sp.Rational(3,2)
    assert sp.limit(3+4*T+6*p-p*p,eps,0)==3
    assert gravity_modes(Fraction(13))==[] and matter_modes(Fraction(13))==[]
    print('Two genuine CCLP limits: min R -> -6, e/(min R+6) -> 2/3, electric range ratio -> 16; max R -> -3/2 with e -> 3. Both C=13 mode lists are empty.')


def fixed_minimum_limit():
    v,z=sp.symbols('v z',positive=True)
    yy=v**2
    zbound=v**2/(v-1)**2
    s1=1+yy+z;s2=yy+z+yy*z;s3=yy*z
    delta=s1*s3-s2*s2/4
    B=-s2/yy**2+6*s3/yy**3-delta/yy**4
    Bu=2*(2-v)*(v+1)/(v*v*(v-1)**2)
    assert sp.factor(delta.subs(z,zbound))==0
    assert sp.factor(B.subs(z,zbound)-Bu)==0
    assert sp.factor(Bu.diff(v)-2*(2*v-1)*(v*v-v-4)/(v**3*(v-1)**3))==0
    assert sp.factor(2*yy**4*B.diff(z)-((yy-1)**2*(z-yy)+yy**2*(7-yy)))==0
    assert sp.limit(Bu,v,1,dir='+')==sp.oo and Bu.subs(v,2)==0
    print('The electric discriminant-zero boundary runs through every fixed Rmin/g^2 > -6 with nonzero root separation.')


if __name__=='__main__':
    axis_polynomial()
    sharp_sequences()
    fixed_minimum_limit()
