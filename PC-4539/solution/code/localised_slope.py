"""Is a trajectory localised near zero stress ever optimal?  One T-independent calculation (argument of an internal AI reviewer, the third; its report is not included).
Near zero stress the event chain at e=0 is scale invariant and does not depend on T: cost X=1.5 sum|sigma|, flat kick density 1/e.  Its growth rate is ln rho_loc = ln Lambda(N/2)
(exact symmetry Lambda(a)=Lambda(N-a), convexity).  To first order in u=X/N, trajectories confined at cost u have
   ln rho~(u) = ln rho_loc + (2/3)(A + B/T) u,
   A = <|sigma_j|-delta sgn sigma_j>/m + <sum sigma^2/sum|sigma|>/(4m),   B = (3/2)<|sigma_j|>/m - (3/4)<sum sigma^2/sum|sigma|>/m,   m=mean|sigma|,  j = yielding site, delta = kick,
with averages over the bulk of the localised biased chain.  A>0 and B>0: the localised state is a local MINIMUM of ln rho~(u) at every T.
Program: loc.c (rescaling to X=N after every event, guide exponent N/2, no walls).
usage: localised_slope.py out.json nproc nseed L:M:nu [L:M:nu ...]        localised_slope.py table out.json [out2.json ...]"""
import sys,os,json,time,ctypes as C; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, epm, scan_guided
from multiprocessing import Pool
f4,f8=np.float32,np.float64; P=lambda t:np.ctypeslib.ndpointer(t,flags='C')
_l=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libloc.so')); _l.gloc.argtypes=[C.c_int,C.c_int,P(f4),C.c_int,C.c_long,C.c_int,C.c_double,C.c_int,C.c_double,C.c_double,P(f4),C.c_uint64,P(f8),P(f8),C.POINTER(C.c_long)]; _l.gloc.restype=C.c_int
def run(L,M,nu,al,seed,nb=40,nc=12,variant='OBc'):
    N=L*L; rng=np.random.default_rng(seed); W=scan_guided.start(L,0,1.0,.3,M,rng,variant); lg=np.zeros(nb); ob=np.zeros((M,nb,4)); nr=C.c_long(0); nst=int(nu*N)//nb*nb; per=nst//nb
    _l.gloc(L,64,epm.G2(L,64,variant),M,nst,nb,al*N,nc,.6,1.0,W.reshape(-1),int(rng.integers(1<<62)),lg,ob.reshape(-1),C.byref(nr)); return lg/per,ob.mean(0)/per
def job(a):
    L,M,nu,al,seed=a; t0=time.time(); lr,o=run(L,M,nu,al,seed); nb=len(lr); h=nb//4; x=lr[h:]; b=x.reshape(-1,3).mean(1); e=nb-max(4,int(np.ceil(nb*5/nu)))                      # discard the first quarter; ancestry averages end 5N events before the end
    A=o[:,0]-o[:,1]+o[:,2]/4; B=1.5*o[:,0]-.75*o[:,2]
    return dict(L=L,M=M,nu=nu,alpha=al,seed=seed,lnL=float(x.mean()),err=float(b.std(ddof=1)/len(b)**.5),A=float(A[h:e].mean()),B=float(B[h:e].mean()),s1=float(o[h:e,0].mean()),d1=float(o[h:e,1].mean()),q=float(o[h:e,2].mean()),v=float(o[h:e,3].mean()*L*L),sec=time.time()-t0)
def table(R):
    print('| L | population M | log ρ̃_loc = log Λ(N/2) | A | B |'); print('|---|---|---|---|---|')
    for L in sorted({r['L'] for r in R}):
        for M in sorted({r['M'] for r in R if r['L']==L}):
            v=[r for r in R if r['L']==L and r['M']==M and r['alpha']==.5]; n=len(v); m=lambda k:np.mean([r[k] for r in v]); s=lambda k:np.std([r[k] for r in v],ddof=1)/n**.5 if n>1 else np.nan
            print('| %d | %d | %.4f(%.0f) | %.3f(%.0f) | %.3f(%.0f) |'%(L,M,m('lnL'),1e4*max(np.sqrt(np.sum([r['err']**2 for r in v]))/n,s('lnL')),m('A'),1e3*s('A'),m('B'),1e3*s('B')))
if __name__=='__main__':
    if sys.argv[1]=='table': table(sum([json.load(open(f)) for f in sys.argv[2:]],[])); sys.exit()
    out,npr,ns=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); S=[tuple(float(y) for y in x.split(':')) for x in sys.argv[4:]]; t0=time.time(); [epm.G2(int(s[0]),64,'OBc') for s in S]
    J=[(int(L),int(M),nu,.5,10000*i+r) for i,(L,M,nu) in enumerate(S) for r in range(ns)]; J.sort(key=lambda j:-j[0]**4*j[1]*j[2]); R=[]
    with Pool(npr) as p:
        for r in p.imap_unordered(job,J): R.append(r); json.dump(R,open(out,'w'))
    table(R); print('\n%.0fs'%(time.time()-t0))
