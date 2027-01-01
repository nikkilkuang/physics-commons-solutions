"""Remark 2.1, all k=7..20: starting values do not use the author's table.  The large zero sits near the root of
1+(s+1/2)(t+1/2)-1/s=0 and passes the lattice zero s=k-t at t=tm; start Newton for N=N_s=0 on both sides of tm."""
import re
src=open('reviews/scripts5/remark21.py').read().split("tab={")[0]
exec(src)
def tm(k):
    F=lambda t: 1+(k-t+mp.mpf(1)/2)*(t+mp.mpf(1)/2)-1/(k-t)
    return float(mp.findroot(F,(-0.5-1/(k+1.0),-0.5-1/(k+0.6))))
for k in range(7,21):
    t0=tm(k); found={}
    for fac in (0.3,0.5,0.8,1.2,2,3):
        for sg in (-1,1):
            for ds in (-0.15,-0.03,0,0.03,0.15):
                d=sg*fac*3.4*2.0**-k/k
                try: s,t=newton(k-t0+ds*(1 if k<10 else 2.0**(-(k-10)/2)),t0+d)
                except Exception: continue
                tr=float(t.real); ti=float(t.imag)
                if abs(ti)<1e-18 and abs(tr-t0)<0.02 and abs(s+tr-k)<0.45:
                    f=abs(complex(NI(acb(s),t)))
                    found[round(tr,13)]=s
    a,b=float(that(k-1)),float(that(k)); ts=sorted(found)
    print("k=%2d  that_{k-1}=%.7f that_k=%.7f  branch points with |s+t-k|<0.45: %s ; between: %s ; distance*k*2^k=%s"%(k,a,b,["%.10f (s=%.5f)"%(x,found[x]) for x in ts],[a<x<b for x in ts],"%.3f"%((ts[-1]-ts[0])*k*2**k) if len(ts)==2 else "-"))
