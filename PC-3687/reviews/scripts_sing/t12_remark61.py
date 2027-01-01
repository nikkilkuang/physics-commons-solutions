"""Remark 6.1: replace 7/2 by a in f.  f_a(s)=Gamma(1-s)U(1-s,a,1); tract equation tau = C zeta^{a-5/2-2tau} e^{-2 zeta}(1+..).
 a=3   (5/2<a<7/2): is f_0 still an isolated logarithmic branch point?  Do branch points of OTHER zeros accumulate at tau=0?
 a=11/2 (>7/2): does the PIE bound fail?"""
import math, cmath, time
from multiprocessing import Pool
from trk import *
ctx.prec=900
def mk(a):
    a=acb(a)
    def e(s): return acb(1).hypgeom_u(1-s,a)
    fm=(acb(3)/2).gamma()*e(acb(-HALF))
    def N(s,t):
        s,t=A_(s),A_(t)
        return (s+HALF)*(t+HALF)*N1(s,t)+DEL*(e(s)*(1-t).rgamma()+e(t)*(1-s).rgamma()-fm*(1-s).rgamma()*(1-t).rgamma())
    def M(s,t):
        s,t=A_(s),A_(t); return N(s,t)*(1-s).gamma()*(1-t).gamma()
    return N,M
def zpred(lam,b):
    tau=cmath.exp(lam); c0=math.log(0.01*math.sqrt(math.pi*math.e)/math.gamma(1.5)); z=-lam/2+1
    for _ in range(300): z=0.5*(-lam+c0+(b-2*tau)*cmath.log(z))
    return z
def turns(x):
    a,R,K=x; N,M=mk(a)
    lo,hi=-1.0,-0.500001; g=lambda s: M(acb(s),acb(-HALF)+A_(R)).real
    while not bool(g(lo)<0): lo*=1.5
    for _ in range(50):
        m=(lo+hi)/2
        if bool(g(m)<0): lo=m
        else: hi=m
    s,_=solve(N,acb((lo+hi)/2),complex(-0.5+R,0)); out=[c(s)]
    for k in range(K):
        circ=[complex(-0.5+R,0)]+[-0.5+R*cmath.exp(2j*math.pi*j/12) for j in range(1,12)]+[complex(-0.5+R,0)]
        s=follow(N,s,circ,maxds=1.0+0.03*abs(out[-1])); out.append(c(s))
    pr=[-zpred(math.log(R)+2j*math.pi*k,a-2.5)**2 for k in range(K+1)]
    return x,out,pr
def other(m):
    """a=3: branch point of zeros near the positive real axis with index m (sin(pi s-2 sqrt s)=+-1): exact"""
    N,_=mk(3.0); best=None
    s=complex(m+0.5,0)
    for _ in range(50): s=complex(m+0.5+2*math.sqrt(s.real)/math.pi,0)
    for sg in (1,-1):
        for sc in (0.6,1.0,1.4):
            tau=sg*sc*0.01*math.sqrt(math.pi*math.e)/(math.pi/12*math.sqrt(2))*s.real**(-0.25)
            r=crit(N,acb(s.real,0.0),complex(-0.5+tau,0.0),it=40)
            if r is None: continue
            sc_,tc=c(r[0]),c(r[1])+0.5
            if abs(sc_-s)<1.5 and abs(tc)<0.2 and (best is None or abs(tc)<abs(best[1])): best=(sc_,tc)
    return m,s.real,best
def speed(x):
    a,t0=x; N,M=mk(a); out=0; at=None
    # largest |f'| of the real zero s in (-6,-0.05) for t in [t0,t0+2] (exact)
    for q in range(41):
        t=t0+q*0.05+0.001; vals=[(-6+0.02*i) for i in range(298)]
        pv=None
        for v in vals:
            g=float(N(acb(v),acb(t)).real.mid()); 
            if pv is not None and (g>0)!=(pv[1]>0):
                s,_=solve(N,acb((v+pv[0])/2),complex(t,0))
                if s is not None and -6.5<c(s).real<0:
                    h=acb(2)**-70; d=abs(c((N(s,A_(t)+h)-N(s,t))/(N(s+h,t)-N(s,A_(t)))))
                    if d>out: out,at=d,(c(s).real,t)
            pv=(v,g)
    return a,t0,out,at
if __name__=="__main__":
    T=time.time()
    with Pool(6) as p:
        r1=p.map_async(turns,[(3.0,0.002,5),(3.0,0.0005,5),(2.75,0.002,5)],chunksize=1); r2=p.map_async(other,[10,20,40,80,160],chunksize=1)
        for x,o,pr in r1.get():
            print("a,R,turns",x,"\n   s_k :",", ".join(f"{z:.2f}" for z in o),"\n   pred:",", ".join(f"{z:.2f}" for z in pr))
        for m,s,b in r2.get(): print(f"a=3: other zeros, m={m}: predicted s={s:.2f}; branch point",None if b is None else f"s={b[0]:.4f}, tau={b[1]:.6f}; |tau| s^(1/4)={abs(b[1])*abs(b[0])**.25:.4f}")
    print("time",time.time()-T)
