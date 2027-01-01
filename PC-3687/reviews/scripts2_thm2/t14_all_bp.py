# all branch points (Phi=Phi_s=0) over D' for 7/16<Re t<Tmax found by multistart Newton; order; c=lim|f'|d^{1/2}
import sys; sys.path.insert(0,'reviews/scripts2_thm2')
import numpy as np, warnings, time
warnings.filterwarnings('ignore')
from fast import *
import t6_bp_core as c
seed=int(sys.argv[1]); lo=int(sys.argv[2]); hi=int(sys.argv[3])
rng=np.random.default_rng(seed); t0=time.time(); allb=[]
T0s=list(range(lo,hi,2)); per=52.0/len(T0s)
for T0 in T0s:
    t1=time.time(); n=0; loc=[]
    while time.time()-t1<per:
        # half of the starts near s=0..-1/2, others along the whole zero curve
        if rng.uniform()<0.75: s=complex(rng.uniform(-1.2,0.45),rng.uniform(-1.2,1.2))
        else: s=complex(-rng.uniform(0,1)*(T0+1),rng.uniform(-0.7,0.7)*(T0+2))
        tp=complex(rng.uniform(-1.1,1.1),rng.uniform(-0.35,0.35))
        if T0+tp.real<0.4: continue
        n+=1
        try: r=c.bp(s,T0,tp,it=30)
        except Exception: continue
        if r[2] and abs(r[1].imag)<0.36 and -1.05<r[1].real<=1.05 and T0+r[1].real>7/16-0.02 and r[0].real<0.5 and abs(r[0]+0.5)>1e-3:
            if all(abs(r[1]-q[1])+abs(r[0]-q[0])>1e-4 for q in loc): loc.append(r)
    for s,tp,_,f2,ft in loc:
        t=T0+tp
        if all(abs(t-q[0])+abs(s-q[1])>1e-4 for q in allb): allb.append((t,s,abs(ft/(2*f2))**.5,abs(f2)))
    print("T0=%d starts %d -> %d"%(T0,n,len(loc)),flush=True) if T0==T0s[0] else None
allb.sort(key=lambda q:(q[0].real,q[0].imag))
ind=[q for q in allb if abs(q[0].imag)<0.25 and q[0].real>0.5]; 
print("branch points found in D': %d ; in D: %d, of these real: %d; min|Phi_ss| %.2f ; max c=%.3f"%(sum(abs(q[0].imag)<5/16 for q in allb),len(ind),sum(abs(q[0].imag)<1e-6 for q in ind),min(q[3] for q in allb),max(q[2] for q in allb)))
print("non-real ones:",["t*=%.4f%+.4fi s*=%.3f%+.3fi"%(q[0].real,q[0].imag,q[1].real,q[1].imag) for q in allb if q[0].imag>1e-6])
print("real ones:",["%.4f"%q[0].real for q in allb if abs(q[0].imag)<=1e-6])
