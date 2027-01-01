"""Guided event-chain cloning at coexistence (E=0) or on the active branch (E'=e*N>0).
Output rows: L,T,e,M,nu,alpha,seed, ln rho~, err, 1/<N/(E'+X)>, <X>/N, <|sigma|>, quantiles of X/N, seconds.
 s = ln T + ln rho~ (T=inf: lambda = 1/rho~);  psi + r0 = (r0/T) e;  k(s) = (r0/T) / <N/(E'+X)>.
usage: scan_guided.py out.json jobs.json nproc"""
import sys,json,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, guide2 as g2
from multiprocessing import Pool
def xmean(s,mode,T):
    x=np.clip(1-np.abs(s),0,None)**1.5
    return (1-x).mean() if mode==0 else (T*np.expm1((1-x)/T)).mean()
def start(L,mode,T,u0,M,rng,V):
    """steady-state configurations of the unbiased chain, rescaled so that X/N=u0 (u0=None: not rescaled)"""
    N=L*L; s0=epm.init_sigma(L,rng); W=np.zeros((M,N),np.float32)
    for m in range(M):
        if m%max(1,M//50)==0:
            epm.run_ev(L,1e6 if mode==0 else T,s0,int(rng.integers(1<<62)),3*N,V); lo,hi=0.0,50.0; c=1.0
            if u0 is not None:
                for _ in range(50):
                    c=0.5*(lo+hi); lo,hi=(c,hi) if xmean(c*s0,mode,T)<u0 else (lo,c)
            s1=(c*s0).astype(np.float32)
        W[m]=s1
    return W
def job(a):
    L,T,e,u0,M,nu,al,nc,seed,V=a[:10]; aq=len(a)>10 and a[10]; N=L*L; mode=0 if T is None else 1; TT=1.0 if T is None else T; rng=np.random.default_rng(seed)
    W=start(L,mode,TT,u0,M,rng,V); nb=40; t0=time.time()
    if aq: g2.load_q(T)      # 11th entry of the job: guide with the adapted one-body part
    sd=int(rng.integers(1<<62)); o=epm.gchain(L,mode,TT,e*N,W,int(nu*N),nb,sd,al*N,nc=nc,variant=V) if nc>0 else g2.gchain2(L,mode,TT,e*N,W,int(nu*N),nb,sd,al*N,x0=0.0,lam=float(aq),nc=nc,variant=V)      # nc<0: |nc| candidates from the improved proposals of guide2.c
    h=nb//3; lr=o['lnrho'][h:]; ob=o['obs'][h:-5]
    # block error with blocks of 3
    b=lr[:len(lr)//3*3].reshape(-1,3).mean(1)
    return dict(L=L,T=T,e=e,u0=u0,M=M,nu=nu,alpha=al,nc=nc,aq=int(aq),seed=seed,variant=V,lnrho=float(lr.mean()),err=float(b.std(ddof=1)/len(b)**.5),kT=float(1/ob[:,0].mean()),u=float(ob[:,1].mean()),ms=float(ob[:,2].mean()),q=[float(x) for x in np.percentile(o['xf'],[5,50,95])],rc=o['rc'],sec=time.time()-t0)
if __name__=='__main__':
    out,jobs,npr=sys.argv[1],json.load(open(sys.argv[2])),int(sys.argv[3]); R=[]; t0=time.time()
    for L in sorted({j[0] for j in jobs}): epm.G2(L,64,jobs[0][9])
    jobs.sort(key=lambda j:-(j[0]**4)*j[4]*j[5])
    with Pool(npr) as p:
        for r in p.imap_unordered(job,jobs):
            R.append(r); json.dump(R,open(out,'w'))
            print('%5.0fs L=%2d T=%s e=%.3f M=%d al=%.2f seed=%d: lnrho=%.4f(%.0f) kT/r0=%.3f u=%.3f q=%s'%(time.time()-t0,r['L'],r['T'],r['e'],r['M'],r['alpha'],r['seed'],r['lnrho'],1e4*r['err'],r['kT'],r['u'],np.round(r['q'],3)),flush=True)
