"""Independent algebra, proper-distance integration and radial Sturm tests for (H22)–(H27)."""
from math import pi, sqrt
import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq


def exact():
    d,j,rho,A,P,ha,hb,T,m = sp.symbols("d j rho A P ha hb T m")
    mixed_derivative = (-A-1-ha**2)*hb + ha*(d*A/2-1-hb**2)
    assert sp.factor(mixed_derivative-((d*ha/2-hb)*A-(ha+hb)*P).subs(P,1+ha*hb))==0
    tang = (2*P-A)/(d-1)
    a_deriv=2*((d*ha/2-hb)*A-(ha+hb)*P)-(d-1)*2*ha*(A-tang)
    assert sp.factor(a_deriv+(d*ha+2*hb)*A-2*(ha-hb)*P)==0
    t=sp.symbols("t")
    a,f=[sp.Function(name)(t) for name in ('a','f')]
    def lap(q,j):
        return sp.diff(q,t,2)+j*sp.diff(a,t)/a*sp.diff(q,t)
    u=sp.diff(f,t)/a
    assert sp.simplify(lap(u,j+2)+(j+1)*sp.diff(a,t,2)/a*u-sp.diff(lap(f,j),t)/a)==0
    e,b,z,w=sp.symbols("e b z w", positive=True)
    k=2*e/(1-e); K=2/(1-e); x=b*z; y=b*w/sp.sqrt(e); c=T*sp.sqrt(e)
    inverse_time=sp.sqrt(e)/(1-e*T*T)
    dx=2*(1+x)*(1-k*x)*y/(1+k*y*y)
    dy=(1/e-k*y*y)*(c*y-x)/(1+k*y*y)
    denom=(1-e*T*T)*(1-e+2*b*b*w*w)
    nums=[2*(1-e+(1-3*e)*b*z-2*e*(b*z)**2)*w,(1-e-2*e*b*b*w*w)*(T*w-z)]
    rhs=[sp.factor(n/denom) for n in nums]
    assert sp.factor(dx*inverse_time/b-rhs[0])==0
    assert sp.factor(dy*inverse_time*sp.sqrt(e)/b-rhs[1])==0
    inv=1/(1+K*b*b*w*w); frac=(1-k*b*b*w*w)*inv
    jac=sp.Matrix([[2*b*(1-k-2*k*b*z)*w*inv,
                    2*(1+b*z)*(1-k*b*z)*(1-K*b*b*w*w)*inv**2],
                   [-frac,frac*T-2*(k+K)*b*b*w*inv**2*(T*w-z)]])/(1-e*T*T)
    assert (sp.Matrix(rhs).jacobian((z,w))-jac).applyfunc(sp.factor)==sp.zeros(2)
    # General entrance upper slope m/t. The u-dependent terms only improve it for m<=3.
    v,q=sp.symbols('v q',positive=True)
    wall=-(m-1)*v*t*t+(m-1)*k*q*q*m*m+2*(1-q)*(1+k*q)*m*m
    assert sp.factor(wall+(m-1)*v*t*t-2*m*m+
                     2*m*m*(1-k)*q+(3-m)*k*m*m*q*q)==0
    assert sp.Rational(1,26) < sp.Rational(5,128) < sp.Rational(1,16)
    print("Curvature flux, radial Sturm intertwiner and scaled cap equations verified exactly.")


def proper(d,p):
    # Physical radii and proper time here are measured in units of the pole radius.
    D=d+2
    lam=D*p*p
    b2=(1-lam)/(2*(d+1))
    a3=-(lam+4*b2)/(6*d)
    h=3e-5
    def ode(t,y):
        a,ap,b,bp=y
        return [ap,(d-1)*(1-ap*ap)/a-2*ap*bp/b-lam*a,
                bp,(1-bp*bp)/b-d*ap*bp/a-lam*b]
    def center(t,y):
        a,ap,b,bp=y
        return d*ap*b+2*a*bp
    center.terminal=True
    center.direction=-1
    sol=solve_ivp(ode,(h,pi/p),[h+a3*h**3,1+3*a3*h*h,1+b2*h*h,2*b2*h],
                  events=center,rtol=1e-11,atol=1e-13,method="DOP853",dense_output=True)
    assert sol.success and len(sol.t_events[0])==1
    return h,sol.t_events[0][0],sol.sol


