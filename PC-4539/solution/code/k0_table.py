"""Unbiased activity k(0) (events per site and unit time) at s=0, scalar and tensorial model, and the low-T estimate r0/k(0) of s*(T) (lower bound by convexity: psi(s)>=-s k(0)).
usage: k0_table.py nproc out.json"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, tens
from multiprocessing import Pool
KER=('cs1','comp5'); TS=(0.05,0.06,0.08,0.1,0.13,0.15,0.2,0.3,0.5,0.7,1.0,1.3,1.6,2.0,3.0,5.0,10.0)
def job(a):
    mod,L,T,c=a; rng=np.random.default_rng([int(1e4*T),L,c]); N=L*L; sd=lambda:int(rng.integers(1<<62)); n=400*N if L<=16 else 100*N; t=[]
    if mod=='scalar':
        s=epm.init_sigma(L,rng)
        for x in (0.3,0.1): epm.run_ev(L,max(T,x),s,sd(),20*N,'OBc')
        epm.run_ev(L,T,s,sd(),100*N,'OBc'); t=[epm.run_ev(L,T,s,sd(),n,'OBc') for _ in range(10)]
    else:
        s=tens.init(L,rng,0.0)
        for x in (0.3,0.1): tens.ev(L,max(T,x),s,sd(),20*N,KER)
        tens.ev(L,T,s,sd(),100*N,KER); t=[tens.ev(L,T,s,sd(),n,KER) for _ in range(10)]
    return mod,L,T,n*10/N/sum(t)*np.exp(1/T)
if __name__=='__main__':
    t0=time.time(); [epm.G2(L,64,'OBc') for L in (16,32)]; [tens.table(L,*KER) for L in (16,32)]; R={}
    with Pool(int(sys.argv[1])) as p:
        for m,L,T,k in p.imap_unordered(job,[(m,L,T,c) for m in ('scalar','tensor') for L in (16,32) for T in TS for c in range(8)]): R.setdefault((m,L,T),[]).append(k)
    out=[]
    for m in ('scalar','tensor'):
        for T in TS:
            v=[np.array(R[(m,L,T)]) for L in (16,32)]; k=[x.mean() for x in v]; e=[x.std(ddof=1)/len(x)**.5 for x in v]; out.append(dict(model=m,T=T,k16=k[0],e16=e[0],k32=k[1],e32=e[1],s_low=1/k[1])); print('%s T=%.2f k(0)/r0: L=16 %.4g(%.2g) L=32 %.4g(%.2g)   r0/k(0)=%.4g'%(m,T,k[0],e[0],k[1],e[1],1/k[1]))
    json.dump(out,open(sys.argv[2],'w')); print('%.0fs'%(time.time()-t0))
