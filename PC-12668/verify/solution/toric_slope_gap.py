"""Uniform Maxwell instability from the area slope in enclosed-charge coordinates."""
from fractions import Fraction as F
import numpy as np
import sympy as sp
from scipy.integrate import cumulative_simpson, simpson, quad
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq
from numpy.polynomial import legendre as lg
from toric_contrast import shoot, collocate


def certified_slope():
    # For r <= z < .603 the Taylor coefficients of sqrt(1-r) except the
    # constant are negative and their absolute values decrease. Common
    # substitution r=z t^2 leaves polynomial integrals in t on [0,1].
    def interval(z,N=51):
        coef=[F(1)]
        for j in range(1,N+1):
            coef.append(coef[-1]*F(2*j-3,2*j))
        base=[c*z**j for j,c in enumerate(coef)]
        def integrals(poly):
            # F(t)=int_0^t u^2 P(zu²) du. Survival function F(1)-F(t).
            a=[b/F(2*j+3) for j,b in enumerate(poly)]
            norm=sum(a)
            square=sum(ai*aj*(F(1,2)-F(1,2*i+5)-F(1,2*j+5)+F(1,2*i+2*j+8))
                       for i,ai in enumerate(a) for j,aj in enumerate(a))
            return norm,2*z*square
        rem=abs(base[-1])*z/(1-z)
        # Upper polynomial P_N; pointwise lower P_N-rem*t^(2N+2).
        lo,nlo=integrals(base+[-rem])
        hi,nhi=integrals(base)
        assert 0<lo<=hi and 0<nlo<=nhi
        return nlo/hi**2,nhi/lo**2
    assert interval(F(11,18),12)[0]>F(1,4)
    low=F(41549373045,10**11)
    high=F(41549373059,10**11)
    assert interval(1/(4*low))[0]>F(1,4)
    assert interval(1/(4*high))[1]<F(1,4)
    return low,high


def identities():
    a,p=sp.symbols('a p')
    U=sp.Function('U')(a); h=sp.Function('h')(a); X=sp.Function('X')(a)
    def D(t):return sp.diff(t,a)
    bulk=U*D(h)**2-(1+D(D(U)))*h*h+(D(X)+h)**2+3*(D(U)*h+p-X)**2/(4*U)
    Y=X-D(U)*h-p
    ref=D(X)**2+3*(Y-sp.Rational(2,3)*U*D(h))*(Y-2*U*D(h))/(4*U)
    boundary=2*h*X-D(U)*h*h-2*p*h
    assert sp.factor(bulk-ref-D(boundary))==0
    assert sp.factor(D(U**sp.Rational(3,2)*h)
                     -sp.Rational(3,2)*sp.sqrt(U)*(D(U)*h+sp.Rational(2,3)*U*D(h)))==0
    # Bound for a nondecreasing function tested against the interval semicircle.
    # Reference density ratios have log derivative given by the convexity identity.
    g=sp.Function('g')(a); cap=a*(p-a/4)
    expr=(D(g)*cap-g*D(cap))
    assert sp.factor(expr-((p-a/4)*(a*D(g)-g)+g*a/4))==0
    print('Constrained square factorization, both cap terms, and cap-density comparison: exact.')


def threshold_numeric():
    def area(x):
        t=2*np.arcsin(np.sqrt(x))
        return (t-.5*np.sin(2*t))/8
    def moment(z):
        return quad(lambda x:(1-area(x)/area(z))**2,0,z,epsabs=5e-15)[0]
    z=brentq(lambda s:moment(s)-.25,.5,1.,xtol=3e-15)
    return 1/(4*z),z,moment(.5),moment(1.)


