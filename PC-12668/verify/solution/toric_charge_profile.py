"""Physical charge-coordinate orbit law and an all-charge five-dimensional mass test."""
import numpy as np
import sympy as sp
from numpy.polynomial import legendre as lg
from scipy.integrate import cumulative_simpson, simpson
from scipy.special import roots_legendre

from toric_contrast import shoot, collocate


def symbolic():
    a=sp.symbols('a',real=True)
    U=sp.Function('U')(a)
    p=sp.symbols('p',positive=True)
    d=sp.diff(U,a,2)+sp.Rational(1,2)
    h=sp.Function('h')(a);j=sp.Function('j')(a); flux=sp.Function('s')(a)
    dr=sp.diff
    # Complete numerator after eliminating the nonpropagating external warp.
    Pextra=3*(dr(U,a)*h+p*j-flux)/(2*U)
    raw=(U*(dr(h,a)**2+3*dr(j,a)**2+4*dr(h,a)*Pextra/3+Pextra**2/3)
         +dr(h,a)*(h*dr(U,a)+p*j)+3*dr(j,a)*(j*dr(U,a)+p*h)
         +dr(flux,a)**2+dr(U,a,2)*(h*h+3*j*j)/2)
    completed=(U*dr(h,a)**2-(1+dr(U,a,2))*h**2+3*U*dr(j,a)**2
               +(dr(flux,a)+h)**2+3*(dr(U,a)*h+p*j-flux)**2/(4*U))
    boundary=(dr(U,a)*(3*h*h+3*j*j)/2+3*p*h*j-2*flux*h)
    assert sp.factor(raw-completed-dr(boundary,a))==0
    # For the explicit Harrison direction h=a,j=1,s=p+aU', Pextra=0.
    ray=(U+a*dr(U,a)+p+dr(p+a*dr(U,a),a)**2+dr(U,a,2)*(a*a+3)/2)
    target=a*a*d*(d-sp.Rational(1,2))
    primitive=a*U+a*dr(U,a)**2+sp.Rational(3,2)*dr(U,a)
    assert sp.factor(ray-target-dr(primitive,a)-p)==0
    # Express the trace-reversed radial and circular rows before any trial ansatz.
    R,g,e=sp.symbols('B g E',positive=True)
    z=sp.Function('z')(a)
    ell=4*sp.sqrt(U)/z
    V=sp.sqrt(U)
    B=e*z/sp.sqrt(3)
    der=lambda f:ell*sp.diff(f,a)
    s=sp.symbols('s',positive=True)
    einstein=der(B*der(V))-(8*s-4*(e/B)**2/3)*B*V
    assert sp.simplify(einstein.subs(sp.diff(U,a,2),s*z*z-sp.Rational(1,2)))==0
    # Quartic action at the round onset, then on the weak finite-distortion ray.
    x,d0=sp.symbols('x d0',real=True)
    D=d0-3*x
    pp=sp.Rational(1,2)-D
    onround=pp*(1-2*pp)+sp.Rational(2,3)*D*(sp.Rational(1,2)-D)
    onround+=sp.Rational(8,3)*pp**2*12*x/(1+12*x)
    assert sp.factor(onround-sp.Rational(8,3)*pp*(d0+3*x)/(1+12*x))==0
    v=2/(1+3*(1-a)/2)
    cosm=sp.integrate((1+a*a)*v**4,(a,-1,1))/2
    fourth=9*sp.integrate((7*a*a-1)/v**4,(a,-1,1))/2
    assert (cosm,fourth)==(sp.Rational(17,6),sp.Rational(411,5))
    assert -(cosm-10*fourth/171)/2==sp.Rational(75,76)
    print('Quartic round sign and finite k=2 mass slope: integrals 17/6, 411/5, mass slope 75/76.')
    print('Trace-reversed circle equation, full constrained three-field action, axis terms and trial reduction: exact.')


