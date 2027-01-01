"""(6.1), Lemma 3(ii) and (6.2) for |s| large in different directions, including the border Re s=1 and the edge Re zeta=1"""
import math, cmath, time
from multiprocessing import Pool
from core import *
ctx.prec=900
def one(a):
    z,tau=a
    Z=A_(z); T=A_(tau); s=-Z*Z; t=T-HALF
    N=N1(s,t); VJ=N*(1-s).gamma()*(1-t).gamma()
    base=(1-t).gamma()*((2*t)*Z.log()).exp()      # (-s)^t = zeta^{2t}
    r61=VJ/base-1
    e=acb(1).exp(); pie=(acb.pi()*e).sqrt()
    fs=f_(s); rf=fs/(pie*Z*Z*(-2*Z).exp())-1
    K0=(s+HALF)*VJ+DEL*(f_(t)-f_(acb(-HALF)))/T
    onep=(rf+1)/(-K0/((acb(3)/2-T).gamma()*((1+2*T)*Z.log()).exp()))
    # consistency: M_II = tau K0 + delta f(s)
    lhs=(s+HALF)*(t+HALF)*VJ+DEL*(fs+f_(t)-f_(acb(-HALF))); cons=abs(lhs-(T*K0+DEL*fs))/abs(lhs)
    return z,tau,c(s),abs(c(r61)),abs(c(rf)),abs(c(onep-1)),float(cons.mid()),VJ.rel_accuracy_bits()
if __name__=="__main__":
    T0=time.time(); jobs=[]
    for R in (6.0,12.0,24.0,40.0):
        zs=[R*cmath.exp(1j*th) for th in (0,math.pi/8,math.pi/4,-3*math.pi/8)]
        # border Re s=1:  Im^2-Re^2=1 ; edge Re zeta=1
        x=math.sqrt((R*R-1)/2); zs+=[complex(x,math.sqrt(x*x+1)), complex(1.0,math.sqrt(R*R-1)), complex(1.0,-math.sqrt(R*R-1))]
        for z in zs:
            for tau in (0.12+0j,-0.12+0.02j,0.01j,0.08*cmath.exp(2.2j)): jobs.append((z,tau))
    with Pool(6) as p: R=p.map(one,jobs)
    print("|zeta|  zeta              s                     max|r61|  *|s|^.5  *|s| | max|f/asym-1| *|zeta|^.5 | max|omega| *|zeta|^.5")
    seen=[]
    for z in dict.fromkeys(j[0] for j in jobs):
        g=[r for r in R if r[0]==z]; s=g[0][2]; m1=max(r[3] for r in g); m2=max(r[4] for r in g); m3=max(r[5] for r in g)
        print(f"{abs(z):5.1f}  {z:.3f}  {s:.2f}  {m1:.2e} {m1*abs(s)**.5:.3f} {m1*abs(s):.2f} | {m2:.2e} {m2*abs(z)**.5:.3f} | {m3:.2e} {m3*abs(z)**.5:.3f}   acc>={min(r[7] for r in g)}")
    print("max inconsistency of M_II=tau K0+delta f:",max(r[6] for r in R),"time",time.time()-T0)
