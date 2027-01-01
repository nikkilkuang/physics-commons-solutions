"""Adversarial random search: t uniform in D (Re t log-uniform in (0.5,205), Im t in [0,1/4], 40% of them within 0.002 of 1/4),
all zeros reachable near |s|<3.5 ; for each germ with |f'|>1.5 find nearest branch point by 2D Newton and form |f'| * min(1,|t-t*|)^{1/2}."""
import sys,math,cmath,random,time; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
from t07_track import branch,F,newton,mid,fl
from multiprocessing import Pool
def job(a):
    seed,which,ntr=a; rnd=random.Random(seed); out=[]; nz=0; mx=0; mxfar=0; fails=[]
    for _ in range(ntr):
        T=math.exp(rnd.uniform(math.log(0.5001),math.log(205)))
        y=rnd.uniform(0,0.25) if rnd.random()<0.6 else 0.25-rnd.uniform(0,0.002)
        t=complex(T,y); prec=300+int(1.4*T); ctx.prec=prec; N=F(which); seen=[]
        for _k in range(7):
            s0=complex(rnd.uniform(-1.2,1.2),rnd.uniform(-1.8,1.8))
            try: z,fp,ok=newton(N,C(s0),C(t),maxit=25)
            except Exception: continue
            if not ok: continue
            z=fl(z); fp=abs(fl(fp))
            if z.real<-2*T-3 or abs(z)>60 or any(abs(z-q)<1e-7 for q in seen): continue
            seen.append(z); nz+=1; mx=max(mx,fp)
            if fp>1.5:
                best=None
                for tr in range(10):
                    d=0 if tr==0 else 0.25*(1 if tr<5 else 2)*complex(rnd.uniform(-1,1),rnd.uniform(-1,1))
                    r=branch(which,z+d,t+(0 if tr==0 else 0.25*complex(rnd.uniform(-1,1),rnd.uniform(-1,1))),prec)
                    ctx.prec=prec
                    if r and (best is None or abs(r[1]-t)+abs(r[0]-z)<abs(best[1]-t)+abs(best[0]-z)): best=r
                    if best and tr>=3 and abs(best[1]-t)<0.3: break
                if best is None: fails.append((which,t,z,fp)); continue
                out.append((fp*math.sqrt(min(1,abs(best[1]-t))),fp,abs(best[1]-t),t,z,best[1]))
    return which,nz,mx,out,fails
if __name__=="__main__":
    t0=time.time(); per=int(sys.argv[1]) if len(sys.argv)>1 else 60
    jobs=[(1000+i,'I' if i%2 else 'II',per) for i in range(24)]
    with Pool(6) as p: res=p.map(job,jobs,chunksize=1)
    for w in ('I','II'):
        nz=sum(r[1] for r in res if r[0]==w); mx=max(r[2] for r in res if r[0]==w); O=[o for r in res if r[0]==w for o in r[3]]; Fa=[f for r in res if r[0]==w for f in r[4]]
        print(f"M_{w}: zeros examined {nz}; max|f'|={mx:.2f}; germs with |f'|>1.5: {len(O)}; no branch point found: {len(Fa)}")
        if O:
            O.sort(key=lambda o:-o[0]); print("   largest |f'| min(1,dist)^{1/2}:"); 
            for o in O[:5]: print(f"     ratio={o[0]:.3f} |f'|={o[1]:.3f} dist={o[2]:.4f} t={o[3]:.4f} s={o[4]:.4f} t*={o[5]:.4f}")
            O.sort(key=lambda o:-o[2]); print("   farthest from a branch point with |f'|>1.5:", [f"{o[1]:.2f}@{o[2]:.3f}" for o in O[:6]])
        for f in Fa[:8]: print("   FAIL",f)
    print(f"{time.time()-t0:.0f}s")
