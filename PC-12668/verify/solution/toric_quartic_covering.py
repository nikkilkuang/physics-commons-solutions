"""Uniform two-circle comparison for both signs of a locally weak electric quartic."""
from fractions import Fraction as F
from math import exp
import numpy as np
import sympy as sp
from numpy.polynomial import legendre as lg
from scipy.integrate import cumulative_simpson, quad, simpson
from scipy.optimize import brentq
from toric_contrast import collocate, shoot as angular_shoot
from torus import shoot as flat_shoot


def rational_bounds():
    e=F(1,10000)
    A=F(11,9)
    n=6*e*A
    m=F(2,9)+n
    A1=1+3*m/2+n/2
    mean_min=1-3*e
    # A0 is at least 1/(1+6e) since m>=0 and |n|<=6e A0.
    assert m*(1+6*e)/(2*mean_min**2)<F(1,8)
    assert (1+6*e*(1))+m*(1+6*e)/2 < F(9,8)
    B=(1+7*e)*(1+13*e)*A1
    sigma=24*e*A
    delta=1-(1-sigma/2)/B
    eta=(m+n)/(2*(1+3*m/2-n/2))
    cap=3*delta+eta
    speed=(1-3*m/2-3*n)*(1-cap**2)
    product=8*B*delta**2/speed
    assert B<F(669,500) and delta<F(127,500) and cap<F(169,200)
    assert speed>F(19,100) and product<F(361,100)<4
    # Give an elementary lower bound on the low-p integral, independent
    # of the longer exact rational enclosure in the Maxwell script.
    z=F(11,18)
    coeff=[F(1)]
    for i in range(1,13):
        coeff.append(coeff[-1]*z*F(2*i-3,2*i))
    tail=abs(coeff[-1])*z/(1-z)
    low=coeff+[-tail]
    den=sum(c/F(2*i+3) for i,c in enumerate(coeff))
    num=0
    for i,ci in enumerate(low):
        for j,cj in enumerate(low):
            num+=ci*cj/F((2*i+3)*(2*j+3))*(F(1,2)-F(1,2*i+5)-F(1,2*j+5)+F(1,2*i+2*j+8))
    Mlow=2*z*num/den**2
    assert 4*(1-12*e)*Mlow>1+6*e
    print(f'Exact rationals: low-slope margin {float(4*(1-12*e)*Mlow-1-6*e):.10f}, '
          f'large-slope nodal product <= {float(product):.10f} < 4.')


def identities():
    r,t,k,s,c=sp.symbols('r tau k s c',positive=True)
    x=c/r**2
    h=r-1-s*r*r-3*x
    f1=3*s*r*r+(k-1)*r-3*x
    f0=2*s*r*r+k*t-1-6*x
    folded=(r-t)*(k-1+s*(r+t)-3*x*(r+t)/t**2)
    assert sp.factor(f1-f0-folded+h.subs(r,t))==0
    assert sp.expand(sp.diff(r*r*h,r)-r*(-4*s*r*r+3*r-2))==0
    print('Shifted source order and the root polynomial derivative verified for either quartic sign.')


