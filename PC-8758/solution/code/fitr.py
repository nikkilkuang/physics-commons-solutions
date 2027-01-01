#!/usr/bin/env python3
"""GLS fit with random effects.  ln P_mn(L) = 2a lnL + A_m + s_n + sum_t c_{m,t} f_t(k,n) + d_n (16/L)^w  [+ e_n (16/L)^2] + noise
 d_n: deviation of the finite-size response of mode n from the bulk form K4(n) k^w (common to all models), independent Gaussian with standard deviation  sd * |n|^(-pd)  (value of the relative correction at L=16)
 Terms with '~x' have a Gaussian prior of width x (e.g. iw~.05); all others are flat. A_m, s_n flat.
 Data covariance: measured errors, correlations between modes of the same run (averaged over all runs, shrunk). Errors quoted: total (posterior) and purely statistical (bootstrap).
 REML = restricted log-likelihood (-2 ln), to compare values of sd.
usage: fitr.py D models -L .. -kmax .. -t i2,cw,iw~.05 -sd 0 .01 .02 [-pd 0] [-nmin x]"""
import sys,argparse,numpy as np
sys.path.insert(0,'./src'); from fitk import Data,basis,SZ; from fitg import corr
import scipy.linalg as sl
def build(D_,R,ms,terms,w,rho,shrink,sd,pd,syst=0.0,common=()):
    ob={o:i for i,o in enumerate(sorted({r[2] for r in R}))}; n=len(R); no=len(ob); mi=np.array([ms.index(r[0]) for r in R]); L=np.array([r[1] for r in R],float); k=np.array([r[3] for r in R]); K4=np.array([r[4] for r in R]); K6=np.array([r[5] for r in R]); y=np.array([r[6] for r in R]); e=np.array([r[7] for r in R]); oi=np.array([ob[r[2]] for r in R])
    X=[2*np.log(L/16)]; nm=['alpha']; V=np.zeros((n,n))
    for q in range(1,len(ms)): X.append(1.0*(mi==q)); nm.append(f'A[{ms[q]}]')
    PR=[]
    for t in terms:
        t_,pr=(t.split('~')+[''])[:2]; t_,c=(t_.split(':')+[''])[:2]; b=basis(t_,k,K4,K6,w); cols=[(b,t_)] if (c=='c' or len(ms)==1) else [(b*(mi==q),f'{t_}[{ms[q]}]') for q in range(len(ms))]
        for col,nn in cols:
            if pr: V+=float(pr)**2*np.outer(col,col); PR.append((col,nn,float(pr)))
            else: X.append(col); nm.append(nn)
    np_=len(X); G=np.zeros((n,no)); G[np.arange(n),oi]=1; X=np.hstack([np.array(X).T,G]); nn2=np.array([sum(v*v for v in r[2]) for r in R],float)
    S=(16/L)**w*sd*nn2**(-pd/2); 
    if sd>0: V+=np.where(oi[:,None]==oi[None,:],np.outer(S,S),0.0)
    C=np.zeros((n,n)); sets={}
    for i,r in enumerate(R): sets.setdefault((r[0],r[1]),[]).append(i)
    for key,idx in sets.items():
        c=np.eye(len(idx))
        for a,i in enumerate(idx):
            for b_ in range(a+1,len(idx)): x,z=R[i][2],R[idx[b_]][2]; c[a,b_]=c[b_,a]=(1-shrink)*rho.get((x,z) if x<z else (z,x),0.0)
        ev,U=np.linalg.eigh(c); c=(U*np.maximum(ev,0.05))@U.T; C[np.ix_(idx,idx)]=c*np.outer(e[idx],e[idx])+np.eye(len(idx))*syst**2
    return X,y,C,V,nm,np_,sets,PR
def solve(X,y,C,V):
    W=C+V; c=sl.cho_factor(W,lower=True); Xi=sl.cho_solve(c,X); F=X.T@Xi; cf=sl.cho_factor(F,lower=True); g=sl.cho_solve(cf,Xi.T); p=g@y; r=y-X@p; Wr=sl.cho_solve(c,r); c2=float(r@Wr); reml=c2+2*np.log(np.diag(c[0])).sum()+2*np.log(np.diag(cf[0])).sum(); return p,np.sqrt(np.diag(sl.cho_solve(cf,np.eye(F.shape[0])))),c2,reml,g,r,Wr
