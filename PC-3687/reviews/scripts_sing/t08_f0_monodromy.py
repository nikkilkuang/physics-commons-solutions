"""Theorem 3: f_0(t) for t->-1/2+ and its monodromy around t=-1/2 (exact entire numerator N_II)"""
import math, cmath, time, sys
from multiprocessing import Pool
from trk import *
ctx.prec=300
C0=math.log(0.01*math.sqrt(math.pi*math.e)/math.gamma(1.5))
def zeta_pred(lam):   # leading version of (6.3): 2 zeta - (1-2tau) log zeta = -lam + c(tau)
    tau=cmath.exp(lam); z=-lam/2+1
    ctau=C0
    for _ in range(200): z=0.5*(-lam+ctau+(1-2*tau)*cmath.log(z))
    return z
def real_f0(tau):
    ctx.prec=300
    z=zeta_pred(math.log(tau)+0j).real if tau<0.02 else None
    # bracket on the real axis with M2 (monotone in s)
    lo=-0.5001; hi=-0.5001
    g=lambda s: M2(acb(s),acb(-HALF)+A_(tau)).real
    hi=-0.500001; lo=-1.0
    while not bool(g(lo)<0): lo*=1.6
    for _ in range(60):
        m=(lo+hi)/2
        if bool(g(m)<0): lo=m
        else: hi=m
    return (lo+hi)/2
def turns(a):
    R,K,dirn=a
    ctx.prec=1500
    s=real_f0(R); ctx.prec=1500
    s_,_=solve(N2,acb(s),complex(-0.5+R,0)); out=[c(s_)]
    for k in range(K):
        circ=[-0.5+R*cmath.exp(1j*dirn*2*math.pi*j/16) for j in range(17)]; circ[0]=complex(-0.5+R,0); circ[-1]=circ[0]
        try: s_=follow(N2,s_,circ,maxds=1.0+0.03*abs(out[-1]))
        except AssertionError as e: out.append(None); break
        out.append(c(s_))
    return R,dirn,out
if __name__=="__main__":
    T=time.time()
    print("tau,  f_0 (exact), prediction -zeta^2 from (6.3) with omega=0, f_0/(-log^2(tau)/4)")
    for tau in (1.4,1.0,0.5,0.2,0.1,1e-2,1e-3,1e-5,1e-8,1e-12,1e-20,1e-40):
        s=real_f0(tau); p=-zeta_pred(math.log(tau)+0j).real**2 if tau<0.05 else float('nan')
        print(f"  {tau:.0e} {s:.8f} {p:.5f} {s/(-math.log(tau)**2/4) if tau!=1 else float('nan'):.4f}")
    jobs=[(R,8,1) for R in (0.005,0.02,0.05,0.07,0.085,0.12)]
    with Pool(6) as p:
        for R,d,o in p.imap(turns,jobs):
            print(f"radius {R}: s after k turns: "+", ".join("None" if z is None else f"{z:.3f}" for z in o))
            pr=[-zeta_pred(math.log(R)+2j*math.pi*k)**2 for k in range(len(o))]
            print("      (6.3) with omega=0:       "+", ".join(f"{z:.3f}" for z in pr))
    print("time",time.time()-T)
