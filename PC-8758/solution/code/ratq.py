#!/usr/bin/env python3
"""exponent of the leading isotropic correction from model ratios (free of alpha and of the finite-size functions s_n):
 ln P_a(n,L)/P_b(n,L) = ln R + c k^q + j K4 k^w + i4 k^4 (prior .05) + j4 K4 k^4 (prior .3) ; w = 2-2/d; full covariance between modes; random mode-dependent term d_n (16/L)^w (difference of the finite-size functions), width by maximum likelihood. q scanned.
 usage: ratq.py D kmax L,.. a:b [a:b ..]     output: -2 ln(likelihood) relative to the best q, best q with Delta = 1 interval, amplitude"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data
D=int(sys.argv[1]); km=float(sys.argv[2]); Ls=[int(v) for v in sys.argv[3].split(',')]; PR=[a.split(':') for a in sys.argv[4:]]; W=2-2*{2:.388,3:.313,4:.25,5:.2,6:1/6}[D]; qs=np.concatenate([np.arange(.25,4.01,.25)])
print('| pair | points | '+' | '.join(f'q={q:.2f}' for q in qs)+' | best q (Dchi2=1) | c at k=0.5 | chi2/ndf |'); print('|---'*(len(qs)+5)+'|')
def rows(X,a,b):
    R=[]; blocks=[]
    for L in Ls:
        if (a,L) not in X.sets or (b,L) not in X.sets: continue
        ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}; s=[]
        for i in sorted(set(ia)&set(ib)):
            k=2*np.pi*np.sqrt(X.n2[i])/L; ea,eb=X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]
            if k<=km+1e-9 and X.n2[i]<=X.nlim(km) and np.hypot(ea,eb)<.05: s.append(len(R)); R.append((X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]],k,X.K4[i],i,ea,eb,L))
        blocks.append(s)
    return R,blocks
for a,b in PR:
    X=Data(D,[a,b],Ls); R,bl=rows(X,a,b); n=len(R)
    if n<10: continue
    y=np.array([r[0] for r in R]); k=np.array([r[1] for r in R]); K=np.array([r[2] for r in R]); ii=np.array([r[3] for r in R]); ea=np.array([r[4] for r in R]); eb=np.array([r[5] for r in R]); C=np.zeros((n,n))
    for s in bl:
        s=np.array(s,int)
        if len(s)==0: continue
        c=X.rho[np.ix_(ii[s],ii[s])]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; C[np.ix_(s,s)]=c*(np.outer(ea[s],ea[s])+np.outer(eb[s],eb[s]))
    C+=.05**2*np.outer(k**4,k**4)+.3**2*np.outer(K*k**4,K*k**4); u=(16/np.array([r[6] for r in R],float))**W; same=np.equal.outer(ii,ii)*np.outer(u,u); VS=[]
    for sd in (0,.003,.005,.0075,.01,.015,.02,.03,.04): V0=C+sd**2*same; VS.append((sd,np.linalg.inv(V0),np.linalg.slogdet(V0)[1]))
    def f(q): # maximum likelihood over the width sd of the random mode term
        A=np.array([np.ones(n),(k/.5)**q,K*k**W]).T; best=None
        for sd,Ci,ld in VS:
            V=np.linalg.inv(A.T@Ci@A); p=V@(A.T@Ci@y); r=y-A@p; c=r@Ci@r
            if best is None or c+ld<best[0]: best=(c+ld,p,np.sqrt(np.diag(V)),c,sd)
        return best
    fq=np.arange(.1,4.51,.05); c2=np.array([f(q)[0] for q in fq]); i=int(c2.argmin()); ok=fq[c2<c2[i]+1]; l,p,e,c,sd=f(fq[i])
    print(f'| {a}/{b} | {n} | '+' | '.join(f'{f(q)[0]-c2[i]:.1f}' for q in qs)+f' | {fq[i]:.2f} ({ok.min():.2f}..{ok.max():.2f}) | {p[1]:+.4f}({e[1]:.4f}) | {c:.0f}/{n-4}, sd {sd:g} |',flush=True)
