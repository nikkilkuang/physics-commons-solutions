"""regression: every zero returned by Exact.window must be a zero of the full dense matrix; argument-principle count must agree"""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import sys, numpy as np
from exact import *
def dense(X,k):
    X.setk(k); n=X.n; V=np.zeros((X.dim,X.M+1,X.L+1,n),complex)
    for i,(v,m,l) in enumerate(X.free): V[v,m,l,i]=1
    Y=X.apply(V); idx=tuple(np.array(X.free).T); return Y[idx]
irr=sys.argv[1]; k=float(sys.argv[2]); L=int(np.ceil(k+4.5*k**(1/3)+4)); M=int(np.ceil(k/6+3*k**(1/3)+3)); X=Exact(6.0,irr,L,M); C=0.7
z=np.concatenate([X.window(k+0.25+0.5*j-0.35j,0.25,C,4.2) for j in range(2)])
bad=[np.abs(np.linalg.eigvals(dense(X,x))-1).min() for x in z]
def sd(k): return np.linalg.slogdet(np.eye(X.n)-dense(X,k))[0]
a,b=k,k+1.0; path=[complex(x,-C) for x in np.linspace(a,b,26)]+[complex(b,y) for y in np.linspace(-C,0.1,14)][1:]+[complex(x,0.1) for x in np.linspace(b,a,12)][1:]+[complex(a,y) for y in np.linspace(0.1,-C,14)][1:]
s=[sd(p) for p in path]
# refine every segment whose phase step exceeds 0.8 rad (a zero close to the contour turns the phase by almost pi within a short distance)
for _ in range(14):
    ph=np.angle(np.array(s[1:])/np.array(s[:-1])); w=np.where(np.abs(ph)>0.8)[0]
    if len(w)==0: break
    for i in w[::-1]: q=(path[i]+path[i+1])/2; path.insert(i+1,q); s.insert(i+1,sd(q))
ph=np.angle(np.array(s[1:])/np.array(s[:-1]))
print(irr,k,"n",X.n,"zeros",len(z),"max |mu-1| in the full matrix %.1e"%(max(bad) if bad else 0),"argument principle %.4f (max step %.2f, %d points)"%(ph.sum()/2/np.pi,np.abs(ph).max(),len(path)),np.round(z,5))
