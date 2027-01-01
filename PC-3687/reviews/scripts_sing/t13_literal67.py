"""Does (6.7) = lim_k prod_{n<=k}(s-f_n(t)) A_n B~_n really FAIL where the partial products are not single valued?
 (a) Remark 2's example sin(pi s)-t : branches on the cut plane C\((-inf,-1]u[1,inf)), B~_n = CONSTANTS.
 (b) M_I over a neighbourhood of t*=0 (incl. Re t<0, both sides of the cuts): B~_n=-(1/n)e^{(s+t)/n}; is the limit of N_I/prod finite, non-zero and continuous across the cuts?"""
import math, cmath, time
from multiprocessing import Pool
from trk import *
ctx.prec=160
def exA():
    print("(a) sin(pi s)-t vs prod over |k|<=m of (s-2k-a)(s-2k-1+a)*const, a=arcsin(t)/pi")
    for t in (0.3+0.4j,-1.7+1e-9j,-1.7-1e-9j,2.5+1e-9j,2.5-1e-9j):
        a=cmath.asin(t)/math.pi; s=0.37-0.61j; ex=cmath.sin(math.pi*s)-t; row=[]
        for m in (10,100,1000,10000):
            p=math.pi*(s-a)
            for k in range(1,m+1): p*=(1-((s-a)/(2*k))**2)
            for j in range(1,m+1): p*=(1-((s+a)/(2*j-1))**2)
            row.append(abs(p/ex-1))
        print(f"   t={t}: |partial product/exact-1| for m=10,100,1000,10000:",", ".join(f"{x:.1e}" for x in row))
def fn_path(a):
    """principal branch f_n (horizontal cuts to the left): from t=1 (real) up to 1+i Im t, then horizontally to t"""
    n,t=a
    s,_=solve(N1,acb(n-1) if n>1 else acb(0.01),acb(1.0001))
    s=follow(N1,s,[1.0001+0j,complex(1.0,t.imag),t],maxds=0.12)
    return n,t,c(s)
if __name__=="__main__":
    T=time.time(); exA()
    pts=[-0.4+0.004j,-0.4-0.004j,0.02+0.05j,-0.25+0.9j]
    K=64
    with Pool(6) as p: R=p.map(fn_path,[(n,t) for t in pts for n in range(1,K+1)],chunksize=4)
    F={(n,t):s for n,t,s in R}
    print("(b) M_I, principal branches; zero set complete? N/prod:")
    s=0.3+0.45j
    for t in pts:
        N=c(N1(acb(s.real,s.imag),acb(t.real,t.imag))); row=[]; P=1
        for n in range(1,K+1):
            P*=(s-F[(n,t)])*(-1/n)*cmath.exp((s+t)/n)
            if n in (8,16,32,48,63,64): row.append((n,N/P))
        print(f"   t={t}: N/P_k:",", ".join(f"k={n}: {z:.5f}" for n,z in row))
    # jump factor across the cut on the real axis, t=-0.4, between f_k,f_{k+1}, k even (complex-conjugate pair)
    print("   jump factor (s-f_k)/(s-f_{k+1}) at t=-0.4 (above/below the cut), k even:",", ".join(f"k={k}: {abs((s-F[(k,pts[0])])/(s-F[(k,pts[1])])-1):.4f}" for k in (8,16,32,48,64)))
    print("   f_8,f_9 above the cut:",F[(8,pts[0])],F[(9,pts[0])]," below:",F[(8,pts[1])],F[(9,pts[1])])
    print("time",time.time()-T)
