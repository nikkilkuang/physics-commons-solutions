#!/usr/bin/env python3
"""table: does the k dependence of ln P_a/P_b (free of alpha and of the finite-size functions s_n) need an isotropic term slower than k^2 ?
 base fit: ln R + i2 k^2 + i4 k^4 (prior .05) + cw K4 k^w + c4 K4 k^4 (prior .3), w=2-2 alpha, plus a random mode-dependent term d_n (16/L)^w (difference of the finite-size functions of the two models) of width sd,
 sd from the restricted likelihood of the base fit; then one more term c k^q, free, for several q. full covariance between the modes.
 usage: resptab.py D L,.. kmax,.. a:b [a:b ..] [--q=.4,1,1.4,1.6,3]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data
arg=[a for a in sys.argv[1:] if not a.startswith('--')]; D=int(arg[0]); Ls=[int(v) for v in arg[1].split(',')]; KM=[float(v) for v in arg[2].split(',')]; PR=[a.split(':') for a in arg[3:]]
QS=[float(v) for v in ([a[4:] for a in sys.argv if a.startswith('--q=')] or ['.4,1,1.4,1.6,3'])[0].split(',')]; W=2-2*{2:.388,3:.313,4:.25,5:.2,6:1/6}[D]
print('| pair | k <= | L | points | sd of d_n | ln R | chi2/ndf without slow term | '+' | '.join(f'+ k^{q:g}: chi2, amplitude' for q in QS)+' | one power instead of k^2: q (Dchi2=1) |'); print('|---'*(len(QS)+8)+'|')
for a,b in PR:
    X=Data(D,[a,b],Ls)
    for km in KM:
        R=[]; bl=[]; used=[]
        for L in Ls:
            if (a,L) not in X.sets or (b,L) not in X.sets: continue
            ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}; s=[]
            for i in sorted(set(ia)&set(ib)):
                k=2*np.pi*np.sqrt(X.n2[i])/L; ea,eb=X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]
                if k<=km+1e-9 and X.n2[i]<=X.nlim(km) and np.hypot(ea,eb)<.08: s.append(len(R)); R.append((X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]],k,X.K4[i],i,ea,eb,L))
            if s: used.append(L)
            bl.append(s)
        n=len(R)
        if n<8: continue
        y,k,K=[np.array([r[c] for r in R]) for c in range(3)]; ii=np.array([r[3] for r in R]); ea=np.array([r[4] for r in R]); eb=np.array([r[5] for r in R]); C=np.zeros((n,n))
        for s in bl:
            s=np.array(s,int)
            if not len(s): continue
            c=X.rho[np.ix_(ii[s],ii[s])]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; C[np.ix_(s,s)]=c*(np.outer(ea[s],ea[s])+np.outer(eb[s],eb[s]))
        C+=.05**2*np.outer(k**4,k**4)+.3**2*np.outer(K*k**4,K*k**4); u=(16/np.array([r[6] for r in R],float))**W; same=np.equal.outer(ii,ii)*np.outer(u,u); best=None
        for sd in (0,.003,.005,.0075,.01,.015,.02,.03):
            V=C+sd**2*same; A=np.array([np.ones(n),K*k**W,k**2]).T; Vi=np.linalg.inv(V); F=A.T@Vi@A; p=np.linalg.solve(F,A.T@(Vi@y)); r=y-A@p; l=r@Vi@r+np.linalg.slogdet(V)[1]+np.linalg.slogdet(F)[1]
            if best is None or l<best[0]: best=(l,sd,Vi)
        sd,Ci=best[1:]
        def fit(cols): A=np.array(cols).T; V=np.linalg.inv(A.T@Ci@A); p=V@(A.T@Ci@y); r=y-A@p; return r@Ci@r,p,np.sqrt(np.diag(V))
        B=[np.ones(n),K*k**W]; c0,p0,e0=fit(B+[k**2]); t=[]
        for q in QS: c,p,e=fit(B+[k**2,k**q]); t.append(f'{c:.1f}, {p[3]:+.3f}({e[3]:.3f})')
        fq=np.arange(.1,4.51,.05); c2=np.array([fit(B+[k**q])[0] for q in fq]); i=int(c2.argmin()); ok=fq[c2<c2[i]+1]
        print(f'| {a}/{b} | {km:g} | {used[0]}-{used[-1]} | {n} | {sd:g} | {p0[0]:+.3f}({e0[0]:.3f}) | {c0:.1f}/{n-3} | '+' | '.join(t)+f' | {fq[i]:.2f} ({ok.min():.2f}..{ok.max():.2f}), chi2 {c2[i]:.1f} |',flush=True)
