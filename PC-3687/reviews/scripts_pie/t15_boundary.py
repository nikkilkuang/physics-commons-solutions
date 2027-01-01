"""Branch points just OUTSIDE D (|Im t*| slightly > 1/4): sup of |f'| at t in D whose distance to every branch point INSIDE D is > 0.9."""
import sys; sys.path.insert(0,'reviews/scripts_pie')
import numpy as np, math, mpmath as mp
mp.mp.dps=40
eps=mp.mpf(1)/4
def Phi(s,x,k0):   # log of (3/eps) G (1+eps rho) for M_I, k0 even, t=k0+x ; high precision, exact Gamma ratio
    t=k0+x; w=x+s
    return mp.log(3/(eps*mp.pi))+s*mp.log(2)+mp.loggamma(1-s)+mp.loggamma(t+s)-mp.loggamma(t)+mp.log(mp.sin(mp.pi*w))+mp.log(1+eps/(2*t))
def F(s,x,k0): return mp.exp(Phi(s,x,k0))-1
def dF(s,x,k0):
    t=k0+x; L=mp.log(2)-mp.digamma(1-s)+mp.digamma(t+s)+mp.pi*mp.cot(mp.pi*(x+s))
    Lt=mp.digamma(t+s)-mp.digamma(t)+mp.pi*mp.cot(mp.pi*(x+s))
    return L,Lt
def bp(k0,s,x):
    """F=0 & D_s=0"""
    sol=mp.findroot(lambda a,b:(F(a,b,k0),dF(a,b,k0)[0]),(s,x),tol=1e-28,maxsteps=60); return sol[0],sol[1]
def level(k0,s,x): 
    s,x=bp(k0,s,x); return s,x
# branch of level j: start from reduced values at 1e6 (j=1: x~-0.0843+0.2081i, s~0.019-0.2081i)
for j,k_start,s0,x0,lo,hi in ((1,10**6,mp.mpc(0.019,-0.2081),mp.mpc(-0.0843,0.2081),5*10**4,10**6),(2,10**10,mp.mpc(0.032,-0.2583),mp.mpc(0.9274,0.2583),10**10,10**12)):
    s,x=bp(k_start,s0,x0); print(f"level j={j}: k0={k_start:.0e}: t*=k0+{mp.nstr(x,8)}, s*={mp.nstr(s,8)}")
    # continue in k0 to the crossing Im x = 1/4 by bisection in log k0
    a,b=mp.log(lo),mp.log(hi); st={}
    def at(lk,seed):
        return bp(mp.exp(lk),*seed)
    # walk from k_start
    cur=(s,x); lk=mp.log(k_start); target=None
    step=mp.mpf('0.1')*(-1 if x.imag<0.25 else 1)
    prev=(lk,cur)
    while True:
        lk2=lk+step; c2=at(lk2,cur)
        if (c2[1].imag-0.25)*(cur[1].imag-0.25)<=0: break
        lk,cur=lk2,c2
    lo_,hi_=(lk,lk2) 
    c=cur
    for _ in range(80):
        m=(lo_+hi_)/2; c=at(m,c)
        if (c[1].imag-0.25)*(cur[1].imag-0.25)>0: lo_=m
        else: hi_=m
    K=mp.exp((lo_+hi_)/2); print("   Im t*=1/4 at k0 =",mp.nstr(K,16))
    k0=int(mp.floor(K/2))*2   # largest even integer below: Im t* slightly above 1/4
    s,x=bp(k0,*c); d=x.imag-mp.mpf(1)/4
    print(f"   k0={k0}: Im t*-1/4 = {mp.nstr(d,5)}  (outside D)")
    t=mp.mpc(x.real,mp.mpf(1)/4-mp.mpf(10)**-25)     # a point of D
    zz=mp.findroot(lambda a:F(a,t,k0),s+mp.sqrt(abs(d))*0.2,tol=1e-26); L,Lt=dF(zz,t,k0)
    print(f"   germ at t=k0+{mp.nstr(t,8)} in D: |f'|={mp.nstr(abs(-Lt/L),6)}, |f'|*dist^(1/2)={mp.nstr(abs(Lt/L)*mp.sqrt(d),5)}")
