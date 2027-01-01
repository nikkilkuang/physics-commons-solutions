"""Tensorial model: trajectories localised near zero stress (as localised_slope.py for the scalar model).
Near zero stress the event chain at e=0 is scale invariant and independent of T: cost X=1.5 sum|p|, flat density 1/e of the release D, new angle uniform.  Lambda(alpha N) = growth factor per event of homogeneous functions of degree -alpha N
of the stresses; it does not depend on their shape.  Guide: X^{-a1 N} Phi^{-a2 N/2} exp(-b x .98 sum|s_i|/(X/N)), alpha=a1+a2, Phi = elastic energy (tens3.c).  ln rho_loc = min_alpha ln Lambda (ln Lambda is convex; at the minimum the mean drift v of N ln X per event vanishes).
First order in u=X/N, with p instead of sigma:  ln rho~(u) = ln rho_loc + (2/3)(A+B/T)u,  A=<|p_j|-D sgn p_j>/m+<sum p^2/sum|p|>/(4m),  B=(3/2)<|p_j|>/m-(3/4)<sum p^2/sum|p|>/m,  m=mean|p|.
A finite population lowers ln Lambda.  The first third of a run is dropped.
Program: loct.c.   usage: localised_tensor.py out.json nproc L:M:nu:a1:a2:b:seed [...]        localised_tensor.py table out.json [...]"""
import sys,os,json,time,ctypes as C; os.environ.setdefault('OMP_NUM_THREADS','1'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, tens
from multiprocessing import Pool
KER=('cs1','comp5'); f4,f8=np.float32,np.float64; P=lambda t:np.ctypeslib.ndpointer(t,flags='C')
_l=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),os.environ.get('LOCTLIB','libloct.so'))); _l.tloc.argtypes=[C.c_int,P(f4),C.c_int,C.c_long,C.c_int,C.c_double,C.c_int,C.c_double,C.c_double,P(f4),C.c_uint64,P(f8),P(f8),C.POINTER(C.c_long)]; _l.tloc.restype=C.c_int; _l.l_setb.argtypes=[C.c_double]; _l.l_setphi.argtypes=[C.c_double,C.c_void_p]
def init(L,M,rng):
    """random plastic strain, stress = G x strain: the stress lies in the range of the kernel, as for every history that starts from zero stress"""
    N,S=L*L,tens.SS(L); g=np.stack([np.fft.fft2(t[:,:L]).real for t in tens.table(L,*KER).reshape(3,L,2*L).astype(f8)]); W=np.zeros((M,5,S),f4); th=rng.random((M,N))*2*np.pi
    for m in range(M): e=np.fft.fft2(rng.normal(size=(2,L,L))); W[m,0,:N]=.3*np.fft.ifft2(g[0]*e[0]+g[1]*e[1]).real.ravel(); W[m,1,:N]=.3*np.fft.ifft2(g[1]*e[0]+g[2]*e[1]).real.ravel()
    W[:,2,:N]=-np.sin(th); W[:,3,:N]=np.cos(th); W[:,4]=W[:,2]*W[:,0]+W[:,3]*W[:,1]; return W.reshape(M,5*S)
def job(a):
    L,M,nu,a1,a2,b,seed=a; t0=time.time(); _l.l_setb(b); N=L*L; nb=45; rng=np.random.default_rng(seed); W=init(L,M,rng); ph=np.ascontiguousarray(tens.phi(L,W,KER)).copy(); _l.l_setphi(a2*N/2,ph.ctypes.data if a2 else None); lg=np.zeros(nb); ob=np.zeros((M,nb,4)); nr=C.c_long(0); per=int(nu*N)//nb
    _l.tloc(L,tens.table(L,*KER),M,per*nb,nb,a1*N,12,.6,1.0,W.reshape(-1),int(rng.integers(1<<62)),lg,ob.reshape(-1),C.byref(nr)); lr=lg/per; o=ob.mean(0)/per; h=nb//3; x=lr[h:]; bb=x.reshape(-1,3).mean(1); e=nb-4; A=o[:,0]-o[:,1]+o[:,2]/4; B=1.5*o[:,0]-.75*o[:,2]
    return dict(L=L,M=M,nu=nu,a1=a1,a2=a2,alpha=a1+a2,b=b,seed=seed,lnL=float(x.mean()),err=float(bb.std(ddof=1)/len(bb)**.5),v=float(o[h:e,3].mean()*N),A=float(A[h:e].mean()),B=float(B[h:e].mean()),bl=[round(float(q),4) for q in lr.reshape(9,-1).mean(1)],sec=time.time()-t0)
def table(R):
    print('| L | M | (α₁, α₂, b): log Λ(αN), drift |'); print('|---|---|---|')
    for L in sorted({r['L'] for r in R}):
        for M in sorted({r['M'] for r in R if r['L']==L}):
            v=sorted([r for r in R if r['L']==L and r['M']==M],key=lambda r:(round(r['alpha'],3),r['a1'])); print('| %d | %d | %s |'%(L,M,'; '.join('(%.2f, %.2f, %g) %.3f(%.0f), %.2f'%(r['a1'],r['a2'],r['b'],r['lnL'],max(1,1e3*r['err']),r['v']) for r in v)))
if __name__=='__main__':
    if sys.argv[1]=='table': table(sum([json.load(open(f)) for f in sys.argv[2:]],[])); sys.exit()
    J=[]; t0=time.time(); R=[]
    for w in sys.argv[3:]: L,M,nu,a1,a2,b,s=w.split(':'); J.append((int(L),int(M),float(nu),float(a1),float(a2),float(b),int(s)))
    for L in {j[0] for j in J}: tens.table(L,*KER)
    J.sort(key=lambda j:-j[0]**4*j[1]*j[2])
    with Pool(int(sys.argv[2])) as p:
        for r in p.imap_unordered(job,J,chunksize=1): R.append(r); json.dump(R,open(sys.argv[1],'w')); print('%5.0fs L=%d M=%d nu=%g a1=%.2f a2=%.2f b=%.2f: lnL=%.4f(%.0f) v=%.2f A=%.3f B=%.3f bl=%s %.0fs'%(time.time()-t0,r['L'],r['M'],r['nu'],r['a1'],r['a2'],r['b'],r['lnL'],1e4*r['err'],r['v'],r['A'],r['B'],r['bl'],r['sec']),flush=True)
