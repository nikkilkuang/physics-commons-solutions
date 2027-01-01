"""Phase separation at fixed intermediate cost (scalar model, e=0): configurations of the biased chain with X/N held in a window +-12 % around u < u*.
Two starts: homogeneous, and one with the active region concentrated in a disc.  Saves final configurations of independent ancestors.
usage: snapshot.py out.npz nproc L T u alpha M nu"""
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, scan_guided as sg
from multiprocessing import Pool
def job(a):
    L,T,u,al,M,nu,seed,drop=a; N=L*L; rng=np.random.default_rng(seed); W=sg.start(L,1,T,u,M,rng,'OBc')
    if drop:
        d=np.minimum(np.arange(L),L-np.arange(L)); r2=(d[:,None]**2+d[None,:]**2).reshape(-1)+1e-3*np.arange(N)/N; mk=np.zeros(N,bool); mk[np.argsort(r2)[:int(N*u/1.7)]]=True
        for m in range(M):
            w=np.where(mk,W[m],0); w[mk]-=w[mk].mean(); lo,hi=0.,2000.
            for _ in range(60): c=.5*(lo+hi); lo,hi=(c,hi) if sg.xmean(c*w,1,T)<u else (lo,c)
            W[m]=c*w
    tr=[]; mid=[]
    for c in range(8):                                                                 # 8 successive pieces: growth rate and one configuration after each
        o=epm.gchain(L,1,T,0.0,W,int(nu*N/8),5,int(rng.integers(1<<62)),al*N,lo=.88*u,hi=1.12*u,variant='OBc'); tr.append(o['lnrho'].mean()); mid.append(W[0].copy())
    return dict(drop=drop,seed=seed,ln=np.array(tr),conf=np.array(mid),rc=o['rc'])
if __name__=='__main__':
    out,npr,L,T,u,al,M,nu=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),int(sys.argv[7]),float(sys.argv[8]); epm.G2(L,64,'OBc'); t0=time.time()
    J=[(L,T,u,al,M,nu,100+i,bool(i%2)) for i in range(4)]
    with Pool(npr) as p: R=p.map(job,J,chunksize=1)
    np.savez_compressed(out,L=L,T=T,u=u,conf=np.array([r['conf'] for r in R]),drop=np.array([r['drop'] for r in R]),ln=np.array([r['ln'] for r in R]))
    for r in R: print('drop' if r['drop'] else 'hom ',r['rc'],np.round(r['ln'],4))
    print('%.0fs'%(time.time()-t0))
