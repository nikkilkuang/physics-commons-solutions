#!/usr/bin/env python3
"""Generalised least squares version of fitk.py: same model, but the covariance between modes measured in the same runs is used.
 ln P_mn(L) = 2a ln L + A_m + s_n + sum_t c_{m,t} f_t(k,n)
The correlation matrix of the orbits is averaged over all (model, L) sets (it is a scaling function) and shrunk towards the unit matrix (-shrink).
Errors: bootstrap over the time blocks of all runs with the fixed linear estimator. usage as fitk.py, plus -shrink s, -syst eps (relative error added in quadrature), -kminfit"""
import sys,argparse,numpy as np
sys.path.insert(0,'./src'); from fitk import Data,basis,SZ
def corr(D_):
    S={};N={}
    for (m,L),(o,B,W) in D_.d.items():
        Y=B/((B*W[:,None]).sum(0)/W.sum()); Y=(Y-1)*np.sqrt(W)[:,None]; C=np.corrcoef(Y.T); n=len(W)
        for i,a in enumerate(o):
            for j,b in enumerate(o):
                if j>i: q=(a,b) if a<b else (b,a); S[q]=S.get(q,0)+C[i,j]*n; N[q]=N.get(q,0)+n
    return {q:S[q]/N[q] for q in S}
def solve(D_,R,ms,terms,w,rho,shrink,prior={},syst=0.0):
    ob={o:i for i,o in enumerate(sorted({r[2] for r in R}))}; n=len(R); no=len(ob); mi=np.array([ms.index(r[0]) for r in R]); lnL=np.array([np.log(r[1]/16) for r in R]); k=np.array([r[3] for r in R]); K4=np.array([r[4] for r in R]); K6=np.array([r[5] for r in R]); y=np.array([r[6] for r in R]); e=np.array([r[7] for r in R])
    X=[2*lnL]; nm=['alpha']
    for q in range(1,len(ms)): X.append(1.0*(mi==q)); nm.append(f'A[{ms[q]}]')
    for t in terms:
        t_,c=(t.split(':')+[''])[:2]; b=basis(t_,k,K4,K6,w)
        if c=='c' or len(ms)==1: X.append(b); nm.append(t_)
        else:
            for q in range(len(ms)): X.append(b*(mi==q)); nm.append(f'{t_}[{ms[q]}]')
    np_=len(X); X=np.array(X).T; G=np.zeros((n,no)); G[np.arange(n),[ob[r[2]] for r in R]]=1; X=np.hstack([X,G]); Q=np.zeros((n,n)); sets={}
    for i,r in enumerate(R): sets.setdefault((r[0],r[1]),[]).append(i)
    for key,idx in sets.items():
        c=np.eye(len(idx))
        for a,i in enumerate(idx):
            for b_,j in enumerate(idx):
                if b_>a: x,z=R[i][2],R[j][2]; v=(1-shrink)*rho.get((x,z) if x<z else (z,x),0.0); c[a,b_]=c[b_,a]=v
        C=c*np.outer(e[idx],e[idx])+np.diag(np.full(len(idx),syst**2)); ev,U=np.linalg.eigh(C/np.outer(np.sqrt(np.diag(C)),np.sqrt(np.diag(C)))); ev=np.maximum(ev,0.05); dg=1/np.sqrt(np.diag(C)); Q[np.ix_(idx,idx)]=(U/np.sqrt(ev))@U.T*dg[None,:]
    Xw=Q@X; yw=Q@y; F=Xw.T@Xw
    for i,nn in enumerate(nm):
        t=nn.split('[')[0]
        if t in prior: F[i,i]+=1/prior[t]**2
    Ci=np.linalg.inv(F); g=Ci@Xw.T@Q; p=g@y; r=yw-Xw@p; return p[:np_],np.sqrt(np.diag(Ci))[:np_],float(r@r),n-no-np_,nm,g[:np_],r,sets
def fit(D_,R,terms,rho,w='auto',prior={},nb=0,rng=None,shrink=.2,syst=0.0):
    ms=[m for m in D_.ms if any(r[0]==m for r in R)]; al=0.95/D_.D
    if w=='auto':
        for _ in range(3): p,*z=solve(D_,R,ms,terms,2-2*al,rho,shrink,prior,syst); al=min(.4,max(.05,p[0]))
        ww=2-2*al
    else: ww=float(w)
    p,e,c2,nd,nm,g,res,sets=solve(D_,R,ms,terms,ww,rho,shrink,prior,syst); out=dict(p=p,e=e,c2=c2,nd=nd,nm=nm,w=ww,res=res,R=R)
    if nb:
        rng=rng or np.random.default_rng(1); Y=np.zeros((nb,len(R)))
        for key,idx in sets.items():
            o,B,W=D_.d[key]; j=[R[i][8] for i in idx]; b=B[:,j]; n=len(W); I=rng.integers(0,n,(nb,n)); wt=W[I]; Y[:,idx]=np.log((b[I]*wt[:,:,None]).sum(1)/wt.sum(1)[:,None])
        P=Y@g.T; out['be']=P.std(0); out['bs']=P
    return out
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('D',type=int); a.add_argument('m'); a.add_argument('-L',default=''); a.add_argument('-kmax',type=float,nargs='+',default=[0.8]); a.add_argument('-kmin',type=float,default=0); a.add_argument('-t',nargs='+',default=['i2,cw']); a.add_argument('-w',default='auto'); a.add_argument('-nb',type=int,default=300); a.add_argument('-v',action='store_true'); a.add_argument('-prior',default=''); a.add_argument('-emax',type=float,default=.05); a.add_argument('-nmin',type=float,default=0); a.add_argument('-shrink',type=float,default=.2); a.add_argument('-syst',type=float,default=0.0); x=a.parse_args()
    Ls=[int(v) for v in x.L.split(',')] if x.L else SZ; D_=Data(x.D,x.m.split(','),Ls); pr={k:float(v) for k,v in (z.split('=') for z in x.prior.split(',') if z)}; rho=corr(D_)
    print('data',{f'{k[0]}:{k[1]}':len(v[2]) for k,v in D_.d.items()})
    for T in x.t:
        for km in x.kmax:
            R=D_.rows(km,x.kmin,x.emax,x.nmin); f=fit(D_,R,T.split(','),rho,x.w,pr,x.nb,None,x.shrink,x.syst); be=f.get('be',f['e'])
            print(f"d={x.D} m={x.m} L={x.L} k<={km} [{T}] w={f['w']:.3f}: alpha={f['p'][0]:.4f}({be[0]:.4f}) chi2/ndf={f['c2']:.1f}/{f['nd']} | "+' '.join(f'{n}={v:.3f}({q:.3f})' for n,v,q in list(zip(f['nm'],f['p'],be))[1:]),flush=True)
            if x.v:
                for r,z in sorted(zip(R,f['res']),key=lambda v:-abs(v[1]))[:15]: print('     ',r[0],r[1],''.join(map(str,r[2])),f'k={r[3]:.3f} K4={r[4]:+.3f} e={r[7]:.4f} res={z:+.2f}')