def fit(D_,R,terms,rho,w='auto',shrink=.2,sd=0.0,pd=0.0,syst=0.0,nb=0,rng=None):
    ms=[m for m in D_.ms if any(r[0]==m for r in R)]; al=0.95/D_.D
    for it in range(4 if w=='auto' else 1):
        ww=2-2*al if w=='auto' else float(w); X,y,C,V,nm,np_,sets,PR=build(D_,R,ms,terms,ww,rho,shrink,sd,pd,syst); p,e,c2,reml,g,r,Wr=solve(X,y,C,V); al=min(.4,max(.05,p[0]))
    o=dict(p=p[:np_],e=e[:np_],c2=c2,nd=len(y)-X.shape[1],reml=reml,nm=nm,w=ww,R=R,res=r/np.sqrt(np.diag(C)),pr=[(nn,pp**2*float(col@Wr),pp) for col,nn,pp in PR])
    if nb:
        rng=rng or np.random.default_rng(1); Y=np.zeros((nb,len(R)))
        for key,idx in sets.items():
            _,B,Wt=D_.d[key]; j=[R[i][8] for i in idx]; b=B[:,j]; n=len(Wt); I=rng.integers(0,n,(nb,n)); wt=Wt[I]; Y[:,idx]=np.log((b[I]*wt[:,:,None]).sum(1)/wt.sum(1)[:,None])
        P=Y@g[:np_].T; o['be']=P.std(0); o['bs']=P
    return o
if __name__=='__main__':
    a=argparse.ArgumentParser(); a.add_argument('D',type=int); a.add_argument('m'); a.add_argument('-L',default=''); a.add_argument('-kmax',type=float,nargs='+',default=[0.8]); a.add_argument('-kmin',type=float,default=0); a.add_argument('-t',nargs='+',default=['i2,cw']); a.add_argument('-w',default='auto'); a.add_argument('-nb',type=int,default=200); a.add_argument('-v',action='store_true'); a.add_argument('-emax',type=float,default=.05); a.add_argument('-nmin',type=float,default=0); a.add_argument('-shrink',type=float,default=.2); a.add_argument('-syst',type=float,default=0.0); a.add_argument('-sd',type=float,nargs='+',default=[0.0,.01,.02,.04]); a.add_argument('-pd',type=float,default=0.0); x=a.parse_args()
    Ls=[int(v) for v in x.L.split(',')] if x.L else SZ; D_=Data(x.D,x.m.split(','),Ls); rho=corr(D_)
    print('data',{f'{k[0]}:{k[1]}':len(v[2]) for k,v in D_.d.items()})
    for T in x.t:
        for km in x.kmax:
            R=D_.rows(km,x.kmin,x.emax,x.nmin)
            for sd in x.sd:
                f=fit(D_,R,T.split(','),rho,x.w,x.shrink,sd,x.pd,x.syst,x.nb); be=f.get('be',f['e'])
                print(f"d={x.D} m={x.m} L={x.L} k<={km} |n|>={x.nmin} [{T}] sd={sd} w={f['w']:.3f}: alpha={f['p'][0]:.4f} tot {f['e'][0]:.4f} stat {be[0]:.4f} chi2/ndf={f['c2']:.1f}/{f['nd']} REML={f['reml']:.1f} | "+' '.join(f'{n}={v:.3f}({q:.3f})' for n,v,q in list(zip(f['nm'],f['p'],f['e']))[1:])+' | '+' '.join(f'{n}={v:.3f}~{q}' for n,v,q in f['pr']),flush=True)
                if x.v:
                    for r,z in sorted(zip(R,f['res']),key=lambda v:-abs(v[1]))[:12]: print('     ',r[0],r[1],''.join(map(str,r[2])),f'k={r[3]:.3f} K4={r[4]:+.3f} e={r[7]:.4f} res={z:+.2f}')
