"""(1) argument principle: number of zeros of N_I(.,0) in |s|<R equals the number of simple zeros near 1..[R] (so EVERY germ over t*=0 is holomorphic at t*=0)
   (2) N_I/P_k on both sides of the cut at t=-0.4 for k up to 260 (literal (6.7), B~_n=-(1/n)e^{(s+t)/n})"""
import math, cmath, time
from multiprocessing import Pool
from trk import *
from t13_literal67 import fn_path
def wind(R):
    ctx.prec=200+int(8*R); M=int(80*R); prev=None; tot=0.0; mxs=0
    for j in range(M+1):
        z=R*cmath.exp(2j*math.pi*j/M); v=N1(acb(z.real,z.imag),acb(0)); a=float(v.arg().mid())
        if prev is not None:
            d=(a-prev+math.pi)%(2*math.pi)-math.pi; tot+=d; mxs=max(mxs,abs(d))
        prev=a
    return R,tot/2/math.pi,mxs
if __name__=="__main__":
    T=time.time()
    with Pool(6) as p:
        print("zeros of N_I(s,0) in |s|<R:",[(R,round(x,6),f"max arg step {m:.2f}") for R,x,m in p.map(wind,(5.5,10.5,20.5,35.5))])
        ctx.prec=160; K=260; pts=[-0.4+0.004j,-0.4-0.004j]
        R=p.map(fn_path,[(n,t) for t in pts for n in range(1,K+1)],chunksize=5)
    F={(n,t):s for n,t,s in R}; s=0.3+0.45j; out={}
    for t in pts:
        N=c(N1(acb(s.real,s.imag),acb(t.real,t.imag))); P=1
        for n in range(1,K+1):
            P*=(s-F[(n,t)])*(-1/n)*cmath.exp((s+t)/n); out[(n,t)]=N/P
    for k in (32,64,128,200,260):
        a=(out[(k,pts[0])]+out[(k-1,pts[0])])/2; b=(out[(k,pts[1])]+out[(k-1,pts[1])])/2
        print(f"k={k}: N/P_k above {out[(k,pts[0])]:.5f} below {out[(k,pts[1])]:.5f} |ratio-1|={abs(out[(k,pts[0])]/out[(k,pts[1])]-1):.4f};  means of k,k-1: {a:.5f} {b:.5f}")
    print("time",time.time()-T)
