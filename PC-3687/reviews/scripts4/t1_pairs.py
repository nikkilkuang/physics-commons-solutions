# Item 1: pairs of branch points at the passage of sigma_k; distance*k*2^k -> 12/sqrt(pi)?
import sys; sys.path.insert(0,'reviews/scripts4')
from rlib import *
import math
setdps(150)
h=q(1,2)
def bis(fun,a,b,n=700):
    fa=fun(a).real
    for _ in range(n):
        m=mid((a+b)*h); fmv=fun(m).real
        if (fmv>0)==(fa>0): a=m
        else: b=m
        if abs(complex((b-a)*acb(10)**140))<1: break
    return mid((a+b)*h)
def that(k):
    g=lambda tau: 1+(k+1-tau+h)*tau-1/(k+1-tau)
    return bis(g,acb(-2)/k,acb(0))-h
e=acb(arb(10)**(-40))
def P(s,t): return NI(s,t)/(s+t).gamma()   # normalised
def dd(fun,s,t):
    # value, fs, ft, fss, fst by central differences
    f0=fun(s,t); fp=fun(s+e,t); fm_=fun(s-e,t); gp=fun(s,t+e); gm=fun(s,t-e)
    fpp=fun(s+e,t+e); fpm=fun(s+e,t-e); fmp=fun(s-e,t+e); fmm=fun(s-e,t-e)
    return f0,(fp-fm_)/(2*e),(gp-gm)/(2*e),(fp-2*f0+fm_)/(e*e),(fpp-fpm-fmp+fmm)/(4*e*e)
def newton2(s,t,steps=60):
    for i in range(steps):
        f,fs,ft,fss,fst=dd(P,s,t)
        det=fs*fst-ft*fss
        a=(f*fst-ft*fs)/det; b=(fs*fs-f*fss)/det
        s=mid(s-a); t=mid(t-b)
        if max(abs(complex(a*acb(10)**45)),abs(complex(b*acb(10)**45)))<1: return s,t
    return None
def Ntau(k,t):  # smooth part position s0 minus sigma_k
    sg=newton(NA,acb(k)-t,t)
    # smooth G ~ -1/s - (4/3)(1-t)/s^2
    tau=t+h
    Gs=-1/sg-q(4,3)*(1-t)/(sg*sg)
    return (sg+h)*tau+1+Gs, sg
rows=[]
import sys
for k in [6,7,8,9,10,12,14,16,20,25,30,40,50,60,80,100,110,120]:
    # t where smooth zero meets the pole
    f=lambda t: Ntau(k,t)[0]
    a=-h-acb('1.35')/k; b=-h-acb('0.75')/k
    tc=bis(f,a,b,60)
    sg=Ntau(k,tc)[1]
    # residue of -G at sigma: rho = -NB/NA_s
    rho=-(NB(sg,tc)/ds(NA,sg,tc))
    lead=q(9,1)/acb.pi()*k*acb(4)**(-k)
    tau=tc+h
    d=(rho/(-tau)).sqrt()
    # speed of s0 - sigma : s0' ~ 1/tau^2, sigma'=-1
    v=1/(tau*tau)+1
    sol=[]
    for sign in (-1,1):
        r=newton2(sg+sign*d, tc+2*sign*d/v)
        sol.append(r)
    if None in sol: print(k,'newton failed'); continue
    (s1,t1),(s2,t2)=sol
    lo=that(k-1) if k>4 else None; hi=that(k)
    inside=(complex((t1-lo)*acb(10)**6).real>0, complex((t2-t1)*acb(2)**k*k).real>0, complex((hi-t2)*acb(10)**6).real>0)
    dist=t2-t1
    print(k,'t*=%.12f s*=%.8f | t*=%.12f s*=%.8f'%(complex(t1).real,complex(s1).real,complex(t2).real,complex(s2).real),
          ' dist*k*2^k=%.5f'%complex(dist*k*acb(2)**k).real,' rho/lead=%.5f'%complex(rho/lead).real,' between that_{k-1},that_k:',inside, ' s1<sigma<s2:', complex(s1-newton(NA,acb(k)-t1,t1)).real<0<complex(s2-newton(NA,acb(k)-t2,t2)).real)
print('12/sqrt(pi)=',12/math.sqrt(math.pi))
