#!/usr/bin/env python3
"""how much evidence for a slow term is there in ln P(evaporation)/P(pure) when the fast isotropic terms are not limited by narrow priors? (question of the fourth review, finding B2)
 y = ln R + cubic terms (K4 k^w free, K4 k^4 .3, K4^2 k^2w .3, K6 k^4 .3) + isotropic fast terms + d_n (16/L)^w + [b k^q  or  c ln k]. Maximum likelihood: terms with a prior are part of the covariance, the others are fitted; width of d_n by maximum likelihood.
 sets of fast terms: P: k^w (.1), k^2, k^4 (.05) as in form (a); F: k^w, k^2, k^4 free; G: as F with k^2w (1), k^3 (1), k^4 (1) and k^w, k^2 free.
 output (markdown): chi^2/ndf without slow term, change of -2 ln L with b k^q and b, change with ln k. usage: slowev.py [table file]"""
import sys,numpy as np, scipy.linalg as sl
from scipy.optimize import minimize_scalar
sys.path.insert(0,'./src'); from gls import Data
ALL=[8,12,16,24,32,48,64,96,128,192,256]
def build(D,a,b,km,Lm):
    X=Data(D,[a,b],ALL); R=[]; bl=[]
    for L in ALL:
        if L<Lm or (a,L) not in X.sets or (b,L) not in X.sets: continue
        ia={i:j for j,i in enumerate(X.idx[(a,L)])}; ib={i:j for j,i in enumerate(X.idx[(b,L)])}; s=[]
        for i in sorted(set(ia)&set(ib)):
            k=2*np.pi*np.sqrt(X.n2[i])/L; ea,eb=X.e[(a,L)][ia[i]],X.e[(b,L)][ib[i]]
            if k<=km+1e-9 and np.hypot(ea,eb)<.08: s.append(len(R)); R.append((L,i,k,X.y[(a,L)][ia[i]]-X.y[(b,L)][ib[i]],ea,eb))
        bl.append(np.array(s,int))
    L,io,k,y,ea,eb=(np.array([r[j] for r in R],float) for j in range(6)); io=io.astype(int); C=np.zeros((len(R),)*2)
    for t in bl:
        if len(t): c=X.rho[np.ix_(io[t],io[t])]; ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,.05))@U.T; C[np.ix_(t,t)]=c*(np.outer(ea[t],ea[t])+np.outer(eb[t],eb[t]))
    return dict(L=L,io=io,k=k,y=y,C=C,K4=X.K4[io],K6=X.K6[io],w=2-2*{2:.3869,3:.305,4:.245,5:.2,6:1/6}[D])
def fit(d,fast,slow=None):
    k,K4,K6,w,y=d['k'],d['K4'],d['K6'],d['w'],d['y']; n=len(y); fr=[np.ones(n),K4*k**w]; V0=d['C'].copy()
    for u,s in ((K4*k**4,.3),(K4**2*k**(2*w),.3),(K6*k**4,.3)): V0+=s*s*np.outer(u,u)
    for p,s in fast:
        u=k**(w if p=='w' else 2*w if p=='2w' else p)
        if s: V0+=s*s*np.outer(u,u)
        else: fr.append(u)
    if slow is not None: fr.append(np.log(k) if slow=='ln' else k**slow)
    X=np.array(fr).T; h=(16/d['L'])**w; Dn=np.equal.outer(d['io'],d['io'])*np.outer(h,h)
    def ev(s,full=False):
        c=np.linalg.cholesky(V0+s*s*Dn); Xw=sl.solve_triangular(c,X,lower=True); yw=sl.solve_triangular(c,y,lower=True); N=Xw.T@Xw; b=np.linalg.solve(N,Xw.T@yw); r=yw-Xw@b; v=r@r+2*np.log(np.diag(c)).sum(); return (r@r,b,np.sqrt(np.diag(np.linalg.inv(N))),v) if full else v
    s=minimize_scalar(ev,bounds=(0,.06),method='bounded',options=dict(xatol=1e-4)).x; c2,b,e,v=ev(s,True); return dict(c2=c2,m2=v,b=b,e=e,ndf=n-X.shape[1])
if __name__=='__main__':
    P=[('w',.1),(2,0),(4,.05)]; Fr=[('w',0),(2,0),(4,0)]; G=[('w',0),(2,0),('2w',1.),(3,1.),(4,1.)]
    H='| d | p- | m | window | slow exponent q | narrow priors as in form (a): chi^2/ndf without b, change of -2 ln L with b, b | fast terms free: chi^2/ndf without b, change with b, b | the same with k^3 and k^(4 - 4 alpha) allowed | fast terms free, ln k in place of k^q |\n|---|---|---|---|---|---|---|---|---|'; out=[H]; print(H)
    for D,a,b,pm,m,km,Lm,q in ((3,'0e5','0','1/32',0,.5,16,.63),(3,'1e5','1','1/32',1,.5,16,.63),(4,'0e5','0','1/32',0,.8,16,.5),(4,'1e5','1','1/32',1,.8,16,.5),(4,'0e6','0','1/64',0,.8,16,.5),(4,'1e6','1','1/64',1,.8,16,.5),(5,'0e6','0','1/64',0,.8,12,.4),(5,'1e6','1','1/64',1,.8,12,.4),(2,'0e5','0','1/32',0,.5,32,.77),(2,'1e5','1','1/32',1,.5,32,.77)):
        d=build(D,a,b,km,Lm); c=[]
        for f in (P,Fr,G): o0,o1=fit(d,f),fit(d,f,q); c.append(f"{o0['c2']:.0f}/{o0['ndf']}, {o1['m2']-o0['m2']:+.1f}, b = {o1['b'][-1]:+.2f}({100*o1['e'][-1]:.0f})")
        o0,o1=fit(d,Fr),fit(d,Fr,'ln'); c.append(f"{o1['m2']-o0['m2']:+.1f}"); out.append(f'| {D} | {pm} | {m} | k <= {km} | {q} | '+' | '.join(c)+' |'); print(out[-1],flush=True)
    if len(sys.argv)>1: open(sys.argv[1],'w').write('\n'.join(out)+'\n')
    if len(sys.argv)>1: # short version for the main text
        import re; s=['| d | p- | m | fast terms free, no slow term: chi^2/ndf | gain in -2 ln L by b k^q (standard errors) | the same with k^3 and k^(4 - 4 alpha) allowed | gain by ln k in place of b k^q |','|---|---|---|---|---|---|---|']
        for l in out[1:]:
            c=[x.strip() for x in l.strip('|').split('|')]; f=c[6].split(','); g=c[7].split(','); u=lambda x: max(0.,-float(x)); s.append(f"| {c[0]} | {c[1]} | {c[2]} | {f[0]} | {u(f[1]):.1f} ({u(f[1])**.5:.1f}) | {u(g[1]):.1f} ({u(g[1])**.5:.1f}) | {u(c[8]):.1f} |")
        open(sys.argv[1].replace('.txt','_short.txt'),'w').write('\n'.join(s)+'\n'); print('\n'.join(s))
