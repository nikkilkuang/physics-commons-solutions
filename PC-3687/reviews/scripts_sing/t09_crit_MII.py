"""all critical points (branch points) of the zero functions of M_II with |t+1/2|<0.13, |s| bounded: grid of Newton starts on the exact N_II;
   gives the largest admissible rho in Theorem 3"""
import math, cmath, time, random
from multiprocessing import Pool
from trk import *
ctx.prec=300
def job(a):
    s0,t0=a
    try: r=crit(N2,acb(s0.real,s0.imag),t0-0.5,it=30)
    except Exception: return None
    if r is None: return None
    return c(r[0]),c(r[1])+0.5
if __name__=="__main__":
    T=time.time(); jobs=[]
    for x in [-4,-2.5,-1.5,-0.9,-0.5,0,0.5,1,1.5,2.5,3.5,4.5,5.5,6.5,7.5,8.5,9.5,10.5,12.5,14.5,16.5,18.5,20.5]:
        for y in (0.05,0.7,1.6,3.0,5.0):
            for tau in (0.03j,0.03,-0.03,0.08,-0.08,0.06j): jobs.append((complex(x,y),complex(tau)))
    with Pool(6) as p: R=p.map(job,jobs,chunksize=8)
    S=[]
    for r in R:
        if r is None: continue
        s,tau=r
        if abs(tau)<0.13 and abs(s)<40 and not any(abs(s-a)+abs(tau-b)<1e-8 for a,b in S): S.append((s,tau))
    S.sort(key=lambda z:abs(z[1]))
    for s,tau in S: print(f"  |tau|={abs(tau):.6f} tau={tau:.6f}  s={s:.5f}")
    print(len(S),"time",time.time()-T)
    print("predicted accumulation points tau_+-: solve (pi eps/3) 2^{1/2-tau} tau = +-delta sqrt(pi e):")
    for sg in (1,-1):
        x=0.05*sg
        for _ in range(50): x=sg*0.01*math.sqrt(math.pi*math.e)/(math.pi/12*2**(0.5-x))
        print("   ",x)
