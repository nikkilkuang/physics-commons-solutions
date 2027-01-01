"""Theorem 2(c): the real zero f_0(t) of M_II for t -> -1/2 and its continuation around t=-1/2 (tau=t+1/2 kept separately; beta by digamma, f by Kummer's U)."""
import os; os.environ["OMP_NUM_THREADS"]="1"
from mpmath import mp,mpf,mpc,log,exp,pi,sqrt,gamma,loggamma,diff,nstr,e,digamma
from multiprocessing import Pool
from amp2 import f_ref,beta_ref
mp.dps=22; H=mpf(1)/2; f0=f_ref(-H); f1=diff(f_ref,-H); b0=beta_ref(-H)
def V(s,t):
    if s.real<1: return gamma(1-t)*exp(loggamma(1-s)-loggamma(1-s-t))
    return gamma(1-t)*exp(loggamma(s+t)-loggamma(s))*mp.sinpi(s+t)/mp.sinpi(s)
def M(s,tau):
    s=mpc(s); t=tau-H; return (s+H)*tau*(V(s,t)+(beta_ref(s)+beta_ref(t))/4)+(f_ref(s)+(f_ref(t)-f0 if abs(tau)>mpf(10)**-6 else f1*tau))/100
def newton(s,tau):
    s=mpc(s)
    for _ in range(40):
        h=mpf(10)**-8*(1+abs(s)); d=(M(s+h,tau)-M(s-h,tau))/(2*h); ds=-M(s,tau)/d; m=mpf('0.2')*(1+abs(s)); ds=ds if abs(ds)<m else ds*m/abs(ds); s+=ds
        if abs(ds)<mpf(10)**-13*(1+abs(s)): return s
    raise RuntimeError("no convergence")
def z53(lam): return (-lam+log(sqrt(pi*e)/(25*beta_ref(exp(lam)-H))))/2      # (5.4) with omega=0
def real_path(_):
    out=["real zero f_0(t):   t+1/2      f_0(t)      -zeta^2 from (5.4), omega=0     -(1/4)log^2(t+1/2)"]; s=mpf('-0.51')
    for tau in [mpf(k)/20 for k in range(29,1,-1)]+[mpf(10)**(-mpf(k)/4) for k in range(5,97)]:
        s=newton(s,tau); assert abs(s.imag)<1e-12
        if tau==mpf(1) or tau in (mpf(1)/2,mpf(1)/10) or abs(log(tau,10)-mp.nint(log(tau,10)))<1e-9 and int(mp.nint(log(tau,10))) in (-2,-4,-6,-8,-12,-16,-24): out.append(f"   {nstr(tau,3):>8}  {nstr(s.real,10):>14}  {nstr(-(z53(log(tau)).real)**2,8) if tau<0.05 else '':>12}  {nstr(-log(tau)**2/4,7):>10}")
    return "\n".join(out)
def start(rad):
    s=mpf('-0.51'); t=mpf(3)/2
    while t>rad: t=max(rad,t-mpf(1)/20 if t>0.15 else t*mpf('0.6')); s=newton(s,t)
    return s
def turns(a):
    rad,K,sg=a; mp.dps=22; rad=mpf(rad); s=start(rad); n=24; vals=[s]; dev=0; L=log(rad); old=sqrt(-s)
    for k in range(1,n*K+1):          # predictor: d zeta=-(1/2) d log tau
        s=newton(-(old-sg*1j*pi/n)**2,rad*exp(sg*2j*pi*mpf(k)/n)); z=sqrt(-s); dev=max(dev,abs((z-old)/(sg*2j*pi/n)+0.5)); old=z
        if k%n==0: vals.append(s)
    dmin=min(abs(vals[i]-vals[j]) for i in range(len(vals)) for j in range(i))
    return f"radius {nstr(rad,3)}, {K} turns {'counter-clockwise' if sg>0 else 'clockwise'}: s after 0,1,2,... turns: "+", ".join(nstr(v,6) for v in vals)+f";  min distance between these values {nstr(dmin,4)};  max |d zeta/d log(t+1/2)+1/2| = {nstr(dev,3)};  zeta from (5.4) after {K} turns: {nstr(z53(L+sg*2j*pi*K),6)}, numerically {nstr(sqrt(-vals[-1]),6)}"
if __name__=="__main__":
    with Pool(7) as p:
        r=[p.apply_async(real_path,(0,))]+[p.apply_async(turns,(a,)) for a in (("1e-12",5,1),("1e-12",5,-1),("1e-6",5,1),("1e-3",5,1),("1e-3",5,-1),("0.02",4,1))]
        for x in r: print(x.get(),flush=True)
