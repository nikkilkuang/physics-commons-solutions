"""Table row 'NR': [GJ, Def.4] concerns only the zeros of \tilde S_i (S_i = zeros sitting on the s-poles at t=m_i^2, minus the smallest one).
 (a) follow every zero of \tilde S_i, i=1..8 (f(i)=j, j=2..14), from t=i to t=i+1 along the real axis: does it stay real and simple, and where does it end?
 (b) find the real recombination points (s,t) of real zeros for real t in [0.5,12] : s-value there."""
import math, time
from multiprocessing import Pool
from trk import *
ctx.prec=220
def F(kind): return N1 if kind==1 else N2
def track(a):
    kind,i,j=a; f=F(kind)
    # at t=i exactly N(j,i)=0 : start slightly right of t=i
    tt=i+1e-6; s,_=solve(f,acb(j)-acb(1e-6),complex(tt,0)); 
    rec=[]; s1=follow(f,s,[complex(tt,0),complex(i+1-1e-6,0)],maxds=0.05,record=rec)
    maxim=max(abs(z.imag) for _,z in rec); mins=min(z.real for _,z in rec)
    return kind,i,j,c(s1).real,maxim,mins
def realcrit(a):
    kind,s0,t0=a
    try: r=crit(F(kind),acb(s0),complex(t0,0),it=25)
    except Exception: return None
    if r is None: return None
    s,t=c(r[0]),c(r[1])
    if abs(s.imag)+abs(t.imag)<1e-9 and 0.5<=t.real<=12 and -40<s.real<40: return kind,round(s.real,6),round(t.real,6)
if __name__=="__main__":
    T=time.time()
    with Pool(6) as p:
        R=p.map(track,[(k,i,j) for k in (1,2) for i in range(1,9) for j in range(2,15)],chunksize=4)
        for k in (1,2):
            r=[x for x in R if x[0]==k]
            print(f"M_{'I' if k==1 else 'II'}: zeros of S~_i, i=1..8, j=2..14: max|Im s| along the way={max(x[4] for x in r):.1e}; end point minus (j-1): max {max(abs(x[3]-(x[2]-1)) for x in r):.1e}; smallest s reached {min(x[5] for x in r):.4f}")
        jobs=[(k,s0,t0) for k in (1,2) for t0 in [0.6+0.25*q for q in range(46)] for s0 in (-6.2,-4.3,-2.6,-1.4,-0.7,-0.3,0.2,0.6,1.3,2.2,3.4)]
        S=sorted(set(x for x in p.map(realcrit,jobs,chunksize=16) if x),key=lambda z:(z[0],z[2]))
        for k in (1,2): print(f"M_{'I' if k==1 else 'II'} real recombination points (s,t), 0.5<=t<=12:",[(x[1],x[2]) for x in S if x[0]==k])
    print("time",time.time()-T)
