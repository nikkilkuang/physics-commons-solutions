import os
os.environ["OPENBLAS_NUM_THREADS"]="1"; os.environ["OMP_NUM_THREADS"]="1"
import ctypes, numpy as np, mpmath as mp
mp.mp.dps=60
lib=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),"tri.so"))
dp=np.ctypeslib.ndpointer(dtype=np.float64,flags="C"); ip=np.ctypeslib.ndpointer(dtype=np.int32,flags="C")
lib.setup.argtypes=[ctypes.c_int,ctypes.c_long,ip,ctypes.c_int,dp]; lib.setup.restype=None
lib.build.argtypes=[ctypes.c_int]; lib.build.restype=None
lib.get.argtypes=[ctypes.c_int,ctypes.c_long,ctypes.c_long,dp]; lib.get.restype=None
lib.table.argtypes=[ctypes.c_int,ctypes.c_int,ctypes.c_int,dp,ctypes.c_int,dp,dp]; lib.table.restype=None
lib.clear.restype=None
def consts(x):
    x=mp.mpf(x); q=mp.sqrt(x); a=mp.mpf(3)/(2*(1+x)); b=2*x+mp.mpf(1)/2-3*a*x
    return dict(x=x,q=q,a=a,b=b,c11=q*(1-a),c2=mp.mpf(1)/2-a*x)
def split3(v):
    v=mp.mpf(v); h=float(v); v-=h; m=float(v); v-=m; return [h,m,float(v)]
def split2(v):
    h=float(v); return h,float(v-h)
def setup(mode,n,ch,m_in,x):
    c=consts(x); par=np.array(sum([split3(v) for v in (c['x'],c['q'],c['c11'],c['c2'],c['b']/12,0,0,0)],[]))
    lib.setup(mode,n,np.array(ch,dtype=np.int32),m_in,par); return c
def get(s,i,j):
    o=np.zeros(3); lib.get(s,i,j,o); return mp.mpf(o[0])+mp.mpf(o[1])+mp.mpf(o[2])
def table(s,t,w1,w2):
    """w1,w2: lists of lists of mpf (eps index, level index)"""
    def pack(w):
        o=np.zeros((len(w),len(w[0]),2))
        for i,r in enumerate(w):
            for j,v in enumerate(r):
                if v!=0: o[i,j]=split2(v)
        return o.ravel()
    out=np.zeros(3*len(w1)*len(w2)); lib.table(s,t,len(w1),pack(w1),len(w2),pack(w2),out)
    out=out.reshape(len(w1),len(w2),3)
    return [[mp.mpf(out[i,j,0])+mp.mpf(out[i,j,1])+mp.mpf(out[i,j,2]) for j in range(len(w2))] for i in range(len(w1))]
