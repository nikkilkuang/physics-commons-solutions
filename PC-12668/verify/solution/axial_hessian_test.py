"""A signed Hessian test for every cohomogeneity-one static Maxwell-AdS three-sphere."""
import numpy as np
import sympy as sy
from numpy.polynomial.legendre import leggauss
from scipy.interpolate import CubicSpline
from scipy.optimize import root

from quadrupole_stable_check import axial_profile, parameters
from stable_jacobi import potential_jet


def identity():
    u, d, H, k = sy.symbols('u d H k', real=True)
    U = sy.Function('U')(u)
    a = sy.Function('a')(u)
    def der(e):
        return (e.diff(u)*d + e.diff(d)*(-2*H*d-U.diff(u)/3)
                + e.diff(H)*(-k-3*d**2/2) - e.diff(k)*2*H*k)
    def jac(e):
        return -der(der(e))-2*H*der(e)+(6*k-U.diff(u,2)/3+3*d**2)*e
    P = der(d)-H*d+3*a*d**2/4
    jet = jac(P)-2*a*d*der(P)+(a*U.diff(u)/3-(a**2+a.diff(u))*d**2)*P
    coeff = (9*a*U/4+11*a*U.diff(u,2)/12+
             (2+7*(a**2+a.diff(u))/12)*U.diff(u)+U.diff(u,3)/3)
    rhs = (-5*a*P**2/2+(3*a**2/4-9-3*a.diff(u))*d**2*P
           +3*(a*(a**2-12)/8-a.diff(u,2))*d**4/4+coeff*d**2)
    assert sy.expand((jet-rhs).subs(k, H**2-U/2-3*d**2/4))==0
    # Extended pole current from the background, keeping the field quartic sign.
    x,t,v,g,w,b = sy.symbols('x t v g w b')
    q = v-g-w-b
    rr = 1-x*x+3*t*t
    rhs0 = [x*x-1-6*t*t,-x*t-4*q,(2*x-6*t)*v,(2*x-8*t)*g,
            (2*x-4*t)*w,(2*x-12*t)*b]
    dot=lambda e:sum(e.diff(z)*r for z,r in zip((x,t,v,g,w,b),rhs0))
    J=(4*x*x-1)*t+4*x*q-2*t**3-7*x*t**2
    sub={g:(4*v-6*w-2*b-rr)/3}
    assert sy.expand((dot(q)-2*x*q-2*t*rr+14*t*q-2*t*(w+b)).subs(sub))==0
    assert sy.expand((dot(J)+x*J-t*t*(7+42*t*t-20*x*t)-8*x*t*(w+b)).subs(sub))==0
    Z=x-9*t/8
    assert sy.expand((dot(Z)-(1-Z**2)/2+111*t*t/128+3*v/2-9*w/2+3*b/2).subs(sub))==0
    print('Exact conjugated Jacobi operator, pole current and barrier with signed electromagnetic quartic.')


def bounds():
    R=sy.Rational
    y,z=sy.symbols('y z',positive=True)
    a=(10+13*y)/(4*(1+y))
    ap=y*a.diff(y); app=y*ap.diff(y)
    C=lambda n:sy.factor((27*a+11*a*n*n-24*n-7*(a*a+ap)*n-4*n**3)/12)
    def positive(e, variable):
        N,D=sy.fraction(sy.factor(e))
        assert all(v>=0 for p in (N,D) for v in sy.Poly(p,variable).all_coeffs())
        assert N!=0 and D!=0
    positive(12-a*a,y)
    positive(app-a*(a*a-12)/8,y)
    positive(C(2),y);positive(1-C(2),y)
    positive(-C(6),y); positive(18+C(6),y)
    low=3*y**2*C(2)-8*y*C(3)+6*C(4)
    high=12*(y-1)*C(2)-8*y*C(3)+6*C(4)
    positive((-1-low).subs(y,2*z/(1+z)),z)
    assert low.subs(y,2)<-1
    assert sy.factor(high+(18*y*y-85*y+158)/(8*(1+y)))==0
    assert sy.discriminant(18*y*y-93*y+150,y)<0
    e=R(1,10000)
    loss=36*e/(1-3*e)+216*e
    assert loss<R(13,500)
    dh=sy.symbols('d',nonnegative=True)
    A=R(39,2)+9*dh; C0=20-8*dh
    lead=A*A-R(128,31)*dh*C0*C0; mid=14*A-C0*C0
    # Map a compact interval to positive z, using exact rational coefficients.
    for lo,hi in [(0,R(1,2)),(R(1,2),1),(1,R(5,2))]:
        positive(lead.subs(dh,(lo+hi*z)/(1+z)),z)
    discr=sy.cancel((mid*mid-196*lead)/(C0*C0))
    positive(-discr.subs(dh,R(1,2)*z/(1+z)),z)
    positive(mid.subs(dh,(1+5*z)/(2*(1+z))),z)
    assert R(98,111)+R(3,64)<R(3,2)
    print(f'Rational signed-source margin at least {float(1-loss):.10f} after multiplying by exp(4u).')


