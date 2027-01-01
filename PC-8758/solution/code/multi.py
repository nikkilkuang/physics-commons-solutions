#!/usr/bin/env python3
"""isotropic corrections from many models compared at equal L and equal mode n (free of alpha and of every universal finite-size function).
 y_m(n,L) = F(n,L) + A_m + sum_t c_{m,t} b_t(k,n) + e_{m,n} (16/L)^w + noise;  F(n,L), A_m free; c_{m,t} ~ N(0,tau_t^2) independent for every model, e_{m,n} ~ N(0,sde^2); tau_t, sde by restricted maximum likelihood (REML).
 The spread tau_t of a term over the models estimates its typical size; a part that is equal in all models is invisible.
 terms: i<p>: k^p, iw, c<p>: K4 k^p, cw, h: K6 k^4, q: K4^2 k^2w as in gls.py; 'e' = e_{m,n}; terms with 'free' width: name! (tau = 10)
 usage: multi.py D models kmax L,.. [w]"""
import sys,numpy as np
sys.path.insert(0,'./src'); from gls import Data
from scipy.optimize import minimize
class Multi:
    def __init__(s,D,ms,km,Ls,emax=.05,w=None,kmin=0.0,nmin=0.0):
        X=Data(D,ms,Ls); s.D=D; s.w=w or 2-2*{2:.388,3:.313,4:.25,5:.2,6:1/6}[D]; R=[]
        for (m,L) in X.sets:
            for j,i in enumerate(X.idx[(m,L)]):
                k=2*np.pi*np.sqrt(X.n2[i])/L
                if kmin-1e-9<=k<=km+1e-9 and X.e[(m,L)][j]<emax and X.n2[i]>=nmin**2-1e-9: R.append((m,L,i,k,X.y[(m,L)][j],X.e[(m,L)][j]))
        c={}
        for r in R: c.setdefault((r[2],r[1]),set()).add(r[0])
        R=[r for r in R if len(c[(r[2],r[1])])>1]; s.ms=[m for m in ms if any(r[0]==m for r in R)]; s.X=X
        s.key=sorted({(r[2],r[1]) for r in R}); ki={a:i for i,a in enumerate(s.key)}; s.B=[]
        for q,m in enumerate(s.ms):
            r=[a for a in R if a[0]==m]; n=len(r); C=np.zeros((n,n)); LL=np.array([a[1] for a in r]); io=np.array([a[2] for a in r]); e=np.array([a[5] for a in r])
            for L in sorted(set(LL)):
                ix=np.where(LL==L)[0]; cc=X.rho[np.ix_(io[ix],io[ix])]; ev,U=np.linalg.eigh(cc); cc=(U*np.maximum(ev,.05))@U.T; C[np.ix_(ix,ix)]=cc*np.outer(e[ix],e[ix])
            G=np.zeros((n,len(s.key))); G[np.arange(n),[ki[(a[2],a[1])] for a in r]]=1; s.B.append(dict(y=np.array([a[4] for a in r]),k=np.array([a[3] for a in r]),K4=X.K4[io],K6=X.K6[io],L=LL.astype(float),io=io,C=C,G=G,e=e))
        s.n=len(R)
    def basis(s,b,t):
        k,K4,K6,w=b['k'],b['K4'],b['K6'],s.w
        if t=='e': return None
        return {'iw':lambda:k**w,'cw':lambda:K4*k**w,'q':lambda:K4**2*k**(2*w),'h':lambda:K6*k**4}[t]() if t in ('iw','cw','q','h') else (k**float(t[1:]) if t[0]=='i' else K4*k**float(t[1:]))
    def fit(s,terms,tau):
        """GLS with given widths; returns restricted -2lnL, chi2 and per-model coefficients (gauge: prior mean 0)"""
        M=len(s.ms); nf=len(s.key)+M-1; F=np.zeros((nf,nf)); g=np.zeros(nf); yy=0; ld=0; keep=[]
        for q,b in enumerate(s.B):
            V=b['C'].copy(); Z=[]
            for t,a in zip(terms,tau):
                if t=='e': V+=a*a*np.equal.outer(b['io'],b['io'])*np.outer((16/b['L'])**s.w,(16/b['L'])**s.w)
                else: f=s.basis(b,t); V+=a*a*np.outer(f,f); Z.append((t,a,f))
            A=np.zeros((len(b['y']),nf)); A[:,:len(s.key)]=b['G']
            if q: A[:,len(s.key)+q-1]=1
            c=np.linalg.cholesky(V); Aw=np.linalg.solve(c,A); yw=np.linalg.solve(c,b['y']); F+=Aw.T@Aw; g+=Aw.T@yw; yy+=yw@yw; ld+=2*np.log(np.diag(c)).sum(); keep.append((c,A,Z,b['y']))
        c=np.linalg.cholesky(F); p=np.linalg.solve(F,g); chi=yy-g@p; ld+=2*np.log(np.diag(c)).sum(); s.last=(keep,p,F); return chi+ld,chi
    def coef(s,terms,tau):
        s.fit(terms,tau); keep,p,F=s.last; Fi=np.linalg.inv(F); out={}
        for m,(c,A,Z,y) in zip(s.ms,keep):
            r=np.linalg.solve(c.T,np.linalg.solve(c,y-A@p)); ViA=np.linalg.solve(c.T,np.linalg.solve(c,A))
            for t,a,f in Z:
                u=np.linalg.solve(c.T,np.linalg.solve(c,f)); v=a*a-a**4*(f@u)+a**4*(f@ViA)@Fi@(ViA.T@f); out[(m,t)]=(a*a*(f@r),np.sqrt(max(v,0)))
        return out
    def reml(s,terms,start=None,fixed=None,lo=1e-4,hi=3.0):
        """terms with their widths estimated; 'name!' = effectively free (tau=10)"""
        fixed=dict(fixed or {}); nm=[t.rstrip('!') for t in terms]
        for t in terms:
            if t.endswith('!'): fixed[t[:-1]]=10.0
        fr=[t for t in nm if t not in fixed]; x0=np.log([ (start or {}).get(t,.05 if t!='e' else .005) for t in fr])
        def tau(x): d=dict(zip(fr,np.exp(np.clip(x,np.log(lo),np.log(hi))))); return [fixed.get(t,d.get(t)) for t in nm]
        if not fr: v,c=s.fit(nm,tau([])); return v,c,dict(zip(nm,tau([])))
        f=lambda x: s.fit(nm,tau(x))[0]; best=None
        for sh in (0.0,-1.5,1.0):
            r=minimize(f,x0+sh,method='Nelder-Mead',options=dict(xatol=.02,fatol=.01,maxiter=250*len(fr)))
            if best is None or r.fun<best.fun: best=r
        t=tau(best.x); v,c=s.fit(nm,t); return v,c,dict(zip(nm,t))
