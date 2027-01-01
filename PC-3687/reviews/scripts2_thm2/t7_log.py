# Theorem 2(c): f_0 on (-1/2,1), monotonicity, asymptotics (5.5), (5.2),(5.3), continuation around t=-1/2
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
from lib2 import *
import math, cmath, random
ctx.prec=250
def M2tau(s,tau):
    """M_II(s,-1/2+tau) with tau acb (exact small tau)"""
    s=A(s); t=tau-HALF
    return (s+HALF)*tau*(V2(s,t)+(beta(s)+beta(t))/4)+(f(s)+(f(t)-fmh()))/100
def V2(s,t): return (1-s).gamma()*(1-t).gamma()*(1-s-t).rgamma()
def newton(F,s,n=60,tol=1e-40):
    s=A(s); h=acb(10)**(-25)
    for _ in range(n):
        d=(F(s+h)-F(s-h))/(2*h); ds=F(s)/d; s=acb(s.mid() if hasattr(s,'mid') else s)-ds; s=acb(s.real.mid(),s.imag.mid())
        if abs(complex(ds))<tol: break
    return s
print("== Step 1: real zero f_0(t), monotone M_II(.,t) on s<-1/2, value at s=-1/2")
bad=0
for t in [-0.499,-0.45,-0.3,-0.1,0.0001,0.3,0.6,0.9,0.99]:
    prev=None
    for k in range(0,240):
        s=-0.5-0.0005*1.06**k*1.0
        v=complex(M2tau(s,A(t)+HALF)).real
        if prev is not None and v>=prev: bad+=1
        prev=v
print("  monotonicity violations:",bad, " M(-1/2,t)-f(t)/100 =",max(abs(complex(M2tau(-HALF,A(t)+HALF)-f(t)/100)) for t in (-0.4,0.2,0.7)))
print("== real f_0")
tab={}
s=A(-0.52)
c0=math.log(math.sqrt(math.pi*math.e)/25/(2-math.pi/2))
for e in [1,0.5,1e-1,1e-2,1e-3,1e-4,1e-6,1e-8,1e-12,1e-16,1e-24,1e-40,1e-80]:
    tau=acb(arb(str(e)) if e in (1,0.5) else arb(10)**int(round(math.log10(e))))
    # start guess by bisection in zeta
    F=lambda z: complex(M2tau(-A(z)*A(z),tau)).real
    lo,hi=math.sqrt(0.5)+1e-9,200.0
    for _ in range(70):
        mid=(lo+hi)/2
        if F(mid)>0: lo=mid
        else: hi=mid
    z=(lo+hi)/2; tab[e]=-z*z
    pred=-0.25*(math.log(1/e)+c0)**2
    print("   tau=%.0e f_0=%.6f  -(log(1/tau)+c0)^2/4=%.4f  2zeta-log(1/tau)-c0=%.4f"%(e,-z*z,pred,2*z-math.log(1/e)-c0))
print("== (5.2): sup over |zeta|=R, Re zeta>=1, |tau|=1/8 or small, of |K0/(-zeta^2 beta(t)/4)-1| R^{3/4}")
def K0(s,tau):
    t=tau-HALF
    return (s+HALF)*(V2(s,t)+(beta(s)+beta(t))/4)+(f(t)-fmh())/(100*tau)
for R in [5,10,20,40,80]:
    ctx.prec=250+20*R
    m1=m2=0
    for k in range(-14,15):
        th=math.acos(1/R)*k/14; z=A(R*cmath.exp(1j*th))
        for tau in [A(0.125*cmath.exp(2j*math.pi*q/8)) for q in range(8)]:
            m1=max(m1,abs(complex(K0(-z*z,tau)/(-z*z*beta(tau-HALF)/4)-1)))
        tau=acb(10)**(-12); m2=max(m2,abs(complex(K0(-z*z,tau)/(-z*z*beta(tau-HALF)/4)-1)))
    print("   R=%d: |tau|=1/8: %.3f (*R^.75=%.2f)   tau=1e-12: %.3f (*R=%.2f)"%(R,m1,m1*R**.75,m2,m2*R))
ctx.prec=250
print("== continuation of f_0 around t=-1/2")
for (rho,turns) in [(1e-12,6),(1e-6,6),(1e-3,6),(1e-2,5)]:
    zz=math.sqrt(-tab[rho]); logr=math.log(rho)
    for sgn in (1,-1):
        z=A(zz); N=40; vals=[complex(z)]; maxstep=0
        for k in range(1,turns*N+1):
            ph=sgn*2*math.pi*k/N
            tau=acb(10)**int(round(math.log10(rho)))*(acb(0,1)*acb.pi()*2*sgn*k/N).exp()
            F=lambda x: M2tau(-x*x,tau)
            znew=newton(F,z-acb(0,1)*sgn*math.pi/N,tol=1e-30)
            maxstep=max(maxstep,abs(complex(znew-z))); z=znew
            if k%N==0: vals.append(complex(z))
        s0=vals[0]**2
        print("   |tau|=%.0e sign %+d: zeta after j turns:"%(rho,sgn)," ".join("%.3f%+.3fi"%(v.real,v.imag) for v in vals)," min|s_j-s_0|=%.3f max step %.3f"%(min(abs(v*v-s0) for v in vals[1:]),maxstep),flush=True)
