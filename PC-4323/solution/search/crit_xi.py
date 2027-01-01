"""Critical points of mu_{(m,n),j}(a) on the electric family (a in [0.12,1], ab=1): candidate bifurcation points (a*,xi_c) for horizons without U(1)^2.
Swap symmetry: (m,n,a) -> (n,m,1/a), so all (m,n) with a<=1 cover everything."""
import os
for v in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'): os.environ[v]='1'
import numpy as np, sys, time
from multiprocessing import Pool
from beltrami_electric import spec
A=np.exp(np.linspace(0,np.log(0.12),70))
def sel(m,n,a,hi=1.9):
    e1=spec(m,n,a,44); e2=spec(m,n,a,56); f=lambda e:e[(e>0.05)&(e<hi)]
    e1,e2=f(e1),f(e2); return np.array([v for v in e2 if len(e1) and min(abs(e1-v))<1e-5])
def job(t):
    m,n=t; J=6; M=np.full((len(A),J),np.nan)
    for i,a in enumerate(A):
        v=sel(m,n,a)[:J]; M[i,:len(v)]=v
    out=[]
    for j in range(J):
        y=M[:,j]
        for i in range(1,len(A)-1):
            if np.isfinite(y[i-1:i+2]).all() and (y[i]-y[i-1])*(y[i+1]-y[i])<0 and abs(y[i+1]-y[i-1])<0.1:
                # parabolic fit in log a
                X=np.log(A[i-1:i+2]); c=np.polyfit(X-X[1],y[i-1:i+2],2); xs=-c[1]/(2*c[0]); out.append((m,n,j,np.exp(X[1]+xs),np.polyval(c,xs),'min' if c[0]>0 else 'max'))
    return t,M,out
if __name__=='__main__':
    t0=time.time(); T=[(m,n) for m in range(0,7) for n in range(-9,10) if not (m==0 and n<=0)]
    with Pool(min(12,os.cpu_count() or 1)) as p: R=p.map(job,T,chunksize=1)
    pass
    O=sorted([o for r in R for o in r[2]],key=lambda o:o[4])
    for o in O: print('(%d,%d) j=%d a*=%.4f xi_c=%.5f %s'%o)
    print('time %.1f'%(time.time()-t0))
