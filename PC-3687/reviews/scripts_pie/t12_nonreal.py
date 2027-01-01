"""Systematic list of ALL branch points of M_I / M_II with t in D near Re t ~ k (window 2 units), from the definition,
by the winding number of the discriminant of the zeros in a tracked bunch + 2D Newton."""
import sys,math,cmath,random; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
from t07_track import branch,F
from multiprocessing import Pool
def job(a):
    which,k,seed=a; rnd=random.Random(seed*1000+k); prec=360+int(1.45*k); F_=F(which); S={}
    for _ in range(26):
        t0=complex(k-1+2*rnd.random(),rnd.uniform(-0.25,0.25)); s0=complex(rnd.uniform(-0.9,0.5),rnd.uniform(-0.45,0.45))
        try: r=branch(which,s0,t0,prec,it=40)
        except Exception: r=None
        if r is None: continue
        s,t=r
        if k-1<=t.real<k+1 and abs(t.imag)<0.25 and t.real>0.5: S[(round(t.real,7),round(abs(t.imag),7))]=(s,t)
    return which,k,S
if __name__=="__main__":
    ks=[int(x) for x in sys.argv[1].split(',')]; which=sys.argv[2]
    with Pool(6) as p: res=p.map(job,[(which,k,sd) for k in ks for sd in (1,2,3)],chunksize=1)
    tab={}
    for w,k,S in res: tab.setdefault(k,{}).update(S)
    for k in ks:
        L=sorted(tab[k].values(),key=lambda x:x[1].real)
        print(f"M_{which} Re t in [{k-1},{k+1}): "+"; ".join(f"t*={t.real:.4f}"+("" if abs(t.imag)<1e-8 else f"±{abs(t.imag):.4f}i")+f" (s*={s.real:.3f}{'' if abs(s.imag)<1e-8 else '%+.3fi'%s.imag})" for s,t in L))
