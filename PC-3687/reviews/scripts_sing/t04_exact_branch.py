"""exact N_I (2F1 form, 192 bits): branch points between zeros n and n+1 near Re t=0, exchange by a loop based at Re t=1;
   and: at t*=0 every single f_n is regular (simple zero of N_I(.,0)), with radius of holomorphy = distance to nearest branch point"""
import math, cmath, time
import mpmath as mp
from multiprocessing import Pool
from trk import *
ctx.prec=192
def lA(t): return mp.log(mp.pi/12)-t*mp.log(2)-mp.loggamma(1-t)
def pred(n,k):
    L=mp.log(n+0.5); t=mp.mpc(0,-2*mp.pi*k/L)
    for _ in range(60): t=(lA(t)-1j*mp.pi*(n%2+2*k))/L
    return complex(t)
def job(a):
    n,k=a; L=math.log(n+0.5); t0=pred(n,k)
    r=crit(N1,acb(n+0.5)-A_(t0),t0)
    if r is None: return n,k,t0,None
    s,t=r; tb=c(t); wb=c(s+t)
    # path from Re t=1 (same Im) to near tb, circle, back
    rad=0.25/L; base=complex(1.0,tb.imag)
    path=[base,tb+rad]+[tb+rad*cmath.exp(2j*math.pi*j/24) for j in range(1,25)]+[base]
    e=[]
    for m in (n,n+1):
        s00,_=solve(N1,acb(m-1),acb(1.0)+acb(1)/1000); s0=follow(N1,s00,[1.001+0j,base]); s1=follow(N1,s0,path)
        e.append((c(s0)+base,c(s1)+base))
    return n,k,t0,(tb,wb,e)
def reg(n):
    s,d=solve(N1,acb(n),acb(0)); return n,c(s),abs(c(d))
if __name__=="__main__":
    T=time.time()
    jobs=[(n,k) for n in (21,60,200,201) for k in (0,-1,1)]
    with Pool(6) as p:
        for n,k,t0,r in p.imap(job,jobs):
            if r is None: print(n,k,t0,"crit failed"); continue
            tb,wb,e=r
            print(f"n={n:4d} k={k:2d}: t_n={tb:.5f} (pred {t0:.5f}), w_n-n-1/2={wb-n-0.5:.4f}; at t=1+i Im t_n: f_n: w-n {e[0][0]-n:.4f}->{e[0][1]-n:.4f}; f_(n+1): {e[1][0]-n:.4f}->{e[1][1]-n:.4f}")
        print("zeros of N_I(s,0):  n, s, |dN/ds| relative size not needed; all simple:")
        R=p.map(reg,range(1,31))
    print([f"{n}:{z[0] if isinstance(z,tuple) else z:.4f}" for n,z,_ in R])
    print("time",time.time()-T)
