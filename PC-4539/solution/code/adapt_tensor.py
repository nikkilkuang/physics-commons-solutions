"""Tensorial model: adaptive choice of the one-body part sum_i [q1(|s_i|)+q2(|p_i|)+q3(|c_i|)] of the guide (tens3.c), counterpart of adapt_guide.py; p_i, c_i: components of the local stress along and perpendicular to the director.
For the exact left eigenfunction the local growth factor g=<w U'/U> is the same for all configurations.  Start: q1 = b h (solution.md, 4.2), q2=q3=0.  The population runs for nu events per site, ln g and its response to a change of q are measured on it,
and q is changed so that the variance of ln g becomes minimal (linear regression, weak smoothness term; constraint: no change of the mean response to a rescaling of all stresses, the task of alpha).
The factor Phi^{-alpha2 N/2} (elastic energy) is part of the guide.
usage: adapt_tensor.py out.json nproc nrun M T:alpha1:alpha2:b:u0 [...]      (T = inf allowed)"""
import os,sys,json,time; os.environ.setdefault('OMP_NUM_THREADS','1'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tens, scan_tensor as st
from multiprocessing import Pool
KER=('cs1','comp5'); L=12; NT=tens.NT; m0=0.25; ITERS,NU,REP,NU0=4,8,120,30
def nodes(): t=np.arange(NT+1)/NT; t[-1]=1-1/(8*NT); return 2*t/(1-t)*m0
def h(m,T):
    c=lambda p:(1-np.clip(1-p,0,None)**1.5) if T is None else T*np.expm1((1-np.clip(1-p,0,None)**1.5)/T)
    g=lambda p:c(p) if T is None else c(p)/(1+c(p)/T)
    return .5*(g(.38268343*m)+g(.92387953*m))
def job(j):
    k,al,a2,b,u0,M,i=j; T=None if k=='inf' else float(k); mode,TT=(0,1.) if T is None else (1,T); N=L*L; rng=np.random.default_rng(7000+i); W=st.start(L,T,u0,M,rng,KER); tens.set_b(0.0); tens.set_phi(a2*N/2,tens.phi(L,W,KER) if a2 else None); q=np.zeros((3,NT+1)); q[0]=b*h(nodes(),T); H=[]; Q=[q.copy()]; R=np.diff(np.eye(NT+1),2,axis=0); S=tens.SS(L)
    for it in range(ITERS+1):
        tens.set_q(q,m0); n_=NU0 if it==0 else NU; o=tens.gchain(L,mode,TT,0.0,W,n_*N,n_,int(rng.integers(1<<62)),al*N,KER,nc=-3); (ga,da),(gb,db)=(tens.feat(L,mode,TT,0.0,W,al*N,KER,6,REP,int(rng.integers(1<<62))) for _ in range(2)); y=.5*(ga+gb); y=y-y.mean(); D=.5*(da+db).reshape(M,3,NT+1); A=(D-D.mean(0))[:,:,1:].reshape(M,-1); c=np.sqrt((A**2).sum()/A.shape[1])
        H.append((float(((ga-ga.mean())*(gb-gb.mean())).mean()),float(.5*(ga.var()+gb.var())),float(o['lnrho'][-6:].mean()),float(1/o['obs'][-6:,0].mean())))
        if it==ITERS: break
        w=W.reshape(M,5,S)[:,:,:N]; r=.02*c; rows=[A]; rhs=[y]; sc=[]
        for s,v in enumerate((np.sqrt(w[:,0]**2+w[:,1]**2),np.abs(w[:,4]),np.abs(w[:,3]*w[:,0]-w[:,2]*w[:,1]))):
            t=v/m0; t=t/(t+2)*NT; kk=np.minimum(t.astype(int),NT-1).ravel(); sl=(t/NT*(1-t/NT)*NT).ravel(); sc.append((np.bincount(kk+1,sl,NT+1)-np.bincount(kk,sl,NT+1))[1:])
            B=np.zeros((NT-1,3*NT)); B[:,s*NT:(s+1)*NT]=r*R[:,1:]; rows.append(B); rhs.append(-r*(R@q[s]))
        q0=Q[0]; sc=np.concatenate(sc); sc=sc/np.sqrt((sc**2).sum())*30*c; rows+=[.05*r*np.eye(3*NT),sc[None]]; rhs+=[-.05*r*(q-q0)[:,1:].ravel(),[-(sc@(q-q0)[:,1:].ravel())]]
        dq=np.linalg.lstsq(np.concatenate(rows),np.concatenate(rhs),rcond=None)[0].reshape(3,NT); q=q+np.concatenate([np.zeros((3,1)),dq],1); q[:,13:]=q[:,12:13]; Q.append(q.copy())
    return k,i,q,H
if __name__=='__main__':
    out,npr,nr,M=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); A=[a.split(':') for a in sys.argv[5:]]; tens.table(L,*KER); t0=time.time(); res={}; J=[(k,float(a),float(c),float(b),float(u),M,i) for k,a,c,b,u in A for i in range(nr)]; done={}
    with Pool(npr) as p:
        for k,i,q,H in p.imap_unordered(job,J,chunksize=1):
            done.setdefault(k,[]).append((q,H))
            if len(done[k])==nr:
                a=[x for x in A if x[0]==k][0]; q=np.median([x[0] for x in done[k]],0); H=np.array([x[1] for x in done[k]]); res[k]=dict(L=L,alpha=float(a[1]),alpha2=float(a[2]),b0=float(a[3]),m=m0,q=np.round(q,4).tolist(),intrinsic=np.median(H[:,:,0],0).tolist(),lnrho=H[:,:,2].mean(0).tolist(),kT=H[:,:,3].mean(0).tolist())
                print('%5.0fs T=%s var ln g (1e-5): intrinsic %s, with noise %s; ln rho %s; T k %s'%(time.time()-t0,k,np.round(1e5*np.median(H[:,:,0],0)).tolist(),np.round(1e5*np.median(H[:,:,1],0)).tolist(),np.round(H[:,:,2].mean(0),4).tolist(),np.round(H[:,:,3].mean(0),3).tolist())); [print('    q%d'%(s+1),np.round(q[s],2).tolist(),' scatter',np.round(np.std([x[0][s] for x in done[k]],0),2).tolist()) for s in range(3)]; sys.stdout.flush(); json.dump(res,open(out,'w'))
