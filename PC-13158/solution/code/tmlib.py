"""Python wrapper + Lanczos for tm.c"""
import os
for _v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(_v,"4")
import ctypes, numpy as np, math
_d=os.path.dirname(os.path.abspath(__file__))
lib=ctypes.CDLL(os.path.join(_d,'libtm.so'))
lib.tm_new.restype=ctypes.c_void_p; lib.tm_new.argtypes=[ctypes.c_int]*4
lib.tm_free.argtypes=[ctypes.c_void_p]
lib.tm_dim.restype=ctypes.c_int64; lib.tm_dim.argtypes=[ctypes.c_void_p]
lib.tm_nV.restype=ctypes.c_int64; lib.tm_nV.argtypes=[ctypes.c_void_p]
_dp=np.ctypeslib.ndpointer(np.float64,flags='C'); _bp=np.ctypeslib.ndpointer(np.uint8,flags='C')
lib.tm_apply.argtypes=[ctypes.c_void_p,ctypes.c_double,ctypes.c_double,_dp,_dp,_dp]
lib.tm_info.argtypes=[ctypes.c_void_p,_bp,_bp,_bp,_bp]
lib.tm_open_apply.argtypes=[_dp,ctypes.c_int,ctypes.c_double,ctypes.c_double,ctypes.c_int,ctypes.c_int]

class TM:
    def __init__(s,L,K,P=1,nt=1):
        assert L%2==0
        s.L,s.K,s.P=L,K,P; s.h=lib.tm_new(L,K,P,nt); s.dim=lib.tm_dim(s.h); s.nV=lib.tm_nV(s.h); s.w=np.zeros(s.dim+1)
        s.last={}   # last eigenvectors for restarts
    def apply(s,xi,W,x,y=None):
        if y is None: y=np.empty(s.dim)
        lib.tm_apply(s.h,xi,W,x,y,s.w); return y
    def info(s):
        r=[np.zeros(s.dim,np.uint8) for _ in range(4)]; lib.tm_info(s.h,*r); return r
    def close(s):
        if s.h: lib.tm_free(s.h); s.h=None
    def __del__(s):
        try: s.close()
        except Exception: pass

def lanczos(tm,xi,W,npos,nneg,tol=1e-13,mmax=160,v0=None,seed=1,vectors=False,verbose=False,check=5):
    """Lanczos with full reorthogonalisation. Returns the npos largest and nneg most negative eigenvalues (and vectors)."""
    n=tm.dim; mmax=min(mmax,n)
    if v0 is None:
        rng=np.random.default_rng(seed); v0=rng.random(n)+0.05
    Q=np.empty((mmax+1,n)); al=[];be=[]
    Q[0]=v0/np.linalg.norm(v0); y=np.empty(n); done=False
    for j in range(mmax):
        tm.apply(xi,W,Q[j],y)
        aj=float(Q[j]@y); al.append(aj)
        y-=aj*Q[j]
        if j>0: y-=be[-1]*Q[j-1]
        c=Q[:j+1]@y; y-=c@Q[:j+1]
        b=float(np.linalg.norm(y)); 
        if b<0.5*np.linalg.norm(c): c=Q[:j+1]@y; y-=c@Q[:j+1]; b=float(np.linalg.norm(y))
        k=j+1
        if k%check==0 or k==mmax or b<1e-13*abs(al[0]) or k==n:
            e,s=np.linalg.eigh(np.diag(al)+np.diag(be,1)+np.diag(be,-1)) if k>1 else (np.array(al),np.ones((1,1)))
            np_=min(npos,k); nn_=min(nneg,k)
            idx=list(range(k-1,k-1-np_,-1))+list(range(nn_))
            res=np.array([abs(b*s[-1,i]) for i in idx]); top=e[-1]
            if verbose: print(k,e[idx],res/top)
            # eigenvalue error ~ res^2/gap ; require residual small enough
            if (k>=npos+nneg and np.all(res<tol**0.5*1e-1*top) and np.all(res**2/top**2<tol*1e-2)) or b<1e-13*abs(top) or k==n: done=True
            if done: break
        be.append(b); Q[j+1]=y/b
    evp=np.array([e[i] for i in idx[:np_]]); evn=np.array([e[i] for i in idx[np_:]])
    out=dict(pos=evp,neg=evn,res=res/top,k=k)
    if vectors:
        out['vec']=(s[:,idx].T)@Q[:k]
    return out