def coordinates(d,p,Y):
    a,ap,b,bp=Y
    D=d+2; v=d+1; k=2/d
    H=d*ap/a+2*bp/b
    den=np.hypot(H,D*p)
    T=-sqrt(v)*H/den
    ratio=a*a/((d-1)*b*b)
    x=(ratio-1)/(1+k*ratio)
    y=D*(ap/a-bp/b)/((1+k)*den)
    return T,x,y


def independent_caps():
    for d,poles in [(25,(0.014,0.23)),(42,(0.10,0.66)),(95,(0.028,0.84))]:
        for p in poles:
            begin,end,state=proper(d,p)
            def time_of(t):
                return coordinates(d,p,state(t))[0]
            enter=brentq(lambda t:time_of(t)+4,begin,end)
            _,first_x,first_y=coordinates(d,p,state(enter))
            amp=-first_x; v=d+1; e=1/v; k=2/d; B=k*v
            w0=first_y/(amp*sqrt(v))
            assert 0<amp<1 and 0<w0<0.5
            def scaled(T,values):
                z,w=values
                den=(1-e*T*T)*(1+B*amp*amp*w*w)
                return 2*(1+amp*z)*(1-k*amp*z)*w/den,(1-k*amp*amp*w*w)*(T*w-z)/den
            Tgrid=np.linspace(-4,0,33)
            res=solve_ivp(scaled,(-4,0),[-1,w0],t_eval=Tgrid,method="Radau",rtol=2e-12,atol=2e-14)
            assert res.success
            ts=[enter]+[brentq(lambda t:time_of(t)-T,enter,end) for T in Tgrid[1:-1]]+[end]
            _,xx,yy=coordinates(d,p,state(ts))
            err=max(np.max(np.abs(xx-amp*res.y[0])),np.max(np.abs(yy-amp*sqrt(v)*res.y[1])))
            assert err<2e-7,(d,p,err)
            assert np.all(res.y[0,Tgrid<=-3.5] < -1/16)
            assert np.all(np.max(res.y[:,Tgrid>=-3.5],axis=0)>1/1024)
            print(f"n={v}, p={p:g}: 33 proper-distance states, largest coordinate difference {err:.3g}.")


def controls():
    # The first three-sphere furnishes actual counterexamples to extending the
    # one-maximum barrier to every dimension. Its middle is a ratio minimum.
    def center_y(p):
        _,end,sol=proper(2,p)
        return coordinates(2,p,sol(end))[2]
    p=brentq(center_y,0.115,0.121,xtol=1e-13)
    assert abs(4*p*p-.0555016767111)<1e-10
    begin,end,sol=proper(2,p)
    t=np.linspace(begin+0.01,end,300)
    a,ap,b,bp=sol(t)
    rad=4+2*ap*bp/(p*p*a*b)-(1-ap*ap)/(p*p*a*a)
    assert rad.min()<1
    xc=coordinates(2,p,sol(end))[1]
    assert xc<0
    print(f"First three-sphere: normalized pole {p:.9f}, center x={xc:.7f}, sampled min K={rad.min():.7f}.")
    # On the round base the curvature is constant. The two Gegenbauer radial
    # eigenfunctions explicitly attain the bounds underlying the comparison.
    x,j,k=sp.symbols("x j k",positive=True)
    L=lambda f:k*((1-x*x)*sp.diff(f,x,2)-(j+1)*x*sp.diff(f,x))
    for f,ev in [(x,(j+1)*k),(x*x-1/(j+2),2*(j+2)*k)]:
        assert sp.factor(L(f)+ev*f)==0
    print("Both round radial comparison eigenfunctions verified.")


if __name__=="__main__":
    exact()
    controls()
    independent_caps()