def profile(wpole,n,frac,D,seed):
    A,W,sig,err=collocate(wpole,n,frac,D,*seed)
    assert err<1e-6
    xR=frac*sig
    z=3+6*sig-6*xR
    c0=z/3; c1=1+3*sig-xR
    s=sig*c0/c1**2
    xcoeff=xR/z*(c1/c0)**2
    grid=np.linspace(-1,1,6001)
    w=lg.legval(grid,W);v=lg.legval(grid,A)
    e0=c0*np.exp(2*v-4*w)
    e1=c1*np.exp(2*v-3*w)
    r=e1/e0
    local=xcoeff/r**2
    eps=max(abs(local))
    assert eps<1e-4
    K=1+7*eps
    tau=brentq(lambda z:z-1-s*z*z-3*xcoeff/z**2,min(r),max(r))
    fac=lambda d:simpson(d,x=grid)
    M=4*s*fac(e0*r*r);N=12*fac(local*e0)
    A0=1+M-N;A1=1+1.5*M-.5*N
    assert max(abs(2*fac(e0)-A0),abs(2*fac(e1)-A1))<1e-11
    def cdf(d):
        avg=cumulative_simpson(d,x=grid,initial=0)
        return 2*avg/avg[-1]-1
    a,b,cc,dd=[cdf(v) for v in (e0,e1,e0*r*r,e0/r**2)]
    ff=-2*grid+(1-grid*grid)*lg.legval(grid,lg.legder(2*A-3*W))
    gg=-2*grid+(1-grid*grid)*lg.legval(grid,lg.legder(2*A-4*W))
    error=max(np.max(abs(ff+2*A1*b-3*M*cc+N*dd)),
              np.max(abs(gg+2*A0*a-2*M*cc+2*N*dd)))
    assert error<5e-9
    diff=8*e0*(s*r*r+(K-1)*r+3*local+1-K*tau)
    assert np.min((r-tau)*diff)>-1e-14
    # Test the integrated deficit even when a source takes negative values.
    orig1=8*e0*(3*s*r*r+(K-1)*r-3*local)
    orig0=8*e0*(2*s*r*r+K*tau-1-6*local)
    assert max(fac(np.maximum(0,-orig1)),fac(np.maximum(0,-orig0)))<=24*eps*A0+1e-12
    rootW=W.copy();rootW[0]+=np.log(c1/(c0*tau))
    roots=sorted(u.real for u in lg.legroots(rootW) if abs(u.imag)<2e-8 and abs(u.real)<1)
    assert len(roots)>=2
    def density(t):
        w=lg.legval(t,W);v=lg.legval(t,A)
        return 8*K*(c1*np.exp(2*v-3*w)+tau*c0*np.exp(2*v-4*w))
    cap=min(quad(density,-1,roots[0])[0],quad(density,roots[-1],1)[0])
    assert cap>=4-48*eps*A0
    return eps,1/(2*A0),cap,error


def monotone_reference():
    # Check the opposite signs of the two endpoint field inequalities on
    # the selected weak throat in independent (u,v) and Liouville variables.
    eps=1.e-5;S=1.;A=-10/171
    rt=brentq(lambda q:flat_shoot(q,eps,S,A,20.,2.e-13,'uv'),.6,.8)
    rt2=brentq(lambda q:flat_shoot(q,eps,S,A,19.,8.e-14,'fg'),.6,.8)
    assert abs(rt-rt2)<1e-7
    pair=flat_shoot(rt,eps,S,A,21.,2e-13,'uv',True)
    fields=sorted(9*abs(A)*exp(-4*w)/S for w in pair)
    local=max(3*abs(A)*eps*exp(-2*w) for w in pair)
    assert local<1.e-4 and fields[0]<1<fields[1]
    return local,fields


if __name__=='__main__':
    rational_bounds()
    identities()
    for w,n,frac in [(.05,2,8e-5),(-.12,3,-7e-5)]:
        seed=angular_shoot(w,n,frac)
        lo=profile(w,n,frac,48,seed)
        hi=profile(w,n,frac,60,seed)
        assert max(abs(a-b) for a,b in zip(lo[:3],hi[:3]))<2e-9
        print(f'Nonround w={w:+g}, quartic x/sigma={frac:g}, max |alpha|f^2={hi[0]:.9g}, '
              f'p={hi[1]:.9f}, smaller cap sum {hi[2]:.9f}, CDF error {hi[3]:.2g}.')
    local,pair=monotone_reference()
    print(f'Monotone selected throat: maximum |alpha| f^2={local:.9g}, '
          f'axis values of |alpha| L^2 f^4 are {pair[0]:.9f} and {pair[1]:.9f}.')
