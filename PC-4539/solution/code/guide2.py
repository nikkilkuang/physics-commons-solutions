"""Cloning with the guide U=(X+x0)^{-a} exp(-lam sum_i q(|sigma_i|/m)) (guide2.c): event chain (gchain2) and real time (gtime2).  nc<0: improved event proposals."""
import json
import ctypes as C, numpy as np, os, epm
from numpy.ctypeslib import ndpointer as P
_l=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),os.environ.get('GUIDE2LIB','libguide2.so'))); f4=np.float32; f8=np.float64; D=C.c_double; I=C.c_int
_l.gchain2.argtypes=[I,I,P(f4),I,D,D,I,C.c_long,I,D,D,D,I,D,D,P(f4),C.c_uint64,P(f8),P(f8),P(f8),P(f8)]; _l.gchain2.restype=I
_l.gtime2.argtypes=[I,I,P(f4),D,D,D,I,I,P(f8),P(f8),P(f8),I,D,D,P(f4),C.c_uint64,P(f8),P(np.int64),P(f8),P(f8),C.c_void_p]; _l.gtime2.restype=I
_l.gtime3.argtypes=_l.gtime2.argtypes[:7]+[P(f8)]+_l.gtime2.argtypes[7:]; _l.gtime3.restype=I
def gchain2(L,mode,T,Ep,sig,nst,nb,seed,a,x0=0.0,lam=0.0,nc=12,pl=0.5,cw=2.0,variant='OBc',npsi=64):
    g=epm.G2(L,npsi,variant); M=sig.shape[0]; lg=np.zeros(nb); ob=np.zeros((M,nb,4)); xf=np.zeros(M); lv=np.zeros(nb); per=nst//nb
    rc=_l.gchain2(L,npsi,g,mode,T,Ep,M,nst,nb,a,x0,lam,nc,pl,cw,sig.reshape(-1),seed,lg,ob.reshape(-1),xf,lv); return dict(rc=rc,lnrho=lg/per,obs=ob.mean(0)/per,xf=xf,lwv=lv)
def gtime2(L,T,s,tobs,nb,sig,seed,a,x0,lam,nc=12,pl=0.5,cw=2.0,variant='OBc',npsi=64,hist=False,tg=None):
    """a,x0,lam: arrays with nb+1 entries (the guide must be 1 at the end: a[-1]=0, lam[-1]=0); tg: block boundaries (nb+1 entries), default uniform.  returns ln Z+N r0 t, K, normalised log-weights, X, history of K"""
    a,x0,lam=(np.ascontiguousarray(np.broadcast_to(v,nb+1),f8).copy() for v in (a,x0,lam)); lam[-1]=0; g=epm.G2(L,npsi,variant); M=sig.shape[0]; lz=np.zeros(1); K=np.zeros(M,np.int64); lw=np.zeros(M); xf=np.zeros(M); kh=np.zeros((nb,M),np.int32) if hist else None
    f,gr=(_l.gtime2,()) if tg is None else (_l.gtime3,(np.ascontiguousarray(tg,f8),)); rc=f(L,npsi,g,T,s,tobs,nb,*gr,M,a,x0,lam,nc,pl,cw,sig.reshape(-1),seed,lz,K,lw,xf,kh.ctypes.data if hist else None); return dict(rc=rc,lnZ=float(lz[0]) if rc==0 else -1e300,K=K,lw=lw,X=xf,Kh=kh)

NT=16; _l.set_q.argtypes=[P(f8),D]; _l.gfeat.argtypes=[I,I,P(f4),I,D,D,I,D,D,D,I,I,P(f4),C.c_uint64,P(f8),P(f8)]
def set_q(q,m=0.25): _l.set_q(np.ascontiguousarray(q,f8),m)
def feat(L,mode,T,Ep,W,a,x0,lam,nc,rep,seed,variant='OBc',npsi=64):
    """for every configuration: ln of the local growth factor and weighted mean change of the hat functions (nodes t=k/16)"""
    M=W.shape[0]; lg=np.zeros(M); d=np.zeros((M,NT+1)); _l.gfeat(L,npsi,epm.G2(L,npsi,variant),mode,T,Ep,M,a,x0,lam,nc,rep,np.ascontiguousarray(W,f4).reshape(-1),seed,lg,d.reshape(-1)); return lg,d
_q=None
def load_q(T):
    """one-body part of the guide for temperature T (None: infinity) from data/guide_q.json, linear interpolation in 1/T"""
    global _q
    if _q is None: _q={0.0 if k=='inf' else 1/float(k):v for k,v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/guide_q.json'))).items()}
    b=0.0 if T is None else 1/T; K=sorted(_q); A=np.array([_q[k]['q'] for k in K]); q=np.array([np.interp(b,K,A[:,j]) for j in range(NT+1)]); set_q(q,_q[K[0]]['m']); return q
