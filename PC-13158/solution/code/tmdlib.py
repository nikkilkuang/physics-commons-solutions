"""Python wrapper for tmd.c (diagonal transfer matrix) + Arnoldi with two-sided Rayleigh quotients."""
import os
for _v in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(_v,"4")
import ctypes, numpy as np, math
_d=os.path.dirname(os.path.abspath(__file__)); lib=ctypes.CDLL(os.path.join(_d,'libtmd.so'))
vp=ctypes.c_void_p; ci=ctypes.c_int; cd=ctypes.c_double; i64=ctypes.c_int64
_dp=np.ctypeslib.ndpointer(np.float64,flags='C'); _bp=np.ctypeslib.ndpointer(np.uint8,flags='C'); _up=np.ctypeslib.ndpointer(np.uint32,flags='C')
lib.tmd_new.restype=vp; lib.tmd_new.argtypes=[ci]*4; lib.tmd_free.argtypes=[vp]; lib.tmd_dim.restype=i64; lib.tmd_dim.argtypes=[vp]
lib.tmd_apply.argtypes=[vp,cd,cd,_dp,_dp,_dp]; lib.tmd_info.argtypes=[vp,_bp,_bp]
lib.tmd_shiftmap.argtypes=[vp,vp,ci,_up]; lib.tmd_permute.argtypes=[_up,_dp,_dp,i64,ci]
lib.tmd_open_apply.argtypes=[_dp,ci,cd,cd,ci]
class VD:
    """symmetric one-row matrix V in the sector (K,P)"""
    def __init__(s,N,K,P,nt=1):
        s.N,s.K,s.P,s.nt=N,K,P,nt; s.h=lib.tmd_new(N,K,P,nt); s.dim=lib.tmd_dim(s.h); s.w=np.zeros(s.dim+1)
    def V(s,xi,W,x,y=None):
        if y is None: y=np.empty(s.dim)
        lib.tmd_apply(s.h,xi,W,x,y,s.w); return y
    def info(s):
        r=[np.zeros(s.dim,np.uint8) for _ in range(2)]; lib.tmd_info(s.h,*r); return r
    def close(s):
        if s.h: lib.tmd_free(s.h); s.h=None
    def __del__(s):
        try: s.close()
        except Exception: pass
def shiftmap(src,dst,d=1):
    m=np.empty(dst.dim,np.uint32); lib.tmd_shiftmap(src.h,dst.h,d,m); return m
def permute(m,x,nt=1):
    y=np.empty(len(m)); lib.tmd_permute(m,x,y,len(m),nt); return y
class OpK0:
    """Q = S V in the sector S^2=1, reflection P. Left eigenvector of Q is S x, so lam = x.Vx / x.Sx"""
    def __init__(s,N,P,nt=1):
        s.N=N; s.v=VD(N,0,P,nt); s.nt=nt; s.m=shiftmap(s.v,s.v,1); s.dim=s.v.dim
    def apply(s,xi,W,x): return permute(s.m,s.v.V(xi,W,x),s.nt)
    def rq(s,xi,W,x):
        vx=s.v.V(xi,W,x); sx=permute(s.m,x,s.nt); return float(x@vx)/float(x@sx)
    def close(s): s.v.close()
class OpKpi:
    """M = (S V S^-1) V in the sector S^2=-1, reflection P=+ (two rows). Left eigenvector is V x, so mu = Vx.Mx / Vx.x"""
    def __init__(s,N,nt=1):
        s.N=N; s.a=VD(N,1,1,nt); s.b=VD(N,1,-1,nt); s.nt=nt; s.ab=shiftmap(s.a,s.b,-1); s.ba=shiftmap(s.b,s.a,1); s.dim=s.a.dim
    def apply(s,xi,W,x): return permute(s.ba,s.b.V(xi,W,permute(s.ab,s.a.V(xi,W,x),s.nt)),s.nt)
    def rq(s,xi,W,x):
        vx=s.a.V(xi,W,x); mx=permute(s.ba,s.b.V(xi,W,permute(s.ab,vx,s.nt)),s.nt); return float(vx@mx)/float(vx@x)
    def close(s): s.a.close(); s.b.close()
def arnoldi(op,xi,W,want,mmax=120,tol=1e-9,v0=None,seed=3,check=4,verbose=False):
    """want: function(eigenvalues)->indices of desired Ritz values. Returns refined eigenvalues (two-sided RQ), vectors, residuals."""
    n=op.dim; mmax=min(mmax,n); rng=np.random.default_rng(seed)
    if v0 is None: v0=rng.random(n)+0.05
    Q=np.empty((mmax+1,n)); H=np.zeros((mmax+1,mmax)); Q[0]=v0/np.linalg.norm(v0)
    for j in range(mmax):
        y=op.apply(xi,W,Q[j])
        h=Q[:j+1]@y; y-=h@Q[:j+1]; h2=Q[:j+1]@y; y-=h2@Q[:j+1]; h+=h2
        b=float(np.linalg.norm(y)); H[:j+1,j]=h; H[j+1,j]=b; k=j+1; stop=(b<1e-13*abs(H[0,0])) or k==n
        if stop or k%check==0 or k==mmax:
            e,s=np.linalg.eig(H[:k,:k]); idx=want(e); s=s/np.linalg.norm(s,axis=0); res=np.abs(b*s[-1,idx]); top=np.abs(e).max()
            if verbose: print(k,e[idx],res/top)
            if stop or np.all(res<tol*top): break
        Q[j+1]=y/b
    out=[]; vec=[]
    for i in idx:
        z=s[:,i]
        if abs(e[i].imag)<1e-12*abs(e[i]): z=(z*np.conj(z[np.argmax(abs(z))])).real
        else: out.append(complex(e[i])); vec.append(None); continue
        x=z@Q[:k]; x/=np.linalg.norm(x); out.append(op.rq(xi,W,x)); vec.append(x)
    return dict(lam=out,vec=vec,ritz=e[idx],res=res/top,k=k)