def physical_profile(wpole,n,degree,seed,frac=0.):
    sig0,shot=seed
    a0,b,sig,test=collocate(wpole,n,frac,degree,sig0,shot)
    assert test<1e-6,(wpole,degree,test)
    t=np.linspace(-1.,1.,6001)
    V0=lg.legval(t,a0);w=lg.legval(t,b)
    logD=2*a0-4*b
    S=np.exp(2*V0-4*w)
    C0=2*np.exp((V0[0]+V0[-1])/2)
    xR=frac*sig
    zR=3+6*sig-6*xR;BR=1/(4+12*sig-4*xR)
    cumul=cumulative_simpson(S,x=t,initial=0)
    J=cumul[-1]
    a=-1+2*cumul/J
    r02=2*C0*np.sqrt(zR/3)*J
    e=BR*np.sqrt(zR/r02);g=4*e/np.sqrt(3)
    u=C0*C0*(1-t*t)*S/r02**2
    p=C0*C0*J/r02**2
    d=3*sig*np.exp(2*w)/zR
    local=xR*np.exp(-2*w)/zR
    D=d-3*local
    assert np.min(1+12*local)>0
    at=2*S/J
    up=p*((1-t*t)*lg.legval(t,lg.legder(logD))/2-t)
    upp=(p/at)*((1-t*t)*lg.legval(t,lg.legder(logD,2))/2
                 -t*lg.legval(t,lg.legder(logD))-1)
    assert np.max(abs(upp+.5-D))<2e-7
    # Verify the Dirichlet Green representation with the independently measured field.
    left=cumulative_simpson((1+a)*D*at,x=t,initial=0)
    right=cumulative_simpson((1-a)*D*at,x=t,initial=0)
    green=((1-a)*left+(1+a)*(right[-1]-right))/2
    assert np.max(abs((1-a*a)/4-green-u))<2e-9
    assert abs(p-.5+simpson(at*D,x=t)/2)<2e-10
    mu=np.sqrt(3)*np.exp(w)/(4*np.sqrt(r02*zR))
    flux=p+a*up
    kin=(9+3*a*a)
    kin[1:-1]+=3*flux[1:-1]**2/(u[1:-1]*(1+4*local[1:-1]))
    K=simpson(at*mu*kin,x=t)
    I=p*(1-2*p)+simpson(at*(a*a*D*(.5-D)+12*local*(up+a*upp)**2/(1+12*local)),x=t)
    predicted=-3*g*I/K
    # Direct physical metric connection and displacement row, in the original
    # round-reference angular coordinate t=tanh(xi). Take all derivatives before
    # using any orbit-area field equation; regular orthonormal products have finite axis limits.
    V0t=lg.legval(t,lg.legder(a0));wt=lg.legval(t,lg.legder(b))
    B=BR*np.exp(w)/r02
    invGtt=r02*(1-t*t)*np.exp(2*w-2*V0)
    sumratio=-t+(1-t*t)*(V0t-2*wt)
    cross=6*at*r02*np.exp(2*w-2*V0)*(a*sumratio+1)
    bfield=np.sqrt(r02*zR)*np.exp(-w)
    spin=18+6*a*a
    # The physical perturbation of the cumulative flux is -p-aU_a. Differentiate it.
    dflux=2*bfield*(up+a*upp)
    full=(3*invGtt*at**2+cross+4*dflux*dflux/(1+12*local)
          -(2*(1+6*local)*bfield*bfield-12*sig*r02)*spin/3)
    physical=simpson(at*mu*B*full,x=t)/K
    assert abs(physical-predicted)<4e-8,(predicted,physical)
    return sig,p,max(d),I,predicted,physical,np.max(abs(upp+.5-D))


def main():
    symbolic()
    for wp,n,frac in ((.05,2,0.),(-.05,2,0.),(-.2,3,0.),(.03,4,0.),(.06,3,.45),(-.06,2,-.2)):
        seed=shoot(wp,n,frac)
        low=physical_profile(wp,n,52,seed,frac)
        high=physical_profile(wp,n,64,seed,frac)
        assert max(abs(np.array(low[:6])-np.array(high[:6])))<1e-8
        s,p,peak,I,mass,raw,der=high
        print(f'pole w={wp:+g}, Legendre degree {n}, quartic x/sigma={frac:g}, sigma_E={s:.9f}, p={p:.9f}, '
              f'max d={peak:.9f}, S={I:.9f}, physical upper mass {mass:.9f}; '
              f'covariant discrepancy {abs(raw-mass):.2g}, orbit row {der:.2g}.')
    for u in (.001,.1,2.,40.):
        # Independent finite round control: R_h=1, f^2=3+6 sigma, B=1/(4+12 sigma).
        d=3*u/(3+6*u);p=.5-d
        # On this trial K integrated per unit dx of the round sphere is flat
        # shape K=12 for zero cosmological constant, modified at finite charge.
        intI=p*(1-2*p)+(2/3)*d*(.5-d)
        assert abs(intI-(8/3)*p*d)<1e-15 and intI>0
    print('Round control at four radii, together with the analytic RN value 8 p d/3.')


if __name__=='__main__':
    main()
