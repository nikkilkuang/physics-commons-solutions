#!/usr/bin/env python3
"""response of the low modes to a change of the coupling: D_n(L) = ln P_a(n,L) - ln P_b(n,L), a = model with weak evaporation, b = pure model. Free of alpha and s_n.
 (A) table of D_n(L); (B) fit per orbit: D_n(L) = dA + g_n L^(-q) [+ r k^2], common dA and q, g_n free for every orbit; (C) fit in k: D = dA + c k^q + c4 K4 k^w + (i4 k^4) .
 usage: evresp.py D a:b L,.. kmax [nmax2]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data
D=int(sys.argv[1]); a,b=sys.argv[2].split(':'); Ls=[int(v) for v in sys.argv[3].split(',')]; km=float(sys.argv[4]); W=2-2*{2:.388,3:.313,4:.25,5:.2,6:1/6}[D]
X=Data(D,[a,b],Ls); R=[]; bl=[]
for L in Ls:
    if (a,L) not in X.sets or (b,L) not in X.sets: continue
    ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}; s=[]
    for i in sorted(set(ia)&set(ib)):
        k=2*np.pi*np.sqrt(X.n2[i])/L; ea,eb=X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]
        if k<=km+1e-9 and np.hypot(ea,eb)<.2: s.append(len(R)); R.append((X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]],k,X.K4[i],i,ea,eb,L))
    bl.append(s)
n=len(R); y,k,K4=[np.array([r[c] for r in R]) for c in range(3)]; ii=np.array([r[3] for r in R]); ea=np.array([r[4] for r in R]); eb=np.array([r[5] for r in R]); LL=np.array([r[6] for r in R],float); C=np.zeros((n,n))
for s in bl:
    s=np.array(s,int); c=X.rho[np.ix_(ii[s],ii[s])]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; C[np.ix_(s,s)]=c*(np.outer(ea[s],ea[s])+np.outer(eb[s],eb[s]))
sz=sorted(set(LL)); print(f'd={D} {a}/{b} k<={km}'); print('orbit        |n|^2  '+'  '.join(f'L={int(L):<3d}          ' for L in sz))
for o in sorted(set(ii),key=lambda i:X.n2[i]):
    t=[]
    for L in sz:
        j=np.where((ii==o)&(LL==L))[0]; t.append(f'{y[j[0]]:+.4f}({np.hypot(ea[j[0]],eb[j[0]]):.4f})' if len(j) else ' '*15)
    print(f"{''.join(map(str,X.orbs[o])):12s} {int(X.n2[o]):4d}   "+'  '.join(t))
def gls(A,yy,Ci,pr=None):
    F=A.T@Ci@A+(np.diag([1/p**2 if p else 0 for p in pr]) if pr is not None else 0); V=np.linalg.inv(F); p=V@(A.T@Ci@yy); r=yy-A@p; c=r@Ci@r+(sum((v/q)**2 for v,q in zip(p,pr) if q) if pr is not None else 0); return p,np.sqrt(np.diag(V)),c
def scan(name,build,Ci,idx,nflat,qs=np.arange(.1,4.01,.05)):
    res=[]
    for q in qs: A,pr=build(q); p,e,c=gls(A,y[idx],Ci,pr); res.append((c,q,p,e))
    c=np.array([r[0] for r in res]); i=int(c.argmin()); ok=qs[c<c[i]+1]; ok4=qs[c<c[i]+4]; g=lambda v: c[int(abs(qs-v).argmin())]-c[i]
    print(f"{name:44s} n={len(idx)} q={res[i][1]:.2f} [{ok.min():.2f},{ok.max():.2f}] 2sig[{ok4.min():.2f},{ok4.max():.2f}] chi2/ndf={c[i]:.1f}/{len(idx)-nflat-1} dA={res[i][2][0]:+.4f}({res[i][3][0]:.4f})  Dchi2: q=.2:{g(.2):.1f} .4:{g(.4):.1f} 1:{g(1):.1f} 1.6:{g(1.6):.1f} 2:{g(2):.1f}",flush=True); return res[i]
print('\n(B) D_n(L) = dA + g_n L^-q, g_n free')
for Lm in (min(sz),)+tuple(L for L in sz[1:] if len([l for l in sz if l>=L])>=2):
    for ext in ('','k2'):
        cnt={o:sum((ii==o)&(LL>=Lm)) for o in set(ii)}; idx=np.array([j for j in range(n) if LL[j]>=Lm and cnt[ii[j]]>=2]); 
        if len(idx)<6: continue
        os_=sorted(set(ii[idx])); oi=np.array([os_.index(v) for v in ii[idx]]); Ci=np.linalg.inv(C[np.ix_(idx,idx)])
        def build(q):
            G=np.eye(len(os_))[oi]*((16/LL[idx])**q)[:,None]; c=[np.ones(len(idx))]
            if ext: c.append(k[idx]**2)
            return np.hstack([np.array(c).T,G]),None
        if len(idx)-len(os_)-1-(1 if ext else 0)<2: continue
        scan(f'L>={int(Lm)}'+(' + r k^2' if ext else ''),build,Ci,idx,len(os_)+1+(1 if ext else 0))
print('(C) D = dA + c k^q + c4 K4 k^w (+ i4 k^4, prior .05)')
for k2 in [v for v in (.4,.5,.6,.8,1.0,1.2,1.4) if v<=km+1e-9]:
    for Lm in sorted(set([min(sz),16,24])):
        idx=np.where((k<=k2+1e-9)&(LL>=Lm))[0]
        if len(idx)<8: continue
        Ci=np.linalg.inv(C[np.ix_(idx,idx)])
        for ext in ('','i4'):
            def build(q):
                c=[np.ones(len(idx)),k[idx]**q,K4[idx]*k[idx]**W]; pr=[0,0,0]
                if ext: c.append(k[idx]**4); pr.append(.05)
                return np.array(c).T,pr
            r=scan(f'k<={k2} L>={int(Lm)}'+(' +k^4' if ext else ''),build,Ci,idx,3); 
