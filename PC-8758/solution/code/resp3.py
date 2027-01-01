#!/usr/bin/env python3
"""slow isotropic term b k^q in ln P_a/P_b (free of alpha, s_n) when the isotropic k^w term (w = 2-2 alpha) is allowed as well: b for several prior widths of the k^w term, with chi2 and the change of the cubic amplitude.
 terms: ln R, k^2, k^4 (prior S4), k^w (prior: column), b k^q, K4 k^w, K4 k^4 (.3), K4^2 k^2w (.3), K6 k^4 (.3), random d_n (16/L)^w (REML).
 usage: resp3.py D q kmax Lmin a:b [a:b ..] [-s4=.05] [-red=dir]"""
import sys,os,numpy as np
ar=[a for a in sys.argv[1:] if a[0]!='-']; op={a.split('=')[0]:a.split('=')[1] for a in sys.argv[1:] if a[0]=='-'}
if '-red' in op: os.environ['REDDIR']=op['-red']
sys.path.insert(0,'./src'); from gls import Data
D=int(ar[0]); q=float(ar[1]); km=float(ar[2]); Lm=int(ar[3]); S4=float(op.get('-s4',.05)); W=2-2*{2:.3869,3:.305,4:.245,5:.2,6:1/6}[D]; ALL=[8,12,16,24,32,48,64,96,128,192,256]; PW=(0,.05,.1,.3,None)
def rows(X,a,b):
    R=[]; bl=[]
    for L in ALL:
        if L<Lm or (a,L) not in X.sets or (b,L) not in X.sets: continue
        ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}; s=[]
        for i in sorted(set(ia)&set(ib)):
            k=2*np.pi*np.sqrt(X.n2[i])/L
            ea,eb=X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]
            if k<=km+1e-9 and np.hypot(ea,eb)<.08: s.append(len(R)); R.append((L,i,k,X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]],ea,eb))
        bl.append((L,s))
    return R,bl
def fit(X,a,b,pw,slow=True,sds=(0,.001,.002,.003,.005,.0075,.01,.015)):
    R,bl=rows(X,a,b); n=len(R); L=np.array([r[0] for r in R],float); io=np.array([r[1] for r in R]); k=np.array([r[2] for r in R]); K4=X.K4[io]; K6=X.K6[io]; y=np.zeros(n); C=np.zeros((n,n))
    y=np.array([r[3] for r in R]); ea=np.array([r[4] for r in R]); eb=np.array([r[5] for r in R])
    for l,t in bl:
        t=np.array(t,int)
        if len(t): c=X.rho[np.ix_(io[t],io[t])]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; C[np.ix_(t,t)]=c*(np.outer(ea[t],ea[t])+np.outer(eb[t],eb[t]))
    T=[(np.ones(n),0),(k**2,0),(k**4,S4),(K4*k**W,0),(K4*k**4,.3),(K4**2*k**(2*W),.3),(K6*k**4,.3)]
    if pw is None or pw>0: T.append((k**W,pw or 0))
    if slow: T.append((k**q,0))
    Q=np.array([t for t,_ in T]).T; g=np.array([1/p**2 if p else 0 for _,p in T]); h=(16/L)**W; Dn=np.equal.outer(io,io)*np.outer(h,h); best=None
    for sd in sds:
        V=C+sd**2*Dn; Vi=np.linalg.inv(V); M=Q.T@Vi@Q+np.diag(g); Mi=np.linalg.inv(M); c=Mi@(Q.T@Vi@y); r=y-Q@c; c2=r@Vi@r+(c**2*g).sum(); re=c2+np.linalg.slogdet(V)[1]+np.linalg.slogdet(M)[1]
        if best is None or re<best[0]: best=(re,c2,c,np.sqrt(np.diag(Mi)),sd,n-int((g==0).sum()))
    return best
if __name__=='__main__':
    print(f'd={D}, slow term k^{q}, k <= {km}, L >= {Lm}, prior of k^4 {S4}'); print('| models | points | ln R | change of the cubic amplitude | b without k^w term; chi^2 without -> with b | '+' | '.join('b, k^w prior '+(str(p) if p else 'free') for p in PW[1:])+' | k^w amplitude (free) |\n|'+'---|'*(5+len(PW)))
    for pr in ar[4:]:
        a,b=pr.split(':'); X=Data(D,[a,b],ALL); f=lambda o,i: f'{o[2][i]:+.3f}({o[3][i]:.3f})'; o0=fit(X,a,b,0,False); o=[fit(X,a,b,p) for p in PW]
        print(f'| {a} / {b} | {len(rows(X,a,b)[0])} | {o[0][2][0]:+.3f} | {f(o[0],3)} | {f(o[0],-1)}; {o0[1]:.0f} -> {o[0][1]:.0f} / {o0[5]} | '+' | '.join(f(v,-1) for v in o[1:])+f' | {f(o[-1],-2)} |',flush=True)
