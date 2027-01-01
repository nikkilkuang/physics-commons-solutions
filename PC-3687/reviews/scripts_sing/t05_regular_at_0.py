"""At t*=0 (and at t*=0.7i) each single determination f_n is regular: simple zeros of N_I(.,t*); radius of holomorphy of f_n about t* measured by Cauchy test (single-valuedness on circles)"""
import math, cmath, time
from multiprocessing import Pool
from trk import *
ctx.prec=160
def job(a):
    ts,n=a
    # start at t=1.001 real, zero w~n, go straight to ts
    s,_=solve(N1,acb(n-1),acb(1.001)); s=follow(N1,s,[1.001+0j,complex(1.0,ts.imag),ts])
    s0=s; L=math.log(n+.5)
    # single-valued on circle radius rr -> regular inside (if all smaller circles too)
    good=0
    for fac in (0.3,0.6,0.9,1.1,1.4,1.8):
        rr=fac/L
        circ=[ts,ts+rr]+[ts+rr*cmath.exp(2j*math.pi*j/16) for j in range(1,17)]+[ts]
        try: s1=follow(N1,s0,circ)
        except AssertionError: break
        if abs(c(s1)-c(s0))<1e-9: good=fac
        else: break
    d=c(-(N1(s0,A_(ts)+acb(2)**-40)-N1(s0,A_(ts)))/(N1(s0+acb(2)**-40,A_(ts))-N1(s0,A_(ts))))
    return ts,n,c(s0)+ts,good/L,good,d
if __name__=="__main__":
    T=time.time()
    with Pool(6) as p:
        for ts,n,w,rr,g,d in p.imap(job,[(ts,n) for ts in (0j,0.7j) for n in (5,10,11,20,21,50,51,150)]):
            print(f"t*={ts}: f_{n}: w(t*)-n={w-n:.4f}, f_n'(t*)={d:.4f}; f_n single valued on circle |t-t*|={rr:.4f} (={g}/log n)")
    print("time",time.time()-T)
