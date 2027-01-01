"""Guided event-chain cloning for the tensorial model (kernel 'cs1','comp5'); same conventions and output fields as scan_guided.py.
 s = ln T + ln rho~(e);  psi = r0 (e/T-1);  k = (r0/T)/<N/(E'+X)>.   usage: scan_tensor.py out.json jobs.json nproc ; job=[L,T|None,e,u0,M,nu,alpha,nc,seed,[form,norm]] or [...,b] or [...,{"a2":..,"aq":1,"b":..,"eq":0|1}]
 guide U = X^{-alpha N} Phi^{-a2 N/2} exp(-Q) exp(-b sum_i h(|s_i|)):  Phi = elastic energy, Q = aq x (one-body part from data/guide_tensor.json; adapt_tensor.py), h = cost x life time averaged over the director, |s_i| = modulus of the local stress (tens3.c); everything off without the 11th entry.
 The first third of each run is dropped; ser: ln rho~ in the 45 blocks of the whole run; bl, bk: ln rho~ and T k/r0 in nine successive parts of the whole run (the soft modes of the kernel relax slowly: look at the drift)."""
import sys,json,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tens
from multiprocessing import Pool
def xmean(p,T): x=np.clip(1-np.abs(p),0,None)**1.5; return (1-x).mean() if T is None else (T*np.expm1((1-x)/T)).mean()
def start(L,T,u0,M,rng,ker,eq=0):
    """unbiased steady state (from zero stress), then all stresses scaled by one factor so that X/N=u0.
    eq=1: instead Gaussian stresses with covariance proportional to -G and random directions: every mode of the kernel, also the softest ones, has the relative amplitude it has after infinite time"""
    N,S=L*L,tens.SS(L); s=tens.init(L,rng,0.0); W=np.zeros((M,5*S),np.float32); Tr=1e6 if T is None else T
    if eq:
        g=np.stack([np.fft.fft2(t[:,:L]).real for t in tens.table(L,*ker).reshape(3,L,2*L).astype(float)]); w,v=np.linalg.eigh(-np.array([[g[0],g[1]],[g[1],g[2]]]).transpose(2,3,0,1)); R=np.einsum('pqab,pqb,pqcb->pqac',v,np.sqrt(np.clip(w,0,None)),v)
        for m in range(M):
            z=np.fft.ifft2(np.einsum('pqab,bpq->apq',R,np.fft.fft2(rng.normal(size=(2,L,L))))).real; th=rng.random(N)*2*np.pi; w=np.zeros((5,S),np.float32); w[0,:N],w[1,:N],w[2,:N],w[3,:N]=z[0].ravel(),z[1].ravel(),-np.sin(th),np.cos(th); w[4]=w[2]*w[0]+w[3]*w[1]; lo,hi=0.0,50.0
            for _ in range(50): c=.5*(lo+hi); lo,hi=(c,hi) if xmean(c*w[4,:N],T)<u0 else (lo,c)
            w[[0,1,4]]*=c; W[m]=w.reshape(-1)
        return W
    for x in (1.0,0.3,0.1): tens.ev(L,max(Tr,x),s,int(rng.integers(1<<62)),20*N,ker)
    tens.ev(L,Tr,s,int(rng.integers(1<<62)),60*N,ker)
    for m in range(M):
        if m%max(1,M//50)==0:
            tens.ev(L,Tr,s,int(rng.integers(1<<62)),4*N,ker); lo,hi,c=0.0,50.0,1.0
            if u0 is not None:
                for _ in range(50): c=.5*(lo+hi); lo,hi=(c,hi) if xmean(c*s[4,:N],T)<u0 else (lo,c)
            w=s.copy(); w[[0,1,4]]*=c
        W[m]=w.reshape(-1)
    return W
def job(a):
    L,T,e,u0,M,nu,al,nc,seed,ker=a[:10]; op=a[10] if len(a)>10 else 0.0; op=op if isinstance(op,dict) else dict(b=op); b1=op.get('b',0.0); a2=op.get('a2',0.0); aq=op.get('aq',0); ker=tuple(ker)
    if nc<0: tens.set_b(b1); tens.load_q(T,aq) if aq else tens.set_q(None)
    N=L*L; rng=np.random.default_rng(seed); W=start(L,T,u0,M,rng,ker,op.get('eq',0)); nb=45; t0=time.time()
    if nc<0: tens.set_phi(a2*N/2,tens.phi(L,W,ker) if a2 else None)
    if nc<0: tens.set_b2(op.get('b2',0.0))
    o=tens.gchain(L,0 if T is None else 1,1.0 if T is None else T,e*N,W,int(nu*N),nb,int(rng.integers(1<<62)),al*N,ker,nc=nc); h=nb//3; lr=o['lnrho'][h:]; ob=o['obs'][h:-5]; b=lr[:len(lr)//3*3].reshape(-1,3).mean(1)
    return dict(L=L,T=T,e=e,u0=u0,M=M,nu=nu,alpha=al,nc=nc,seed=seed,ker=ker,lnrho=float(lr.mean()),err=float(b.std(ddof=1)/len(b)**.5),kT=float(1/ob[:,0].mean()),u=float(ob[:,1].mean()),mp=float(ob[:,2].mean()),ms=float(ob[:,3].mean()),q=[float(x) for x in np.percentile(o['xf'],[5,50,95])],rc=o['rc'],sec=time.time()-t0,b=b1,a2=a2,aq=aq,eq=op.get('eq',0),b2=op.get('b2',0.0),imp=(2 if a2 else 1) if nc<0 else 0,phi=float(tens.phi(L,W,ker).mean()/N),bl=[round(float(x),5) for x in o['lnrho'].reshape(9,-1).mean(1)],ser=[round(float(x),5) for x in o['lnrho']],bk=[round(float(1/x),4) for x in o['obs'][:,0].reshape(9,-1).mean(1)])
if __name__=='__main__':
    out,jobs,npr=sys.argv[1],json.load(open(sys.argv[2])),int(sys.argv[3]); R=[]; t0=time.time()
    for L,k in {(j[0],tuple(j[9])) for j in jobs}: tens.table(L,*k)
    jobs.sort(key=lambda j:-(j[0]**4)*j[4]*j[5])
    with Pool(npr) as p:
        for r in p.imap_unordered(job,jobs):
            R.append(r); json.dump(R,open(out,'w'))
            print('%5.0fs L=%2d T=%s e=%.3f M=%d al=%.2f a2=%.2f b=%.2f u0=%s: lnrho=%.4f(%.0f) s=%.4f kT/r0=%.3f u=%.3f <|p|>=%.3f <|s|>=%.3f q=%s phi=%.3f bl=%s %.0fs'%(time.time()-t0,r['L'],r['T'],r['e'],r['M'],r['alpha'],r['a2'],r['b'],r['u0'],r['lnrho'],1e4*r['err'],r['lnrho']+(np.log(r['T']) if r['T'] else 0),r['kT'],r['u'],r['mp'],r['ms'],np.round(r['q'],3),r['phi'],np.round(r['bl'],4).tolist(),r['sec']),flush=True)