def physical(wpole,n,degree,seed):
    sig0,shot=seed
    av,aw,sig,err=collocate(wpole,n,0.,degree,sig0,shot)
    assert err<1e-6
    t=np.linspace(-1.,1.,8001)
    v=lg.legval(t,av);w=lg.legval(t,aw)
    S=np.exp(2*v-4*w)
    C=2*np.exp((v[0]+v[-1])/2)
    rr=3+6*sig;Bround=1/(4+12*sig)
    integ=cumulative_simpson(S,x=t,initial=0)
    a=2*integ/integ[-1]-1
    r02=2*C*np.sqrt(rr/3)*integ[-1]
    E=Bround*np.sqrt(rr/r02);g=4*E/np.sqrt(3)
    p=C*C*integ[-1]/r02**2
    # Use a smooth simple displacement on this actual geometry. The proof
    # optimizes a monotone displacement against a cap comparison density.
    # Use a uniform theta grid for the endpoint sqrt with a smooth measure.
    th=np.linspace(0,np.pi,8001)
    tt=-np.cos(th)
    ga=PchipInterpolator(t,a)(tt)
    vq=lg.legval(tt,av);wq=lg.legval(tt,aw)
    Sq=np.exp(2*vq-4*wq)
    Vqp=lg.legval(tt,lg.legder(av));wqp=lg.legval(tt,lg.legder(aw))
    ur=(C/r02)**2*np.sin(th)**2*Sq
    root=np.sqrt(ur)
    jac=2*Sq*np.sin(th)/integ[-1]
    wp=2*Sq/integ[-1]
    u1=p*((1-tt*tt)*(Vqp-2*wqp)-tt)
    test=1-ga*ga
    q=p*simpson(jac*root,x=th)/simpson(jac*root*test,x=th)
    xi=q*test
    # Avoid loss of significance in cap moments by integrating separately
    # from each endpoint. Take endpoint expansions of h and h' from the ODE.
    integrand=jac*root*(xi-p)
    left=cumulative_simpson(integrand,x=th,initial=0)
    right=-cumulative_simpson(integrand[::-1],x=-th[::-1],initial=0)[::-1]
    full=np.where(th<np.pi/2,left,right)
    h=np.zeros_like(th);hp=h.copy()
    h[1:-1]=1.5*full[1:-1]/ur[1:-1]**1.5
    hp[1:-1]=1.5*(xi[1:-1]-p-u1[1:-1]*h[1:-1])/ur[1:-1]
    h[0]=-1;h[-1]=1
    # Simpson cumulative near the caps is fourth-order absolute, limiting
    # the accuracy of the h quotient at the first nodes. Insert the regular
    # cap Taylor polynomials on a shrinking-small portion before contraction.
    D=3*sig*np.exp(2*wq)/rr-.5
    ha=3*(2*q+D[0])/(5*p)
    hb=3*(2*q+D[-1])/(5*p)
    fit=th<.032
    h[fit]=-1+ha*(ga[fit]+1); hp[fit]=ha
    fit=th>np.pi-.032
    h[fit]=1+hb*(ga[fit]-1); hp[fit]=hb
    # On this trial the exact warp derivative is just h', so use it for
    # the independent covariant contraction without a cap-difference quotient.
    dp=hp
    xi_a=-2*q*ga
    efield=np.sqrt(r02*rr)*np.exp(-wq)
    B=Bround*np.exp(wq)/r02
    mu=np.sqrt(3)/(4*efield)
    # Sectional derivative factors in proper length, including tensor connections.
    invGtt=r02*(1-tt*tt)*np.exp(2*wq-2*vq)
    rate=r02*np.exp(2*wq-2*vq)
    # Invariant contraction in t with H=(2h,-h-3,-h+3).
    # Kinetic pure H gradients contribute -h_l², warp contributes (P_l)².
    grad=invGtt*wp**2*(dp*dp-hp*hp)
    cross=6*wp*hp*rate*(h*(-tt+(1-tt*tt)*(Vqp-2*wqp))+1)
    full=grad+cross+4*(2*efield*xi_a)**2-(2*efield**2-12*sig*r02)*(6*h*h+18)/3
    actual=simpson(jac*mu*B*full,x=th)/(3*g)
    exact=-2*p+8*q*q/3
    K=simpson(jac*mu*(9+3*h*h+3*xi**2/np.where(ur>1e-24,ur,1)),x=th)
    assert abs(actual-exact)<2e-7,(actual,exact)
    return p,3*g*exact/K,actual-exact


if __name__=='__main__':
    identities()
    lo,hi=certified_slope()
    p,z,v1,v2=threshold_numeric()
    assert float(lo)<p<float(hi)
    print(f'Rational threshold bracket ({float(lo):.11f},{float(hi):.11f}); '
          f'independent p*={p:.12f}, z*={z:.12f}, M(1/2)={v1:.12f}, M(1)={v2:.12f}.')
    print(f'Area/planar < {np.sqrt(1-2*p):.10f}, contrast > {np.sqrt((.5+p)/(.5-p)):.10f}.')
    for wp,n in [(.05,2),(-.2,3),(.03,4)]:
        seed=shoot(wp,n,0.)
        low=physical(wp,n,48,seed)
        high=physical(wp,n,64,seed)
        assert abs(low[1]-high[1])<4e-8 and high[1]<0
        print(f'pole w={wp:g}, n={n}: p={high[0]:.9f}, trial mass upper bound {high[1]:.9f}, '
              f'independent covariant numerator discrepancy {high[2]:.2g}.')
