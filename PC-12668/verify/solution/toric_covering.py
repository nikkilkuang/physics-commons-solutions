"""Signed cumulative Liouville densities and cap-mass/length exclusion at large axis slope."""
from fractions import Fraction
import numpy as np
import sympy as sp
from numpy.polynomial import legendre as lg
from scipy.integrate import quad, simpson, cumulative_simpson
from toric_contrast import shoot, collocate


def algebra():
    t,b,z,s=sp.symbols('t b z s',positive=True)
    U=-2*b*t**3+2*z*t**4+12*s*t**2
    Uw=-t*sp.diff(U,t)
    assert sp.expand(4*U+Uw+2*b*t**3-24*s*t*t)==0
    assert sp.expand(4*U+4*Uw/3+8*z*t**4/3-16*s*t*t)==0
    eps0=z/3; eps1=b/4
    assert sp.factor((s*eps0/eps1**2)*(eps1*t**3)**2/(eps0*t**4)-s*t*t)==0
    r,tau=sp.symbols('r tau',positive=True)
    assert sp.factor((24*s*r*r-16*s*r*r-8*(tau-1)).subs(s,(tau-1)/tau**2)
                     -8*(tau-1)*(r*r/tau**2-1))==0
    # Independent source bookkeeping and covering algebra.
    m=Fraction(2,9)
    delta=(3*m/2)/(1+3*m/2)
    eta=m/(2+3*m)
    v=3*delta+eta
    speed=(1-3*m/2)*(1-v*v)
    time=2*delta/speed
    mass=4*(1+3*m/2)*delta
    assert (delta,v,speed,time,mass,time*mass)==(Fraction(1,4),Fraction(5,6),
              Fraction(11,54),Fraction(27,11),Fraction(4,3),Fraction(36,11))
    assert time*mass<4
    print('Original meridian potentials, all three densities and forcing order exact; '
          'length <= 27/11 and positive integrated potential <= 4/3 at m=2/9.')


def background(wpole,n,D,seed):
    sig,solution=seed
    A,W,sig,error=collocate(wpole,n,0.,D,sig,solution)
    assert error<1e-6
    z=3+6*sig;beta=4+12*sig
    c0=z/3;c1=beta/4
    s=sig*c0/c1**2
    tau=2/(1+np.sqrt(1-4*s))
    def logs(t):
        v,w=lg.legval(t,A),lg.legval(t,W)
        return c0*np.exp(2*v-4*w),c1*np.exp(2*v-3*w)
    def area(zero,one,lo=-1.,hi=1.):
        return quad(lambda t:logs(t)[0]**zero*logs(t)[1]**one,lo,hi,epsabs=2e-13)[0]
    I0=area(1,0);I1=area(0,1);I2=area(-1,2)
    m=4*s*I2
    assert max(abs(8*I0-4*(1+m)),abs(8*I1-4*(1+1.5*m)))<2e-12
    C=2*np.exp((lg.legval(-1,A)+lg.legval(1,A))/2)
    J=I0/c0
    r02=2*C*np.sqrt(c0)*J
    p=C*C*J/r02**2
    assert abs(m-1/(2*p)+1)<6e-13
    rootW=W.copy(); rootW[0]+=np.log(c1/(c0*tau))
    roots=sorted(k.real for k in lg.legroots(rootW) if abs(k.imag)<1e-7 and abs(k.real)<1)
    assert len(roots)>=2
    aL,bR=roots[0],roots[-1]
    left=8*(tau*area(1,0,-1,aL)+area(0,1,-1,aL))
    right=8*(tau*area(1,0,bR,1)+area(0,1,bR,1))
    assert min(left,right)>4
    def wq(t):
        w=lg.legval(t,rootW);e0,e1=logs(t)
        # Divide q in xi coordinates by 1-t² for dxi integration.
        # q=(8*tau*e^F0)[(exp w-1)/w] (1-s*tau*(1+exp w)).
        mean=np.expm1(w)/w if abs(w)>1e-11 else 1+w/2
        return 8*tau*e0*mean*(1-s*tau*(1+np.exp(w)))
    lyp=[]
    for l,r in zip(roots,roots[1:]):
        prod=(np.arctanh(r)-np.arctanh(l))*quad(lambda t:max(0.,wq(t)),l,r,epsabs=2e-12)[0]
        lyp.append(prod)
        assert prod>=4
    # The numerical field polynomials satisfy all individual CDF identities
    # from the original coordinates, including the two independent axis slopes.
    t=np.linspace(-1,1,4001);e0,e1=logs(t)
    def cdf(v):
        integ=cumulative_simpson(v,x=t,initial=0)
        return 2*integ/integ[-1]-1
    a,b,c=(cdf(x) for x in (e0,e1,e1*e1/e0))
    f0=-2*t+(1-t*t)*lg.legval(t,lg.legder(2*A-4*W))
    f1=-2*t+(1-t*t)*lg.legval(t,lg.legder(2*A-3*W))
    residual=max(np.max(abs(f0+2*(1+m)*a-2*m*c)),
                 np.max(abs(f1+2*(1+1.5*m)*b-3*m*c)))
    assert residual<1.5e-9
    assert max(abs(simpson(a*e1*e1/e0,x=t)),abs(simpson(b*e1*e1/e0,x=t)))<1.6e-9
    return p,left,right,min(lyp),len(roots),residual


if __name__=='__main__':
    algebra()
    for w,n in [(0.05,2),(-.05,2),(-.2,3),(.03,4)]:
        seed=shoot(w,n,0.)
        lo=background(w,n,48,seed)
        hi=background(w,n,64,seed)
        assert np.max(abs(np.array(lo[:5])-np.array(hi[:5])))<4e-9
        p,L,R,prod,zeros,res=hi
        print(f'w={w:+g}, n={n}, p={p:.9f}, shifted warp zeros {zeros}, '
              f'cap sums {L:.9f}, {R:.9f}, smallest nodal product {prod:.9f}, '
              f'independent integrated-row error {res:.2g}.')
