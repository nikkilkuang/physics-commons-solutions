# random sample of accepted leaves of inner.cpp: raw values with the orbit from raw integration
import sys, random
from raw import *
from orbit_raw import Orb
random.seed(4); L=open(sys.argv[1]).read().strip().split('\n'); N=int(sys.argv[2]); random.shuffle(L); viol=0;n=0;skip=0;tF=tG=1e9;mF=mG=1e9;kinds={2:0,3:0}
import time; T00=time.time()
for il,l in enumerate(L[:N]):
    if il%25==0: print("leaf",il,"t=%.0f s"%(time.time()-T00),"raw points",n,"violations",viol,flush=True)
    v=[float(t) for t in l.split()]; k0,k1,p0,p1,s0,s1,t0,t1,c0,c1=v[:10]; kind=int(v[10]); 
    kap=max(random.choice([k0,k1,random.uniform(k0,k1)]),1e-4); p=max(random.choice([p0,p1,random.uniform(p0,p1)]),.004); 
    if kap>1-1e-6: kap=1-1e-6
    try: o=Orb(kap,p)
    except Exception as e: print('orbit?',kap,p,e); continue
    P=Par(kap,p)
    for _ in range(3):
        s=random.uniform(s0,s1); t=random.uniform(t0,t1); chi=random.uniform(c0,c1); 
        if t<1e-6: continue
        b=o.uB(s)/(o.k*o.P); fw,gw,fg,gg,rx,db,rho=innerF(P,mpf(s),mpc(b),mpf(t),mpf(chi)); uh=P.p**3*mpc(b)+t*exp(1j*mpf(chi))
        if kind==3 and abs(uh)>mpf('.6'): skip+=1; continue      # outside the region of (I),(A): nothing is claimed
        n+=1; kinds[kind]+=1
        if kind==2:
            if abs(uh)>=mpf('.3'): viol+=1; print('CORE LEAF OUTSIDE',l)
            a,g=fg,gg
        else:
            f=arg(1-P.p**3*mpc(b)/uh); m=mpf('1.5149')*abs(f)*abs(rx)*P.k; a=min(fw,fg)-m/(8*P.p**2); g=min(gw,gg)-4*m/P.k
            if abs(uh)<mpf('.3'): a,g=fg,gg
        if a<v[11]-1e-9 or g<v[12]-1e-9 or a<=0 or g<=0: viol+=1; print('VIOLATION',l,mp.nstr(a,6),mp.nstr(g,6))
        tF=min(tF,a-v[11]); tG=min(tG,g-v[12]); mF=min(mF,a); mG=min(mG,g)
print('leaves',min(N,len(L)),'raw points compared',n,kinds,'(points with |u|>0.6k skipped:',skip,')','violations',viol,'smallest raw margins met F %s G %s; smallest raw - certified: F %s G %s'%tuple(mp.nstr(x,4) for x in (mF,mG,tF,tG)))
