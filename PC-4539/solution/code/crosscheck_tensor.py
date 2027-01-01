"""Test of tens.c:t_gtime (guided cloning in real time, tensorial model) against brute-force reweighting of unbiased trajectories (tens.c:t_K).
Both start from the same set of unbiased steady-state configurations.  usage: crosscheck_tensor.py L T r0t ntraj nproc out.json"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tens
from multiprocessing import Pool
KER=('cs1','comp5'); L=int(sys.argv[1]); T=float(sys.argv[2]); t=float(sys.argv[3]); ntr=int(float(sys.argv[4])); npr=int(sys.argv[5]); N=L*L; r0=np.exp(-1/T)
def starts(n,rng):
    w=tens.init(L,rng,0.0); [tens.ev(L,max(T,x),w,int(rng.integers(1<<62)),50*N,KER) for x in (1.,.5,T)]; W=np.zeros((n,w.size),np.float32)
    for m in range(n): tens.ev(L,T,w,int(rng.integers(1<<62)),3*N,KER); W[m]=w.reshape(-1)
    return W
def brute(seed):
    rng=np.random.default_rng([1,seed]); n=ntr//(npr*4); W=starts(2000,rng); out=[]
    for m in range(n): w=W[m%2000].copy().reshape(5,-1); out.append(tens.counts(L,T,w,int(rng.integers(1<<62)),t/r0,1,KER)[0])
    return np.array(out)
def clone(a):
    s,al,seed=a; rng=np.random.default_rng([2,seed]); W=starts(2000,rng)[rng.integers(0,2000,20000)]; nb=20; x=np.arange(nb+1)/nb; av=al*N*np.clip(np.minimum(x/.25,(1-x)/.25),0,1); o=tens.gtime(L,T,s,t,nb,W,int(rng.integers(1<<62)),av,KER); return s,al,o['lnZ'][-1]-N*t,o['K'].mean()/(N*t)
if __name__=='__main__':
    tens.table(L,*KER); t0=time.time(); S=(.05,.1,.2,.3,.45,.6)
    with Pool(npr) as p:
        B=p.map(brute,range(npr*4)); R=p.map(clone,[(s,al,10*i+r) for s in S for i,al in enumerate((0.,.1,.25)) for r in range(6)],chunksize=1)
    K=np.concatenate(B); rows=[]
    for s in S:
        f=lambda K:(np.log(np.exp(-s*K).mean()),(K*np.exp(-s*K)).sum()/np.exp(-s*K).sum()/(N*t)); z,k=f(K); j=np.array([f(b) for b in B]); w=np.exp(-s*K); row=dict(s=s,brute=[z,j[:,0].std()/len(B)**.5,k,j[:,1].std()/len(B)**.5],neff=float(w.sum()**2/(w*w).sum()))
        for al in (0.,.1,.25): v=np.array([(r[2],r[3]) for r in R if r[0]==s and r[1]==al]); ww=np.exp(v[:,0]-v[:,0].max()); row['clone%.2f'%al]=[float(v[:,0].max()+np.log(ww.mean())),float(v[:,0].std()/6**.5),float((ww*v[:,1]).sum()/ww.sum()),float(v[:,1].std()/6**.5)]
        rows.append(row); print('s=%.2f brute ln Z=%.3f(%.3f) k/r0=%.3f(%.3f) neff=%.0f | '%(s,*row['brute'],row['neff'])+' | '.join('a=%.2f %.3f(%.3f) %.3f(%.3f)'%(al,*row['clone%.2f'%al]) for al in (0.,.1,.25)),flush=True)
    json.dump(dict(L=L,T=T,t=t,ntraj=len(K),rows=rows),open(sys.argv[6],'w')); print('%.0fs'%(time.time()-t0))
