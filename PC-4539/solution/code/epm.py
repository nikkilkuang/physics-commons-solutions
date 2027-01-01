import ctypes as C, numpy as np, os
from numpy.ctypeslib import ndpointer as P
_d=os.path.dirname(os.path.abspath(__file__))
_l=C.CDLL(os.path.join(_d,'libepm.so'))
f4=np.float32; f8=np.float64; i4=np.int32
_l.run_pers.restype=C.c_long
_l.run_pers.argtypes=[C.c_int,C.c_int,P(f4),C.c_double,P(f4),C.c_uint64,C.c_int,P(f8),P(f8),C.c_void_p]
_l.run_ev.restype=C.c_double
_l.run_ev.argtypes=[C.c_int,C.c_int,P(f4),C.c_double,P(f4),C.c_uint64,C.c_long,C.c_int,C.c_void_p]
_l.run_K.argtypes=[C.c_int,C.c_int,P(f4),C.c_double,P(f4),C.c_uint64,C.c_double,C.c_long,P(i4)]
_l.dmc.argtypes=[C.c_int,C.c_int,P(f4),C.c_double,C.c_double,C.c_int,C.c_int,C.c_double,P(f4),C.c_uint64,P(f8),C.c_void_p,C.c_void_p,C.c_void_p,C.c_void_p]
import kernel
_cache={}
def G2(L,npsi=64,variant='sym'):
    """doubled-column kernel table. variant: 'sym' (conserving, G00=-1), 'OB' (off-site values that give alpha=0.110138, G00 set to -1)"""
    key=(L,npsi,variant)
    if key not in _cache:
        cd=os.environ.get('EPM_CACHE',os.path.join(_d,'..','cache')); os.makedirs(cd,exist_ok=True); fn=os.path.join(cd,'G_%d_%d_%s.npy'%key)
        if os.path.exists(fn): T=np.load(fn)
        else:
            psi,K=kernel.table(L,npsi,'sym')
            if variant in ('OB','OBc'):      # OB: G00 forced to -1 (total stress not conserved); OBc: G00 as computed (conserving)
                for a,p in enumerate(psi):
                    K[a]=kernel.ob_kernel(L,p)
                    if variant=='OB': K[a][0,0]=-1
            T=np.concatenate([K,K],axis=2).astype(f4)
            np.save(fn+'.%d.npy'%os.getpid(),T); os.replace(fn+'.%d.npy'%os.getpid(),fn)      # atomic: several processes may do this at once
        _cache[key]=np.ascontiguousarray(T)
    return _cache[key]
def init_sigma(L,rng,scale=0.3):
    s=rng.normal(0,scale,(L,L)); s-=s.mean(0); s-=s.mean(1)[:,None]; return s.astype(f4).ravel()
def run_pers(L,T,sig,seed,tg,variant='sym',npsi=64):
    g=G2(L,npsi,variant); tg=np.asarray(tg,f8); p=np.zeros_like(tg); ce=np.zeros_like(tg)
    n=_l.run_pers(L,npsi,g,T,sig,seed,len(tg),tg,p,ce.ctypes.data); return n,p,ce
def run_ev(L,T,sig,seed,nev,variant='sym',npsi=64,nb=0):
    g=G2(L,npsi,variant); h=np.zeros(nb+1); t=_l.run_ev(L,npsi,g,T,sig,seed,nev,nb,h.ctypes.data if nb else None); return (t,h) if nb else t
def run_K(L,T,sig,seed,tw,nw,variant='sym',npsi=64):
    g=G2(L,npsi,variant); K=np.zeros(nw,i4); _l.run_K(L,npsi,g,T,sig,seed,tw,nw,K); return K
def dmc(L,beta,par,sig,nst,dt,seed,variant='sym',npsi=64,trace=True):
    """sig: (M,N) float32 walkers (modified in place). returns dict"""
    g=G2(L,npsi,variant); M=sig.shape[0]; lnW=np.zeros(nst); ef=np.zeros(nst)
    par_=np.zeros((nst,M),i4) if trace else None; K=np.zeros((nst,M),i4) if trace else None; Pi=np.zeros((nst,M),f4) if trace else None
    q=lambda a:a.ctypes.data if a is not None else None
    _l.dmc(L,npsi,g,beta,par,M,nst,dt,sig.reshape(-1),seed,lnW,q(par_),q(K),q(Pi),q(ef))
    return dict(lnW=lnW,parent=par_,K=K,P=Pi,eff=ef)