def closed(left,coupling,guess,rtol):
    """Close both original smooth caps at their independently located equators."""
    def shot(w,sig):
        return axial_profile(w/3,sig,coupling,initial_radius=3.e-6,
                             tolerance=rtol,dense=True)
    def match(vals):
        right,sig=vals
        L=shot(left,sig).y[:4,-1]; R=shot(right,sig).y[:4,-1]
        return [L[2]-R[2],L[3]+R[3]]
    fit=root(match,guess,tol=2e-11)
    assert max(abs(np.asarray(match(fit.x))))<2e-11
    wright,sig=fit.x
    L,R=shot(left,sig),shot(wright,sig)
    assert abs(L.y[0,-1]-R.y[0,-1])<2e-10
    return L,R,wright,sig


def evaluate(shots, coupling, N):
    L,R,wp,sig=shots
    ze,xe,ib=par=parameters(sig,coupling)
    c0=ze/3; c1=ib/4; y0=c1/c0
    kinetic=norm=by_parts=0.
    peak=0.
    for cap in [L,R]:
        # The interval is in the round reference units; constant metric scaling
        # drops out of the sign, and the constant field shift is restored in a(u).
        ell=np.linspace(cap.t[0],cap.t[-1],N)
        h,hp,w,d=cap.sol(ell)[:4]
        u=w+np.log(y0); y=np.exp(u)
        _,Ua,_=potential_jet(w,sig,par)
        a=(10+13*y)/(4*(1+y))
        n=np.array([2,3,4,6])[:,None]
        P=-3*hp*d/h-Ua/3+.75*a*d*d
        S=y**2.5*(1+y)**.75*P
        def coefficients(ell):
            h,x,w,d=cap.sol(ell)[:4]; u=w+np.log(y0); y=np.exp(u)
            a=(10+13*y)/(4*(1+y)); ap=.75*y/(1+y)**2
            app=ap*(1-y)/(1+y)
            G=y**2.5*(1+y)**.75
            U,Ua,Uaa=potential_jet(w,sig,par)
            Uaaa=np.sum(-n**3*coeffs*np.exp(-n*w),axis=0)
            P=-3*x*d/h-Ua/3+.75*a*d*d
            q=G*P
            Qpot=6/h**2-Uaa/3+3*d*d
            coeff=2.25*a*U+11*a*Uaa/12+(2+7*(a*a+ap)/12)*Ua+Uaaa/3
            eq=G*(-2.5*a*P**2+(.75*a*a-9-3*ap)*d*d*P+
                  .75*(a*(a*a-12)/8-app)*d**4+coeff*d*d)
            return h,q,Qpot,eq
        coeffs=np.array([12*sig,-2*ib,2*ze,4*xe])[:,None]
        spline=CubicSpline(ell,S)
        roots=spline.roots(extrapolate=False)
        cuts=np.r_[ell[0],roots[(ell[0]<roots)&(roots<ell[-1])],ell[-1]]
        nodes,weights=leggauss(64)
        for lo,hi in zip(cuts[:-1],cuts[1:]):
            if spline((lo+hi)/2)<=0: continue
            loc=(lo+hi)/2+(hi-lo)/2*nodes
            rad,q,Qpot,eq=coefficients(loc)
            ds=spline(loc,1)
            wt=weights*(hi-lo)*rad**2/2
            kinetic+=wt@(ds**2+Qpot*q*q)
            norm+=wt@(q*q)
            by_parts+=wt@(q*eq)
        peak=max(peak,max(abs(xe/ze)*np.exp(-2*w)))
        h,unused,Qpot,eq=coefficients(ell)
        ds=spline(ell,1)
        # The derivative of the unintegrated S, checked away from both axis
        # and endpoints, is independent of the sign certificate.
        raw=-spline(ell,2)-2*(hp/h)*ds+Qpot*S
        sl=slice(N//20,-N//20)
        err=np.max(abs(raw[sl]-eq[sl])/(1+abs(eq[sl])))
        assert err<4e-4
    assert peak<1e-4 and norm>0 and kinetic<0 and by_parts<0
    return kinetic/norm,by_parts/norm,peak


if __name__=='__main__':
    identity();bounds()
    # The unreflected backgrounds continue the odd degree-three axial harmonic.
    for left,coupling,guess in [(.075,0.,(-.07,.875)),(.13,1e-6,(-.12,.88)),
                                (.12,-1.5e-6,(-.11,.88))]:
        L=closed(left,coupling,guess,9e-12)
        R=closed(left,coupling,L[2:],4e-13)
        assert abs(R[2]-left)>.08 and max(abs(x-y) for x,y in zip(L[2:],R[2:]))<2e-9
        low=evaluate(L,coupling,10001); high=evaluate(R,coupling,30001)
        print(f'Unequal poles {left:g},{R[2]:.10f}, sigma={R[3]:.10f}, '
              f'peak |alpha|f²={high[2]:.3g}, form={high[0]:.9f}, '
              f'integrated operator={high[1]:.9f}, refinement={abs(low[0]-high[0]):.2g}.')
        assert abs(high[0]-high[1])<2e-8 and abs(low[0]-high[0])<2e-8
