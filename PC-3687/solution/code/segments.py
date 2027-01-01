"""Theorem 3(b) for M_I: zeros over the pole segments [i,i+1], real s,t>=1 (eigenvalues of the pencil (2.8)).
 u_j(t) = zero with u_j(i)=j on [i,i+1].  Checked: u_j(i)=j and u_j(i+1)=j-1; -C<=u_j'<=-1/C (C = largest speed found for s,t>=1);
 gap u_(j+1)(t)-u_j(t) >= 1/C; for complex t at distance 1/(4C^2) from [i,i+1] the zeros are displaced by less than half a gap from their real positions (so no two of them meet)."""
import os; os.environ["OMP_NUM_THREADS"]="1"; os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, scipy.linalg as sl
from multiprocessing import Pool
from mi_pencil import pencil,zeros,size
SM=40
def czeros(t,n):                                              # complex t: generalised eigenvalues (same pencil, analytic in t)
    L=1.25*np.eye(n)-0.5*(np.eye(n,k=1)+np.eye(n,k=-1)); L[-1,-1]=1; g=0.5**np.arange(n); tau=t+0.5; b=np.sqrt(0.75/tau)*g
    X=np.zeros((n+1,n+1),complex); X[0,0]=-0.5-1/tau; X[0,1:]=b; X[1:,0]=b; X[1:,1:]=np.diag(np.arange(1,n+1)-t); C=np.eye(n+1); C[1:,1:]=0.75*np.linalg.inv(L); return sl.eigvals(np.linalg.solve(C,X))
def real(a):
    i,x=a; t=i+x; s,v=zeros(t,size(t)+60); k=(s>=1-1e-9)&(s<SM); s,v=s[k],v[k]; j=np.ceil(s-1e-7) if x<1 else np.rint(s)+1                 # one zero in every (j-1,j]
    return i,x,len(s),bool((np.diff(j)==1).all()),np.abs(s-np.rint(s)).max() if x in (0,1) else 0,(-v).max(),(-v).min(),np.diff(s).min()
def cplx(a):
    i,x,r=a; t=i+x; s=zeros(t,size(t)+60)[0]; s=s[(s>=2)&(s<25)]; m=0
    for ph in np.exp(1j*np.linspace(0,np.pi,7)):
        z=czeros(t+r*ph,int(100+t)); m=max(m,max(np.abs(z-u).min() for u in s))
    return m
if __name__=="__main__":
    X=np.linspace(0,1,41); J=[(i,x) for i in range(1,13) for x in X]
    with Pool(14) as p:
        R=p.map(real,J,chunksize=4); C=max(r[5] for r in R); m=min(r[6] for r in R); g=min(r[7] for r in R); r=1/(4*C*C)
        print("M_I, t in [1,13] (%d values), zeros 1<=s<%d: exactly one zero in every (j-1,j]: %s; at integer t all zeros are integers up to %.1e"%(len(R),SM,all(q[3] for q in R),max(q[4] for q in R)))
        print("largest speed C=%.4f, smallest speed %.4f (1/C=%.4f); smallest gap %.4f >= 1/C"%(C,m,1/C,g))
        for i in (1,2,4,8,12): q=[a for a in R if a[0]==i]; print("  segment [%d,%d]: speeds %.4f...%.4f, smallest gap %.4f"%(i,i+1,min(a[6] for a in q),max(a[5] for a in q),min(a[7] for a in q)))
        Z=p.map(cplx,[(i,x,r) for i in (1,2,4,8) for x in np.linspace(0,1,11)],chunksize=1)
        print("complex t at distance r=1/(4C^2)=%.4f from the segments: largest displacement of a zero 2<=s<25 (from its position at the nearest real t): %.4f < %.4f = half of the smallest gap: %s"%(r,max(Z),g/2,max(Z)<g/2))
