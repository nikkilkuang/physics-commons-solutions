"""(4.8): coefficient c=lim |f'| |t-t*|^{1/2} at every branch point found, from the definition; compare to sqrt(L/(2(pi^2+L^2))) (my own expansion of (4.6)) and to 1/sqrt(2 Lambda).
Then random germs around branch points: |f'| r^{1/2}, r = distance to nearest branch point (<=1)."""
import sys,math,cmath,random; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
from t07_track import branch,F,derivs,newton,mid,fl
from multiprocessing import Pool
def coef(a):
    which,k,s0,t0=a
    prec=500+int(1.5*k); r=branch(which,s0,t0,prec)
    if r is None: return None
    s,t=r; ctx.prec=prec; N=F(which); S=C(s);T=C(t); h=acb(arb(2)**-60)
    v=N(S,T); nss=(N(S+h,T)-2*v+N(S-h,T))/(h*h); nt=(N(S,T+h)-N(S,T-h))/(2*h)
    c=math.sqrt(float((abs(nt/nss)/2).mid()))
    L=complex(cmath.log(2*t))-complex(fl((1-S).digamma()))
    pred=abs(cmath.sqrt(L/(2*(math.pi**2+L*L)))); 
    # random germs around
    rnd=random.Random(k); best=0
    for _ in range(40):
        d=10**rnd.uniform(-5,-0.3)*cmath.exp(1j*rnd.uniform(0,2*math.pi)); t1=t+d
        sg=rnd.choice([1,-1]); q=-2*complex(fl(nt/nss))*d
        s1=s+sg*cmath.sqrt(q); z,fp,ok=newton(N,C(s1),C(t1))
        if ok: best=max(best,abs(fl(fp))*math.sqrt(min(1,abs(d))))
    return which,k,s,t,c,pred,1/math.sqrt(2*math.log(2*abs(t))),best
if __name__=="__main__":
    import re,subprocess
    pts=[('I',3,-0.763,3.36524),('I',5,-0.491,5.17405),('I',11,-0.294,11.04658),('I',21,-0.21,20.99756),('I',51,-0.141,50.96146),('I',101,-0.105,100.94542),('I',201,-0.079,200.93486),
     ('II',1,-0.452,1.26662),('II',2,-0.432,2.49144),('II',3,-0.553,3.32471+0.1955j),('II',5,-0.472,4.68758),('II',7,-0.351,7.12475+0.1178j),('II',9,-0.26,9.02406),('II',9,-0.466,9.15574-0.0516j),('II',21,-0.4,20.97312),('II',21,-0.235,21.01317),
     ('II',31,-0.276,31.07487+0.0496j),('II',31,-0.397,30.79752),('II',51,-0.093,50.92424),('II',101,-0.059,100.90769),('II',201,-0.1,200.95081)]
    with Pool(6) as p: res=p.map(coef,[(w,k,complex(s),complex(t)) for w,k,s,t in pts],chunksize=1)
    print("  M   k   t*                     s*           c=lim|f'||t-t*|^1/2   sqrt(L/2(pi^2+L^2))  1/sqrt(2Lam)   max|f'|r^1/2 (40 germs)")
    for r in res:
        if r: print(f" {r[0]:>2s} {r[1]:4d}  {r[3]:.6f}  {r[2]:.4f}   {r[4]:.4f}   {r[5]:.4f}   {r[6]:.4f}   {r[7]:.4f}")
