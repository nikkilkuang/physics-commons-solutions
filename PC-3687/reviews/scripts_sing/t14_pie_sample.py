"""PIE sanity sample on D={Re t>1/2,|Im t|<1/4} for M_I, M_II and the referee's variant M_III: |f'|*min(1,distance in s to the nearest other zero)"""
import math, cmath, time, random, sys
from multiprocessing import Pool
from trk import *
ctx.prec=170
def N3(s,t):
    s,t=A_(s),A_(t)
    return (s+HALF)*(t+HALF)*N1(s,t)+DEL*(1-s).rgamma()*(1-t).rgamma()
FF={1:N1,2:N2,3:N3}
def zeros(F,t,starts):
    Z=[]
    for s0 in starts:
        try: s,d=solve(F,acb(s0.real,s0.imag),t,it=14,tol=1e-14)
        except Exception: continue
        if s is None: continue
        z=c(s)
        if not (abs(z.real)<200 and abs(z.imag)<60): continue
        if all(abs(z-y[0])>1e-7 for y in Z): Z.append((z,s))
    return Z
def job(a):
    kind,t=a; F=FF[kind]; T=t.real
    random.seed(int(1000*T)+kind)
    st=[complex(x,y) for x in [-1.05*T-1+q*0.9 for q in range(int((1.05*T+4)/0.9)+1)] for y in (-0.05,0.35,-0.35,1.0,-1.0)]
    # ring where complex zeros live: |s|~T
    st+=[complex(-T*0.5+0.62*T*math.cos(th),0.62*T*math.sin(th)) for th in [2*math.pi*q/60 for q in range(60)]]
    st+=[complex(-T+1.1*T*math.cos(th),1.1*T*math.sin(th)) for th in [2*math.pi*q/60 for q in range(60)]]
    Z=zeros(F,t,st); h=acb(2)**-50; best=(0,None); mx=0
    zs=[z for z,_ in Z]
    for z,s in Z:
        n0=F(s,t); fs=F(s+h,t)-n0; ft=F(s,A_(t)+h)-n0
        d=abs(c(mid(ft)/mid(fs))); near=min([1.0]+[abs(z-y) for y in zs if y!=z]); mx=max(mx,d)
        if d*near>best[0]: best=(d*near,z)
    return kind,t,len(Z),best,mx
if __name__=="__main__":
    T0=time.time(); random.seed(3); jobs=[]
    for kind in (1,2,3):
        for T in (0.6,1.3,2.5,5.1,9.05,14.4,20.95,30.02,40.5):
            for im in (0.0,0.2): jobs.append((kind,complex(T,im)))
    tot={1:0,2:0,3:0}; W={1:(0,None),2:(0,None),3:(0,None)}
    with Pool(6) as p:
        for k,t,n,b,mx in p.imap_unordered(job,jobs):
            tot[k]+=n
            if b[0]>W[k][0]: W[k]=(b[0],(t,b[1]))
    for k in (1,2,3): print(f"M_{'I'*k}: zeros examined {tot[k]}, max |f'|*min(1,gap)={W[k][0]:.3f} at (t,s)={W[k][1]}")
    print("time",time.time()-T0)
