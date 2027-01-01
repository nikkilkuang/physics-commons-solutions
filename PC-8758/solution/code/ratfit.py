#!/usr/bin/env python3
"""general fit of ln P_a/P_b (free of alpha and s_n) with chosen terms, full covariance. terms as in gls.py (i2, i4~.05, iw, cw, c4~.3, q, h, i1 ...), plus e<sd>: random n-dependent difference dn (16/L)^w of width sd.
 usage: ratfit.py D a:b kmax L,.. term,term,... [w] [-v]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data
D=int(sys.argv[1]); a,b=sys.argv[2].split(':'); km=float(sys.argv[3]); Ls=[int(v) for v in sys.argv[4].split(',')]; terms=[t for t in sys.argv[5].split(',') if t]; W=float(sys.argv[6]) if len(sys.argv)>6 and sys.argv[6][0]!='-' else 2-2*{2:.388,3:.313,4:.25,5:.2,6:1/6}[D]
X=Data(D,[a,b],Ls); R=[]; bl=[]
for L in Ls:
    if (a,L) not in X.sets or (b,L) not in X.sets: continue
    ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}; s=[]
    for i in sorted(set(ia)&set(ib)):
        k=2*np.pi*np.sqrt(X.n2[i])/L; ea,eb=X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]
        if k<=km+1e-9 and np.hypot(ea,eb)<.08: s.append(len(R)); R.append((X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]],k,X.K4[i],X.K6[i],i,ea,eb,L))
    bl.append(s)
n=len(R); y,k,K,K6=[np.array([r[c] for r in R]) for c in range(4)]; ii=np.array([r[4] for r in R]); ea=np.array([r[5] for r in R]); eb=np.array([r[6] for r in R]); LL=np.array([r[7] for r in R],float); C=np.zeros((n,n))
for s in bl:
    s=np.array(s,int); c=X.rho[np.ix_(ii[s],ii[s])]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; C[np.ix_(s,s)]=c*(np.outer(ea[s],ea[s])+np.outer(eb[s],eb[s]))
C0=C.copy(); cols=[np.ones(n)]; nm=['lnR']; pr=[0.]
def basis(t): return {'iw':lambda:k**W,'cw':lambda:K*k**W,'q':lambda:K**2*k**(2*W),'h':lambda:K6*k**4}[t]() if t in ('iw','cw','q','h') else (k**float(t[1:]) if t[0]=='i' else K*k**float(t[1:]))
for t in terms:
    if t[0]=='e': sd=float(t[1:]); u=(16/LL)**W; C+=sd**2*np.equal.outer(ii,ii)*np.outer(u,u); continue
    t_,p=(t.split('~')+['0'])[:2]; cols.append(basis(t_)); nm.append(t_); pr.append(float(p))
A=np.array(cols).T; Ci=np.linalg.inv(C); G=np.diag([1/p**2 if p>0 else 0. for p in pr]); V=np.linalg.inv(A.T@Ci@A+G); p=V@(A.T@Ci@y); r=y-A@p; c2=r@Ci@r+(p**2*np.diag(G)).sum(); print(f"{a}/{b} k<={km} L={sys.argv[4]} n={n} chi2/ndf={c2:.1f}/{n-sum(q==0 for q in pr)}  -2lnREML={c2+np.linalg.slogdet(C)[1]+np.linalg.slogdet(V)[1]*-1:.1f}  "+' '.join(f'{m}={v:+.4f}({e:.4f})' for m,v,e in zip(nm,p,np.sqrt(np.diag(V)))))
if '-v' in sys.argv:
    e=np.sqrt(np.diag(C0)); o=np.argsort(-abs(r/e))[:25]
    for i in o: print(f"   L={int(LL[i])} {''.join(map(str,X.orbs[ii[i]]))} k={k[i]:.3f} K4={K[i]:+.3f} K6={K6[i]:+.3f} res={r[i]:+.4f} ({r[i]/e[i]:+.1f})")
    for L in sorted(set(LL)): s=LL==L; print(f"   L={int(L)}: diag chi2 {((r/e)[s]**2).sum():.1f}/{s.sum()}, mean residual/err by K4<0 / >0: {(r/e)[s&(K<0)].mean():+.2f} {(r/e)[s&(K>0)].mean():+.2f}")
