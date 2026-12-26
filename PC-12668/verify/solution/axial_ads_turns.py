"""A cosmological axial barrier and the unavoidable warp decrease on both hemispheres."""
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def exact():
    x,t,q,w,v=sp.symbols('x t q w v',real=True)
    r=1-x*x+3*t*t
    F=(x*x-1-6*t*t,-x*t-4*q,2*x*q+2*t*r-14*t*q+2*t*w,2*(x-2*t)*w)
    der=lambda expr:sum(expr.diff(z)*f for z,f in zip((x,t,q,w),F))
    J=(4*x*x-1)*t+4*x*q-2*t**3-7*x*t*t
    assert sp.expand(der(J)+x*J-t*t*(7+42*t*t-20*x*t)-8*x*t*w)==0
    Z=x-sp.Rational(9,8)*t
    rem=der(Z)-(1-Z*Z)/2+sp.Rational(111,128)*t*t+3*v/2-9*w/2
    assert sp.factor(rem.subs(v,r-3*q+3*w))==0
    # At Z=sqrt(1+4w), the cross term in t is (7/2) w t / sqrt(1+4w).
    # Completing its square against 111t²/128 leaves <=(98/111)w.
    upper=sp.Rational(7,2)**2/(4*sp.Rational(111,128)*4)
    assert upper==sp.Rational(98,111) and upper<sp.Rational(3,2)
    # Square both positive sides to bound the integrand if xt>=0 and w<5t²/2.
    d=sp.symbols('d')
    A=sp.Rational(39,2)+9*d; C=20-8*d
    a=sp.expand(A*A-4*d*C*C)
    b=sp.expand(14*A-C*C)
    disc=sp.factor(b*b-196*a)
    assert sp.factor(disc-C**2*(-146+212*d+64*d*d))==0
    # Bernstein coefficients on two intervals for the leading coefficient.
    def bern(expr,left,right):
        zz=sp.symbols('z')
        poly=sp.Poly(expr.subs(d,left+(right-left)*zz),zz)
        N=poly.degree()
        return [sum(poly.nth(j)*sp.binomial(i,j)/sp.binomial(N,j)
                    for j in range(i+1)) for i in range(N+1)]
    for L,R in [(0,sp.Rational(1,2)),(sp.Rational(1,2),sp.Rational(5,2))]:
        assert min(bern(a,L,R))>0
    assert max(bern(-146+212*d+64*d*d,0,sp.Rational(1,2)))<0
    assert min(bern(b,sp.Rational(1,2),sp.Rational(5,2)))>0
    print('Exact axial dynamics, cosmological current, pole barrier, and integrand sign verified.')


def cap(up,s,rtol):
    # Integrate Ricci and scalar equations in pole length units, independently
    # of the polynomial identity. The constant length rescaling is only numeric.
    powers=np.array([-3.,-4.,-2.])
    unscaled=np.array([-8.*np.exp(-3.*up),6.*np.exp(-4.*up),12*s*np.exp(-2.*up)])
    scale2=1/max(abs(unscaled))
    def matter(u):
        terms=(scale2*unscaled)*np.exp(powers*(u-up))
        return terms.sum(),terms@powers
    U,Ua=matter(up)
    d=3e-6
    init=[d+U*d**3/12,1+U*d*d/4,up-Ua*d*d/18,-Ua*d/9,0.]
    def rhs(l,A):
        h,x,u,g,integ=A
        U,Ua=matter(u); t=h*g/2;w=s*scale2*h*h*np.exp(-2*u)
        integrand=t*t*(7+42*t*t-20*x*t)+8*w*x*t
        return x,h*(U/2-3*g*g/4),g,-2*x*g/h-Ua/3,integrand
    def eq(l,A):
        return A[1]
    eq.terminal=True;eq.direction=-1
    out=solve_ivp(rhs,(d,1.e4),init,method='DOP853',dense_output=True,rtol=rtol,
                  atol=rtol*.01,events=eq)
    if not out.success or not len(out.t_events[0]):
        raise ValueError((up,s,'a cap did not reach an equator'))
    end=out.t_events[0][0]
    grid=np.linspace(d,end,2001)
    h,x,u,g,current=out.sol(grid)
    t=h*g/2;w=s*scale2*h**2*np.exp(-2*u)
    z=h*h*scale2*(np.exp(-3*u)-np.exp(-4*u))-w
    J=(4*x*x-1)*t+4*x*z-2*t**3-7*x*t*t
    res=np.max(abs(h*J-current)/(1+abs(h*J)))
    assert res<3e-9
    assert np.max(x-9*t/8-np.sqrt(1+4*w))<1e-12
    pos=x*t>0
    integrand=t*t*(7+42*t*t-20*x*t)+8*w*x*t
    assert all(integrand[pos]>-1e-13) and min(t)<-1.e-6
    return min(t),t[-1],res


if __name__=='__main__':
    exact()
    for s,u in [(.007,-.4),(.06,-.55),(.12,.42),(.17,-.12),(.218,-.15),(.22,.45)]:
        low=cap(u,s,3e-11); high=cap(u,s,4e-13)
        assert max(abs(x-y) for x,y in zip(low[:2],high[:2]))<3e-8
        print(f's={s:g}, pole u={u:g}: smallest sampled t={high[0]:.9f}, '
              f'equatorial t={high[1]:.9f}, integrated-current error {high[2]:.2g}.')
