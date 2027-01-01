#!/usr/bin/env python3
"""amplitude of an additional isotropic term c k^q in ln P_a/P_b (free of alpha and s_n) for several windows and prior widths of the k^4 term. Base terms as in resptab.py: ln R, k^2, cubic k^w, cubic k^4 (prior .3), k^4 (prior given), random mode term (width from the restricted likelihood of the fit without c k^q).
 every cell: c (error); chi2 without -> with the term / degrees of freedom without.
 usage: respwin.py D L,.. q kmax,.. i4prior,.. a:b [a:b ..]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data
def resp(D,a,b,Ls,km,s4,q,X=None):
    W=2-2*{2:.388,3:.313,4:.25,5:.2,6:1/6}[D]; X=X or Data(D,[a,b],Ls); R=[]; bl=[]
    for L in Ls:
        if (a,L) not in X.sets or (b,L) not in X.sets: continue
        ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}; s=[]
        for i in sorted(set(ia)&set(ib)):
            k=2*np.pi*np.sqrt(X.n2[i])/L; ea,eb=X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]
            if k<=km+1e-9 and X.n2[i]<=X.nlim(km) and np.hypot(ea,eb)<.08: s.append(len(R)); R.append((X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]],k,X.K4[i],i,ea,eb,L))
        bl.append(s)
    n=len(R)
    if n<8: return None
    y,k,K=[np.array([r[c] for r in R]) for c in range(3)]; ii=np.array([r[3] for r in R]); ea=np.array([r[4] for r in R]); eb=np.array([r[5] for r in R]); C=np.zeros((n,n))
    for s in bl:
        s=np.array(s,int)
        if len(s): c=X.rho[np.ix_(ii[s],ii[s])]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; C[np.ix_(s,s)]=c*(np.outer(ea[s],ea[s])+np.outer(eb[s],eb[s]))
    C+=s4**2*np.outer(k**4,k**4)+.3**2*np.outer(K*k**4,K*k**4); u=(16/np.array([r[6] for r in R],float))**W; same=np.equal.outer(ii,ii)*np.outer(u,u); best=None; A0=np.array([np.ones(n),K*k**W,k**2]).T
    for sd in (0,.003,.005,.0075,.01,.015,.02,.03,.04):
        V=C+sd**2*same; Vi=np.linalg.inv(V); F=A0.T@Vi@A0; p=np.linalg.solve(F,A0.T@(Vi@y)); r=y-A0@p; l=r@Vi@r+np.linalg.slogdet(V)[1]+np.linalg.slogdet(F)[1]
        if best is None or l<best[0]: best=(l,sd,Vi,r@Vi@r,p)
    Vi=best[2]; A=np.c_[A0,k**q]; V=np.linalg.inv(A.T@Vi@A); p=V@(A.T@(Vi@y)); r=y-A@p; return p[3],V[3,3]**.5,best[3],r@Vi@r,n-3,best[4][0],best[1]
if __name__=='__main__':
    D=int(sys.argv[1]); Ls=[int(v) for v in sys.argv[2].split(',')]; q=float(sys.argv[3]); KM=[float(v) for v in sys.argv[4].split(',')]; S4=[float(v) for v in sys.argv[5].split(',')]
    print(f'| models (d={D}, term k^{q:g}) | prior width of k^4 | '+' | '.join(f'k <= {k:g}' for k in KM)+' |'); print('|---|---|'+'---|'*len(KM))
    for a in sys.argv[6:]:
        m,n=a.split(':'); X=Data(D,[m,n],Ls)
        for s4 in S4:
            c=[]
            for km in KM: r=resp(D,m,n,Ls,km,s4,q,X); c.append('-' if r is None else f'{r[0]:+.3f}({r[1]:.3f}); {r[2]:.0f} -> {r[3]:.0f} / {r[4]}')
            print(f'| {m} / {n} | {s4:g} | '+' | '.join(c)+' |',flush=True)
