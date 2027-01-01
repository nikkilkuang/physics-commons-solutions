#!/usr/bin/env python3
"""isotropic part of the log ratio of two models, binned in k (cubic part K4 k^w fitted and removed). usage: ratbin.py D a b kmax L,.. nbins"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data
D,a,b,km=int(sys.argv[1]),sys.argv[2],sys.argv[3],float(sys.argv[4]); Ls=[int(v) for v in sys.argv[5].split(',')]; nb=int(sys.argv[6]); X=Data(D,[a,b],Ls); W=2-2*{2:.388,3:.313,4:.25,5:.2,6:1/6}[D]; R=[]
for L in Ls:
    ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}
    for i in sorted(set(ia)&set(ib)):
        k=2*np.pi*np.sqrt(X.n2[i])/L; ea,eb=X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]
        if k<=km+1e-9: R.append((X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]],k,X.K4[i],i,ea,eb,L))
n=len(R); y,k,K=[np.array([r[c] for r in R]) for c in (0,1,2)]; ii=np.array([r[3] for r in R]); ea=np.array([r[4] for r in R]); eb=np.array([r[5] for r in R]); LL=np.array([r[6] for r in R]); C=np.zeros((n,n))
for L in Ls:
    s=np.where(LL==L)[0]; c=X.rho[np.ix_(ii[s],ii[s])]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; C[np.ix_(s,s)]=c*(np.outer(ea[s],ea[s])+np.outer(eb[s],eb[s]))
Ci=np.linalg.inv(C); ed=np.quantile(k,np.linspace(0,1,nb+1)); ed[-1]+=1e-6; bi=np.clip(np.searchsorted(ed,k,side='right')-1,0,nb-1); A=np.zeros((n,nb+2)); A[np.arange(n),bi]=1; A[:,nb]=K*k**W; A[:,nb+1]=K*k**4; V=np.linalg.inv(A.T@Ci@A); p=V@(A.T@Ci@y); r=y-A@p
print(f'chi2/ndf={r@Ci@r:.1f}/{n-nb-2}  j={p[nb]:+.4f}({np.sqrt(V[nb,nb]):.4f}) j4={p[nb+1]:+.4f}({np.sqrt(V[nb+1,nb+1]):.4f})')
for q in range(nb):
    s=bi==q; print(f'  k={k[s].mean():.3f} ({k[s].min():.3f}-{k[s].max():.3f}) n={s.sum()} L={sorted(set(LL[s]))}  ln ratio={p[q]:+.5f}({np.sqrt(V[q,q]):.5f})')
