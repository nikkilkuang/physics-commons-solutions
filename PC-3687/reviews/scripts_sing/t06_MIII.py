"""Referee's variant M_III=(s+1/2)(t+1/2)(V-eps J)+delta : f_0 -> -infinity at t=-1/2 on its PRINCIPAL sheet and square-root branch points
of the principal sheet of f_0 accumulate at t=-1/2 (robust violation of Assumption 1, independent of the choice of sheets/cuts)."""
import math, cmath, time
import mpmath as mp
from multiprocessing import Pool
from trk import *
ctx.prec=256
def N3(s,t):
    s,t=A_(s),A_(t)
    return (s+HALF)*(t+HALF)*N1(s,t)+DEL*(1-s).rgamma()*(1-t).rgamma()
cc=0.01/math.gamma(1.5)
def pred(m,sgn=1):
    # e^{-i pi s} = -4 pi i A s^{3/2} * (corrections), s=2m+1/2+...; upper half plane s
    A=float(mp.pi/12*mp.sqrt(2)*mp.rgamma(1.5))
    s=complex(2*m+0.5,1.0)
    for _ in range(100):
        rhs=-4j*math.pi*A*s**1.5
        lg=cmath.log(rhs)            # -i pi s = lg + 2 pi i j
        s_new=(lg+0j)/(-1j*math.pi)
        # shift by even integer to be near 2m+1/2
        s_new+=2*round((2*m+0.5-s_new.real)/2)
        s=s_new
    tau=1j*cc/cmath.sqrt(s)/(1-1/(2+2j*math.pi*s))
    return s,tau
def job(m):
    s,tau=pred(m); r=crit(N3,acb(s.real,s.imag),complex(-0.5+tau.real,tau.imag))
    if r is None: return m,(s,tau),None
    sc,tc=r; tb=c(tc)+0.5
    # f_0 on the real axis at tau=|tb| then along the arc |tau|=const to angle arg tb, stop just before tb; then small circle
    R=abs(tb); th=cmath.phase(tb)
    s0=-(cc/R)**2
    s_,_=solve(N3,acb(s0),complex(-0.5+R,0)); 
    if s_ is None: return m,(s,tau),(c(sc),tb,None)
    sreal=c(s_)
    eps_=0.03*0.5/m   # angle distance (spacing between consecutive branch points ~ R/(2m))
    arc=[-0.5+R*cmath.exp(1j*(th-eps_)*j/80) for j in range(81)]
    e1=follow(N3,s_,arc)
    rad=abs(tb+0.5-0.5-(arc[-1]+0.5)); start=arc[-1]
    ph0=cmath.phase(start+0.5-tb)
    circ=[tb-0.5+rad*cmath.exp(1j*(ph0+2*math.pi*j/24)) for j in range(25)]
    e2=follow(N3,e1,circ); e3=follow(N3,e2,circ)
    # go back to the positive real axis on the other sheet
    back=arc[::-1]; e4=follow(N3,e2,back)
    return m,(s,tau),(c(sc),tb,(sreal,c(e1),c(e2),c(e3),c(e4)))
if __name__=="__main__":
    T=time.time()
    # real zero f_0
    print("real zero f_0(t) of M_III:  tau, f_0, f_0*tau^2/(-c^2)")
    s=None
    for tau in (0.5,0.1,0.03,0.01,0.003,0.001):
        g=-(cc/tau)**2-0.5
        s,_=solve(N3,acb(g),complex(-0.5+tau,0),it=100); print("  ",tau,c(s).real, c(s).real*tau*tau/(-cc*cc))
    with Pool(6) as p:
        for m,pr,r in p.imap(job,(3,5,8,12,20,30,45)):
            if r is None: print(m,"crit failed",pr); continue
            sc,tb,e=r
            print(f"m={m}: branch point tau={tb:.6f} |tau|={abs(tb):.6f} arg/(pi/2)={cmath.phase(tb)/(math.pi/2):.4f}  s={sc:.4f} (pred s={pr[0]:.3f}, tau={pr[1]:.6f})")
            if e: print(f"      f_0(real tau=|tau_m|)={e[0].real:.4f} --arc--> near tau_m: s={e[1]:.4f} --loop--> {e[2]:.4f} --loop--> {e[3]:.4f};  other sheet back on the real axis: s={e[4]:.4f}")
    print("time",time.time()-T)