if __name__=='__main__':
    D=int(sys.argv[1]); ms=sys.argv[2].split(','); km=float(sys.argv[3]); Ls=[int(v) for v in sys.argv[4].split(',')]; w=float(sys.argv[5]) if len(sys.argv)>5 else None
    S=Multi(D,ms,km,Ls,w=w); print(f'd={D} models {S.ms} L={Ls} k<={km} rows={S.n} free F(n,L)={len(S.key)} ndf={S.n-len(S.key)-len(S.ms)+1} w={S.w:.3f}')
    base=['cw!','c4','e']; v0=None
    for lab,T in (('k^2, k^4, k^w',['i2!','i4','iw']),('k^2, k^4',['i2!','i4']),('k^2, k^4, k^1',['i2!','i4','i1']),('k^2, k^4, k^w, k^1',['i2!','i4','iw','i1']),('k^2, k^4, k^.5',['i2!','i4','i0.5']),('k^2, k^4, k^w, k^.5',['i2!','i4','iw','i0.5'])):
        v,c,t=S.reml(T+base); v0=v if v0 is None else v0; print(f'{lab:22s} -2lnREML {v-v0:+7.2f} chi2 {c:.0f}  widths over models: '+' '.join(f'{a}={b:.4f}' for a,b in t.items() if b<9),flush=True)
        if lab in ('k^2, k^4, k^w','k^2, k^4, k^1'):
            co=S.coef(list(t),list(t.values())); print('      '+' | '.join(f'{m}: '+' '.join(f'{a[0]}={a[1]:+.3f}({a[2]:.3f})' for a in [(x,)+co[(m,x)] for x in ('i2','iw' if 'iw' in t else 'i1')]) for m in S.ms))
