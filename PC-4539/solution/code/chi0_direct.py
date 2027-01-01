"""Check of chi_s on the active branch at s=0: chi_s(0) = lim Var(K)/(N t) in the unbiased steady state, both models, from the variance of the number of events in long windows (r0 t_w = tw and 2 tw).
usage: chi0_direct.py out.json nproc L nwin T [T ...]"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, tens
from multiprocessing import Pool
KER=('cs1','comp5')
def job(a):
    model,L,T,tw,nw,seed=a; N=L*L; r0=np.exp(-1/T); rng=np.random.default_rng(seed); sd=lambda:int(rng.integers(1<<62))
    if model=='scalar': s=epm.init_sigma(L,rng); epm.run_ev(L,T,s,sd(),300*N,'OBc'); K=np.array(epm.run_K(L,T,s,sd(),tw/r0,nw,'OBc'),float)
    else: w=tens.init(L,rng,0.0); tens.ev(L,T,w,sd(),300*N,KER); K=np.array(tens.counts(L,T,w,sd(),tw/r0,nw,KER),float)
    K2=K[:len(K)//2*2].reshape(-1,2).sum(1); return model,T,K.mean()/(N*tw),K.var(ddof=1)/(N*tw),K2.var(ddof=1)/(2*N*tw)
if __name__=='__main__':
    out,npr,L,nw=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]); Ts=[float(x) for x in sys.argv[5:]]; epm.G2(L,64,'OBc'); tens.table(L,*KER); t0=time.time(); TW={.2:20,.3:20,.5:20,1.0:20,2.0:20}
    with Pool(npr) as p: R=p.map(job,[(m,L,T,TW.get(T,20),nw,100*i+c) for m in ('scalar','tensor') for i,T in enumerate(Ts) for c in range(8)],chunksize=1)
    o=[]
    for m in ('scalar','tensor'):
        for T in Ts: v=np.array([r[2:] for r in R if r[0]==m and r[1]==T]); a,e=v.mean(0),v.std(0,ddof=1)/len(v)**.5; o.append(dict(model=m,T=T,L=L,k=a[0],chi=a[1],echi=e[1],chi2=a[2],echi2=e[2])); print('%s T=%g L=%d k/r0=%.3f chi/r0: window 20: %.3g(%.1g), window 40: %.3g(%.1g)'%(m,T,L,a[0],a[1],e[1],a[2],e[2]),flush=True)
    json.dump(o,open(out,'w')); print('%.0fs'%(time.time()-t0))
