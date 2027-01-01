"""Adaptive choice of the one-body part q of the guide U=X^{-a} exp(-sum_i q(|sigma_i|/m)), m=0.25 (guide2.c), at e=0 (solution.md, 4.2).
For the exact left eigenfunction the local growth factor g(sigma)=<w U'/U> is the same for all configurations.  Starting from q=0 the population is run for 5 events per site, g and its response to a change of q are measured on the population, and q is changed so that the variance of ln g
becomes minimal (linear regression with a weak smoothness term; constraint: no change of the mean response to a rescaling of all stresses, which is the task of alpha).  Four iterations; median over 8 runs at L=16.
usage: adapt_guide.py out.json nproc"""
import os,sys,json,time; os.environ.setdefault('OMP_NUM_THREADS','1'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, guide2 as g2, scan_guided as sg
from multiprocessing import Pool
A={'0.2':(.05,5.),'0.3':(.12,1.7),'0.5':(.28,.8),'0.7':(.34,.6),'1':(.40,.42),'2':(.50,.3),'5':(.55,.27),'inf':(.58,.25)}; L=16; NT=g2.NT      # T: exponent alpha, X/N of the start
def adapt(L,T,e,al,W,seed,iters=4,nu=5,rep=40,m=0.25):
    N=L*L; mode=0 if T is None else 1; TT=1. if T is None else T; q=np.zeros(NT+1); H=[]; R=np.diff(np.eye(NT+1),2,axis=0)
    for it in range(iters):
        g2.set_q(q,m); o=g2.gchain2(L,mode,TT,e*N,W,nu*N,nu,seed+it,al*N,lam=1.0,nc=-6); (ga,da),(gb,db)=(g2.feat(L,mode,TT,e*N,W,al*N,0.0,1.0,-6,rep,seed+c+it) for c in (100,200)); y=.5*(ga+gb); y=y-y.mean(); D=.5*(da+db); A=(D-D.mean(0))[:,1:]; c=np.sqrt((A**2).sum()/NT); r=.02*c
        t=np.abs(W)/m; t=t/(t+2)*NT; k=np.minimum(t.astype(int),NT-1).ravel(); sl=(t/NT*(1-t/NT)*NT).ravel(); S=(np.bincount(k+1,sl,NT+1)-np.bincount(k,sl,NT+1))[1:]; S=S/np.sqrt((S**2).sum())*30*c
        dq=np.linalg.lstsq(np.concatenate([A,r*R[:,1:],.02*r*np.eye(NT),S[None]]),np.concatenate([y,-r*(R@q),-.02*r*q[1:],[-(S@q[1:])]]),rcond=None)[0]
        H.append((float(((ga-ga.mean())*(gb-gb.mean())).mean()),float(o['lnrho'][1:].mean()),float(1/o['obs'][1:,0].mean()))); q=q+np.concatenate([[0],dq])
    return q,H
def job(j):
    k,al,u0,i=j; T=None if k=='inf' else float(k); W=sg.start(L,0 if T is None else 1,1. if T is None else T,u0,900,np.random.default_rng(500+i),'OBc'); return (k,)+adapt(L,T,0.0,al,W,1000*i+11)
if __name__=='__main__':
    epm.G2(L,64,'OBc'); out={}
    with Pool(int(sys.argv[2])) as p: R=p.map(job,[(k,a,u,i) for k,(a,u) in A.items() for i in range(8)],chunksize=1)
    for k in A:
        Q=np.array([r[1] for r in R if r[0]==k]); q=np.median(Q,0); q[13:]=q[12]; H=np.array([r[2] for r in R if r[0]==k]); out[k]=dict(L=L,alpha=A[k][0],q=[round(float(v),4) for v in q],m=.25,intrinsic=np.median(H[:,:,0],0).tolist(),lnrho=H[:,:,1].mean(0).tolist())      # q beyond |sigma|=1.5 is poorly determined: constant
        print(k,'variance of the local ln growth (1e-5)',np.round(1e5*np.median(H[:,:,0],0)).tolist(),'ln rho',np.round(H[:,:,1].mean(0),4).tolist(),'q',np.round(q,2).tolist(),flush=True)
    json.dump(out,open(sys.argv[1],'w'))
