"""Branch points of zero functions near D for Re t<=~200, from the definition: N=N_s=0. Real ones (k odd) and first non-real ones; test of (4.8)."""
import sys,math,cmath,random; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
from t07_track import branch,F,derivs,newton,mid,fl
from multiprocessing import Pool
def job(a):
    which,k,j=a; T=k; found=set()
    prec=400+int(1.5*k)
    Lam=math.log(2*T+2)
    out=[]
    rnd=random.Random(k*10+j)
    for trial in range(14):
        im=-math.pi*j/Lam
        s0=complex(rnd.uniform(-0.6,0.5),im*rnd.uniform(0.7,1.2)); t0=k-s0-rnd.uniform(0.2,1.2)/Lam
        if t0.real<0.3: continue
        try: r=branch(which,s0,t0,prec)
        except Exception as e: r=None
        if r is None: continue
        s,t=r
        if abs(t-k)<2.5 and t.real>0.2 and abs(t.imag)<1.2:
            key=(round(t.real,8),round(abs(t.imag),8))
            if key not in found: found.add(key); out.append((s,t))
    return which,k,j,out
if __name__=="__main__":
    ks=[1,2,3,4,5,6,7,8,9,10,11,15,16,21,22,31,32,51,52,101,102,151,152,201,202]
    jobs=[(w,k,j) for w in ('I','II') for k in ks for j in (0,1,2)]
    with Pool(6) as p: res=p.map(job,jobs,chunksize=1)
    tab={}
    for w,k,j,o in res:
        for s,t in o: tab.setdefault(w,{})[(round(t.real,7),round(abs(t.imag),7))]=(s,t)
    for w in tab:
        L=sorted(tab[w].values(),key=lambda x:(x[1].real,abs(x[1].imag)))
        inD=[x for x in L if x[1].real>0.5 and abs(x[1].imag)<0.25]
        print(f"M_{w}: branch points found in D ({len(inD)}):")
        print("   "+"  ".join(f"t={t.real:.5f}{'' if abs(t.imag)<1e-9 else '%+.4fi'%t.imag}(s={s.real:.3f},w={(s+t).real:.3f})" for s,t in inD))
        nr=[x for x in L if abs(x[1].imag)>1e-9 and x[1].real>0.375]
        print("   smallest |Im t*| among non-real ones:",sorted((round(abs(t.imag),4),round(t.real,3)) for s,t in nr)[:6])