def lineage(o):
    """trace the ancestry of the final walkers; returns K and P time series (nst, M)"""
    nst,M=o['K'].shape; idx=np.arange(M); Kl=np.zeros((nst,M),i4); Pl=np.zeros((nst,M),f4)
    for st in range(nst-1,-1,-1):
        idx=o['parent'][st][idx]; Kl[st]=o['K'][st][idx]; Pl[st]=o['P'][st][idx]
    return Kl,Pl

_l.chain.argtypes=[C.c_int,C.c_int,P(f4),C.c_double,C.c_double,C.c_int,C.c_long,C.c_int,C.c_double,P(f4),C.c_uint64,P(f8),P(f8),P(f8),C.c_void_p]
def chain(L,beta,e,sig,nst,nb,seed,variant='OBc',npsi=64,thr=0.7):
    """event-chain cloning; returns ln rho per block, mean waiting time and mean |sigma| on the ancestry per block"""
    g=G2(L,npsi,variant); M=sig.shape[0]; lg=np.zeros(nb); a=np.zeros((M,nb)); b=np.zeros((M,nb)); nr=C.c_long(0); per=nst//nb
    _l.chain(L,npsi,g,beta,e,M,nst,nb,thr,sig.reshape(-1),seed,lg,a.reshape(-1),b.reshape(-1),C.byref(nr))
    return dict(lnrho=lg/per,tau=a.mean(0)/per,mstress=b.mean(0)/max(1,int(np.ceil(per/(L*L)))),nres=nr.value)

_l.gchain.argtypes=[C.c_int,C.c_int,P(f4),C.c_int,C.c_double,C.c_double,C.c_int,C.c_long,C.c_int,C.c_double,C.c_int,C.c_double,C.c_double,C.c_double,C.c_double,P(f4),C.c_uint64,P(f8),P(f8),P(f8),C.c_void_p]
_l.gchain.restype=C.c_int
def gchain(L,mode,T,Ep,sig,nst,nb,seed,a,nc=12,pl=0.5,cw=2.0,lo=0.0,hi=1e30,variant='OBc',npsi=64):
    """guided windowed event-chain cloning. returns ln rho~ per block (lambda=1/rho~), ancestry averages [tau, X/N, <|s|>, <s^2>] per block"""
    g=G2(L,npsi,variant); M=sig.shape[0]; lg=np.zeros(nb); ob=np.zeros((M,nb,4)); xf=np.zeros(M); nr=C.c_long(0); per=nst//nb
    rc=_l.gchain(L,npsi,g,mode,T,Ep,M,nst,nb,a,nc,pl,cw,lo,hi,sig.reshape(-1),seed,lg,ob.reshape(-1),xf,C.byref(nr))
    return dict(rc=rc,lnrho=lg/per,obs=ob.mean(0)/per,xf=xf,nres=nr.value)

_l.gtime.argtypes=[C.c_int,C.c_int,P(f4),C.c_double,C.c_double,C.c_double,C.c_int,C.c_int,P(f8),C.c_int,C.c_double,C.c_double,P(f4),C.c_uint64,P(f8),P(np.int64),P(f8),P(np.int64),P(i4)]
_l.gtime.restype=C.c_int
def gtime(L,T,s,tobs,nb,sig,seed,a,nc=12,pl=0.5,cw=2.0,variant='OBc',npsi=64):
    """guided cloning in real time (unit 1/r0), guide U=X^-a with a scalar or an array of nb+1 values (a[0]=a[nb]=0 gives plain averages).
    returns cumulative ln E[e^{-sK} U_t] + N r0 t per slice, final K and X, history of K, ancestors"""
    a=np.full(nb+1,float(a)) if np.ndim(a)==0 else np.ascontiguousarray(a,f8); assert len(a)==nb+1
    g=G2(L,npsi,variant); M=sig.shape[0]; lz=np.zeros(nb); K=np.zeros(M,np.int64); xf=np.zeros(M); kh=np.zeros((nb,M),np.int64); an=np.zeros((nb,M),i4)
    rc=_l.gtime(L,npsi,g,T,s,tobs,nb,M,a,nc,pl,cw,sig.reshape(-1),seed,lz,K,xf,kh.reshape(-1),an.reshape(-1)); return dict(rc=rc,lnZ=lz,K=K,X=xf,Kh=kh,anc=an)
