"""Test of the stationarity assumption for the localised state of the mean-field version (solution.md, Section 5.8): finite-N simulation of the scale-invariant chain
(cost 1.5 sum|sigma|, flat kick density 1/e, uncorrelated kicks of variance J2 d^2/N; loc.c with -DMEANFIELD) at the symmetric exponent (N+1)/2.  N -> infinity must give ln rho_loc = 0.4437.
usage: meanfield_loc.py out.json nproc nseed L:M:nu [L:M:nu ...] | meanfield_loc.py table out.json"""
import sys,os,json,time,ctypes as C; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from multiprocessing import Pool
f4,f8=np.float32,np.float64; P=lambda t:np.ctypeslib.ndpointer(t,flags='C'); J2=.22028
def job(a):
    L,M,nu,seed=a; l=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libmfloc.so')); l.gloc.argtypes=[C.c_int,C.c_int,P(f4),C.c_int,C.c_long,C.c_int,C.c_double,C.c_int,C.c_double,C.c_double,P(f4),C.c_uint64,P(f8),P(f8),C.POINTER(C.c_long)]; l.mf_init.argtypes=[C.c_uint64,C.c_double,C.c_int]
    N=L*L; rng=np.random.default_rng(seed); G=np.zeros((1,L,2*L),f4); G[0,0,0]=-1; l.mf_init(int(rng.integers(1<<62)),J2,N); W=rng.normal(size=(M,N)).astype(f4); nb=40; nst=int(nu*N)//nb*nb; lg=np.zeros(nb); ob=np.zeros((M,nb,4)); nr=C.c_long(0); t0=time.time()
    l.gloc(L,1,G,M,nst,nb,(N+1)/2,12,.6,1.0,W.reshape(-1),int(rng.integers(1<<62)),lg,ob.reshape(-1),C.byref(nr)); x=lg[10:]/(nst//nb); b=x.reshape(-1,3).mean(1); return dict(N=N,M=M,nu=nu,seed=seed,lnL=float(x.mean()),err=float(b.std(ddof=1)/len(b)**.5),sec=time.time()-t0)
def table(R):
    print('| N | population M | log Λ((N+1)/2) |'); print('|---|---|---|'); best=[]
    for N in sorted({r['N'] for r in R}):
        for M in sorted({r['M'] for r in R if r['N']==N}): v=[r for r in R if r['N']==N and r['M']==M]; m=np.mean([r['lnL'] for r in v]); e=max(np.sqrt(np.sum([r['err']**2 for r in v]))/len(v),np.std([r['lnL'] for r in v],ddof=1)/len(v)**.5 if len(v)>1 else 0); print('| %d | %d | %.4f(%.0f) |'%(N,M,m,max(1,1e4*e)))
        best.append((1/N,m,max(e,3e-4)))
    a=np.array(best); X=np.stack([np.ones(len(a)),a[:,0]],1)/a[:,2:]; Ci=np.linalg.inv(X.T@X); b=Ci@(X.T@(a[:,1]/a[:,2])); print('\nLinear in 1/N (largest M): N → ∞ %.4f(%.0f), slope %.2f'%(b[0],1e4*Ci[0,0]**.5,b[1]))
if __name__=='__main__':
    if sys.argv[1]=='table': table(json.load(open(sys.argv[2]))); sys.exit()
    out,npr,ns=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); J=[(int(x.split(':')[0]),int(x.split(':')[1]),float(x.split(':')[2]),1000*i+r) for i,x in enumerate(sys.argv[4:]) for r in range(ns)]; J.sort(key=lambda j:-j[0]**4*j[1]*j[2]); R=[]
    with Pool(npr) as p:
        for r in p.imap_unordered(job,J): R.append(r); json.dump(R,open(out,'w'))
    table(R)
