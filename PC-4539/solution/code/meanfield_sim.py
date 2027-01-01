"""Finite-N check of the mean-field saddle point (meanfield.py): guided event-chain cloning of N sites with uncorrelated kicks at e=0 (libmf.so = epm.c with -DMEANFIELD).
usage: meanfield_sim.py out.json nproc nseed "L:T:M:nu:alpha:u0" ...   (N=L*L; T=inf allowed)"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, ctypes as C
from numpy.ctypeslib import ndpointer as P
from multiprocessing import Pool
_l=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libmf.so')); f4,f8=np.float32,np.float64
_l.gchain.argtypes=[C.c_int,C.c_int,P(f4),C.c_int,C.c_double,C.c_double,C.c_int,C.c_long,C.c_int,C.c_double,C.c_int,C.c_double,C.c_double,C.c_double,C.c_double,P(f4),C.c_uint64,P(f8),P(f8),P(f8),C.c_void_p]; _l.gchain.restype=C.c_int
_l.mf_init.argtypes=[C.c_uint64,C.c_double,C.c_int]
J2=0.22028
def xmean(s,T): v=1-np.clip(1-np.abs(s),0,None)**1.5; return v.mean() if T is None else (T*np.expm1(v/T)).mean()
def job(a):
    L,T,M,nu,al,u0,seed,e=a; N=L*L; rng=np.random.default_rng(seed); mode=0 if T is None else 1; TT=1. if T is None else T; W=np.zeros((M,N),f4); t0=time.time()
    for m in range(M):
        s=rng.normal(size=N)*.4; s-=s.mean(); lo,hi=0.,50.
        for _ in range(40): c=.5*(lo+hi); lo,hi=(c,hi) if xmean(c*s,T)<u0 else (lo,c)
        W[m]=c*s
    G=np.zeros((1,L,2*L),f4); G[0,0,0]=-1; _l.mf_init(int(rng.integers(1<<62)),J2,N); nb=40; nst=int(nu*N); per=nst//nb; lg=np.zeros(nb); ob=np.zeros((M,nb,4)); xf=np.zeros(M); nr=C.c_long(0)
    rc=_l.gchain(L,1,G,mode,TT,e*N,M,nst,nb,al*N,12,.5,2.,0.,1e30,W.reshape(-1),int(rng.integers(1<<62)),lg,ob.reshape(-1),xf,C.byref(nr)); h=nb//3; lr=lg[h:]/per; o=ob.mean(0)[h:-5]/per
    return dict(L=L,T=T,M=M,nu=nu,alpha=al,u0=u0,seed=seed,e=e,rc=rc,lnrho=float(lr.mean()),err=float(lr[:len(lr)//3*3].reshape(-1,3).mean(1).std(ddof=1)/(len(lr)//3)**.5),kT=float(1/o[:,0].mean()),u=float(o[:,1].mean()),ms=float(o[:,2].mean()),sec=time.time()-t0)
if __name__=='__main__':
    out,npr,ns=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); J=[]
    for i,a in enumerate(sys.argv[4:]): q=a.split(':'); J+=[(int(q[0]),None if q[1]=='inf' else float(q[1]),int(q[2]),float(q[3]),float(q[4]),float(q[5]),1000*i+s,float(q[6]) if len(q)>6 else 0.) for s in range(ns)]
    J.sort(key=lambda j:-j[0]**4*j[2]*j[3]); R=[]
    with Pool(npr) as p:
        for r in p.imap_unordered(job,J): R.append(r); json.dump(R,open(out,'w'))
    for k in sorted({(r['T'] or 99,r['L'],r['M'],r['alpha'],r['u0'],r['e']) for r in R}):
        w=[r for r in R if (r['T'] or 99,r['L'],r['M'],r['alpha'],r['u0'],r['e'])==k]; f=lambda q:(np.mean([r[q] for r in w]),np.std([r[q] for r in w])/max(1,len(w)-1)**.5)
        print('T=%s N=%d M=%d alpha=%.2f u0=%.2f e=%.3f: ln rho=%.4f(%.0f) T k/r0=%.3f(%.0f) u=%.3f  %.0fs'%(k[0] if k[0]<99 else 'inf',k[1]**2,k[2],k[3],k[4],k[5],f('lnrho')[0],1e4*max(f('lnrho')[1],np.mean([r['err'] for r in w])/len(w)**.5),f('kT')[0],1e3*f('kT')[1],f('u')[0],np.mean([r['sec'] for r in w])))
