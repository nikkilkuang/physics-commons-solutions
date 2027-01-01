"""Tensorial model: kernels and ctypes wrappers.
kernel(L,form,norm): form 'half': q_x q_y = 4 sin(qx/2) sin(qy/2) (exact projector); 'sin': q_x q_y = sin qx sin qy, i.e. 2 q_x q_y = '2 sin sin' of the paper;
 'lit': q_x q_y = 2 sin sin inserted literally; 'cs1' / 'cs2': diagonal elements from q_x^2, q_y^2 (= 2-2cos), only the cross element uses q_x q_y = sin sin / 2 sin sin.
 norm: 'raw' -> as printed, on-site element included (mean -1/2); 'one' -> whole kernel rescaled to mean on-site -1; 'mix' -> on-site element -1 (full local drop), off-site as printed."""
import ctypes as C, numpy as np, os
from numpy.ctypeslib import ndpointer as P
_l=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libtens.so')); f4=np.float32; f8=np.float64; i4=np.int32
_l.t_pers.restype=C.c_long; _l.t_pers.argtypes=[C.c_int,P(f4),C.c_double,P(f4),C.c_uint64,C.c_int,P(f8),P(f8)]
_l.t_ev.restype=C.c_double; _l.t_ev.argtypes=[C.c_int,P(f4),C.c_double,P(f4),C.c_uint64,C.c_long]
_l.t_K.argtypes=[C.c_int,P(f4),C.c_double,P(f4),C.c_uint64,C.c_double,C.c_long,P(i4)]
_l.t_tau.argtypes=[C.c_int,P(f4),C.c_double,P(f4),C.c_uint64,C.c_int,C.c_long,P(f8)]
_l.t_gchain.argtypes=[C.c_int,P(f4),C.c_int,C.c_double,C.c_double,C.c_int,C.c_long,C.c_int,C.c_double,C.c_int,C.c_double,C.c_double,C.c_double,C.c_double,P(f4),C.c_uint64,P(f8),P(f8),P(f8),C.c_void_p]
def fine(L,form,src):
    """2L x 2L grid, 4 fine source sites, response averaged over the 4 fine sites (as in ob_kernel for the scalar model); normalised to mean on-site -1 on the fine grid.
    src=1: unit source on each fine site"""
    g=kernel(2*L,form,'raw'); s=-0.5*(g[0][0,0]+g[2][0,0]); M=2*L; f=np.zeros((M,M)); f[:2,:2]=1.0; out=[]
    for G in g: H=np.fft.ifft2(np.fft.fft2(G/s)*np.fft.fft2(f)).real; out.append(0.25*(H+np.roll(H,-1,0)+np.roll(H,-1,1)+np.roll(np.roll(H,-1,0),-1,1))[::2,::2])
    return out
def kernel(L,form='sin',norm='one'):
    if norm=='fine': return fine(L,form,1)
    if norm=='fineraw': return [0.5*o for o in fine(L,form,1)]
    n=np.arange(-L//2+1,L//2+1); q=2*np.pi*n/L; qx,qy=np.meshgrid(q,q,indexing='ij'); x2,y2=2-2*np.cos(qx),2-2*np.cos(qy); q4=(x2+y2)**2
    xy={'half':4*np.sin(qx/2)*np.sin(qy/2)*((np.abs(n)!=L//2)[:,None]&(np.abs(n)!=L//2)[None,:]),'sin':np.sin(qx)*np.sin(qy),'lit':2*np.sin(qx)*np.sin(qy),'cs1':np.sin(qx)*np.sin(qy),'cs2':2*np.sin(qx)*np.sin(qy)}[form]
    with np.errstate(all='ignore'): a,b,c=-(x2-y2)**2/q4,-2*xy*(x2-y2)/q4,-4*(xy**2 if form in ('sin','lit') else x2*y2)/q4
    out=[]
    for g in (a,b,c):
        g=np.where(q4==0,0,g); full=np.zeros((L,L)); full[np.ix_(n%L,n%L)]=g; out.append(np.fft.ifft2(full).real)
    s=-0.5*(out[0][0,0]+out[2][0,0]) if norm=='one' else 1.0
    out=[o/s for o in out]
    if norm=='comp':                       # each component normalised separately: on-site response -1 for xx and xy, total stress conserved
        a0,c0=-out[0][0,0],-out[2][0,0]; out=[out[0]/a0,out[1]/np.sqrt(a0*c0),out[2]/c0]
    if norm=='comp5': a0,c0=-out[0][0,0],-out[2][0,0]; out=[out[0]/a0,2*out[1],out[2]/c0]                # cross element divided by the mean on-site value 1/2
    if norm=='xx': out=[o/-out[0][0,0] for o in out]
    if norm=='xy': out=[o/-out[2][0,0] for o in out]
    if norm=='mix2': out=[o*2 for o in out]; out[0][0,0]=out[2][0,0]=-1.0; out[1][0,0]=0.0     # off-site doubled, on-site exactly -1
    if norm=='mix': out[0][0,0]=out[2][0,0]=-1.0; out[1][0,0]=0.0
    return out
_c={}
def table(L,form='sin',norm='one'):
    k=(L,form,norm)
    if k not in _c: _c[k]=np.ascontiguousarray(np.stack([np.concatenate([o,o],1) for o in kernel(L,form,norm)]).astype(f4))
    return _c[k]
def SS(L): return (L*L+15)//16*16
def init(L,rng,scale=0.3):
    N,S=L*L,SS(L); w=np.zeros((5,S),f4)
    for a in (0,1): s=rng.normal(0,scale,(L,L)); s-=s.mean(0); s-=s.mean(1)[:,None]; w[a,:N]=s.ravel()
    th=rng.random(N)*2*np.pi; w[2,:N]=-np.sin(th); w[3,:N]=np.cos(th); w[4]=w[2]*w[0]+w[3]*w[1]; return w
def pers(L,T,w,seed,tg,ker): tg=np.asarray(tg,f8); p=np.zeros_like(tg); n=_l.t_pers(L,table(L,*ker),T,w.reshape(-1),seed,len(tg),tg,p); return n,p
def ev(L,T,w,seed,nev,ker): return _l.t_ev(L,table(L,*ker),T,w.reshape(-1),seed,nev)
def counts(L,T,w,seed,tw,nw,ker): K=np.zeros(nw,i4); _l.t_K(L,table(L,*ker),T,w.reshape(-1),seed,tw,nw,K); return K
_l3=None
def imp():
    """improved event proposals (tens3.c), used for nc<0: |nc| candidates"""
    global _l3
    if _l3 is None:
        I,D=C.c_int,C.c_double; _l3=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),os.environ.get('TENS3LIB','libtens3.so'))); _l3.t_gchain3.argtypes=[I,P(f4),I,D,D,I,C.c_long,I,D,D,I,P(f4),C.c_uint64,P(f8),P(f8),P(f8),P(f8)]; _l3.t_gchain3.restype=I
        _l3.t_gtime5.argtypes=[I,P(f4),D,D,D,I,C.c_void_p,I,P(f8),P(f8),I,P(f4),C.c_uint64,P(f8),P(np.int64),P(f8),P(f8)]; _l3.t_gtime5.restype=I
    return _l3
def set_b(b):
    """strength of the one-body part exp(-b sum_i h(|s_i|)) of the guide in t_gchain3 and t_gtime5 (tens3.c)"""
    l=imp(); l.t_setb.argtypes=[C.c_double]; l.t_setb(float(b))
def set_w(lo=0.0,hi=1e300):
    """restrict t_gchain3 to lo <= X <= hi"""
    l=imp(); l.t_setw.argtypes=[C.c_double,C.c_double]; l.t_setw(float(lo),float(hi))
NT=16
def set_q(q=None,m=0.25):
    """general one-body part of the guide, sum_i [q1(|s_i|)+q2(|p_i|)+q3(|c_i|)] (array 3 x 17: values at t=k/16, t=y/(y+2), y=|.|/m); None: off"""
    l=imp(); l.t_setq.argtypes=[P(f8),C.c_double]; l.t_setq(np.zeros(3*(NT+1)) if q is None else np.ascontiguousarray(q,f8).reshape(-1).copy(),float(m))
_ph=None
def phi(L,W,ker):
    """elastic energy Phi=-<s,G^+ s> of the configurations W (M x 5S)"""
    N,S=L*L,SS(L); g=np.stack([np.fft.fft2(t[:,:L]).real for t in table(L,*ker).reshape(3,L,2*L).astype(f8)]); m=np.array([[g[0],g[1]],[g[1],g[2]]]).transpose(2,3,0,1); P_=-np.linalg.pinv(m,rcond=1e-5,hermitian=True); w=W.reshape(W.shape[0],5,S)
    s=np.fft.fft2(w[:,:2,:N].reshape(-1,2,L,L).astype(f8)); return np.einsum('mapq,pqab,mbpq->m',s.conj(),P_,s).real/N
def set_phi(af,ph=None):
    """factor Phi^{-af} of the guide; ph: start values (array with one entry per walker, updated by gchain); None: off"""
    global _ph
    l=imp(); l.t_setphi.argtypes=[C.c_double,C.c_void_p]; _ph=None if ph is None else np.ascontiguousarray(ph,f8).copy(); l.t_setphi(float(af),None if ph is None else _ph.ctypes.data); return _ph
def set_b2(b=0.0):
    """further factor exp(-b Phi^2/(2N)) of the guide (gchain only): steeper guide at large stresses"""
    l=imp()
    if b or hasattr(l,'t_setb2'): l.t_setb2.argtypes=[C.c_double]; l.t_setb2(float(b))
_q=None
def load_q(T,c=1.0):
    """one-body part of the guide for temperature T (None: infinity) from data/guide_tensor.json, linear interpolation in 1/T, multiplied by c"""
    global _q
    if _q is None:
        import json; _q={0.0 if k=='inf' else 1/float(k):v for k,v in json.load(open(os.environ.get('TENSQ',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../data/guide_tensor.json')))).items()}
    b=0.0 if T is None else 1/T; K=sorted(_q); A=np.array([np.array(_q[k]['q']).ravel() for k in K]); q=np.array([np.interp(b,K,A[:,j]) for j in range(A.shape[1])]).reshape(3,NT+1); set_q(c*q,_q[K[0]]['m']); return q
def feat(L,mode,T,Ep,W,a,ker,nc,rep,seed):
    """for every configuration: ln of the local growth factor and weighted mean change of the 3 x 17 hat functions"""
    l=imp(); I,D=C.c_int,C.c_double; l.t_feat.argtypes=[I,P(f4),I,D,D,I,D,D,I,I,P(f4),C.c_uint64,P(f8),P(f8)]; M=W.shape[0]; lg=np.zeros(M); d=np.zeros((M,3*(NT+1))); l.t_feat(L,table(L,*ker),mode,T,Ep,M,a,0.0,nc,rep,np.ascontiguousarray(W,f4).reshape(-1),seed,lg,d.reshape(-1)); return lg,d
def gchain(L,mode,T,Ep,W,nst,nb,seed,a,ker,nc=12,pl=0.5,cw=2.0,lo=0.0,hi=1e30):
    M=W.shape[0]; lg=np.zeros(nb); ob=np.zeros((M,nb,4)); xf=np.zeros(M); nr=C.c_long(0); per=nst//nb
    if nc<0: lv=np.zeros(nb); rc=imp().t_gchain3(L,table(L,*ker),mode,T,Ep,M,nst,nb,a,0.0,-nc,W.reshape(-1),seed,lg,ob.reshape(-1),xf,lv); return dict(rc=rc,lnrho=lg/per,obs=ob.mean(0)/per,xf=xf,nres=0,lwv=lv)
    rc=_l.t_gchain(L,table(L,*ker),mode,T,Ep,M,nst,nb,a,nc,pl,cw,lo,hi,W.reshape(-1),seed,lg,ob.reshape(-1),xf,C.byref(nr)); return dict(rc=rc,lnrho=lg/per,obs=ob.mean(0)/per,xf=xf,nres=nr.value)
def tau(L,T,w,seed,nor,evmax,ker): t=np.zeros(nor); _l.t_tau(L,table(L,*ker),T,w.reshape(-1),seed,nor,evmax,t); return t
_l.t_gtime.argtypes=[C.c_int,P(f4),C.c_double,C.c_double,C.c_double,C.c_int,C.c_int,P(f8),C.c_int,C.c_double,C.c_double,P(f4),C.c_uint64,P(f8),P(np.int64),P(f8)]; _l.t_gtime.restype=C.c_int
def gtime(L,T,s,tobs,nb,W,seed,a,ker,nc=12,pl=0.5,cw=2.0):
    """guided cloning in real time (unit 1/r0); a = scalar or nb+1 guide exponents (a[0]=a[nb]=0 gives plain averages). returns cumulative ln E[e^{-sK}]+N r0 t, final K, X"""
    a=np.full(nb+1,float(a)) if np.ndim(a)==0 else np.ascontiguousarray(a,f8); M=W.shape[0]; lz=np.zeros(nb); K=np.zeros(M,np.int64); xf=np.zeros(M)
    rc=_l.t_gtime(L,table(L,*ker),T,s,tobs,nb,M,a,nc,pl,cw,W.reshape(-1),seed,lz,K,xf); return dict(rc=rc,lnZ=lz,K=K,X=xf)
_l2=None
def gtime2(L,T,s,tobs,nb,W,seed,a,x0,ker,nc=12,pl=0.5,cw=2.0,tg=None):
    """as guide2.gtime2: guide (X+x0)^{-a}, a and x0 with nb+1 entries (a[-1]=0); nc<0: improved proposals; returns ln Z+N r0 t, K, normalised log-weights, X"""
    global _l2
    if _l2 is None:
        _l2=C.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),'libtens2.so')); _l2.t_gtime2.argtypes=[C.c_int,P(f4),C.c_double,C.c_double,C.c_double,C.c_int,C.c_int,P(f8),P(f8),C.c_int,C.c_double,C.c_double,P(f4),C.c_uint64,P(f8),P(np.int64),P(f8),P(f8)]; _l2.t_gtime2.restype=C.c_int; _l2.t_gtime3.argtypes=_l2.t_gtime2.argtypes[:6]+[P(f8)]+_l2.t_gtime2.argtypes[6:]; _l2.t_gtime3.restype=C.c_int
    a,x0=(np.ascontiguousarray(np.broadcast_to(v,nb+1),f8).copy() for v in (a,x0)); M=W.shape[0]; lz=np.zeros(1); K=np.zeros(M,np.int64); lw=np.zeros(M); xf=np.zeros(M)
    if nc<0: g=None if tg is None else np.ascontiguousarray(tg,f8); rc=imp().t_gtime5(L,table(L,*ker),T,s,tobs,nb,None if g is None else g.ctypes.data,M,a,x0,-nc,W.reshape(-1),seed,lz,K,lw,xf); return dict(rc=rc,lnZ=float(lz[0]) if rc==0 else -1e300,K=K,lw=lw,X=xf)
    f,gr=(_l2.t_gtime2,()) if tg is None else (_l2.t_gtime3,(np.ascontiguousarray(tg,f8),)); rc=f(L,table(L,*ker),T,s,tobs,nb,*gr,M,a,x0,nc,pl,cw,W.reshape(-1),seed,lz,K,lw,xf); return dict(rc=rc,lnZ=float(lz[0]) if rc==0 else -1e300,K=K,lw=lw,X=xf)
_PM={}
def phi_matrix(L,ker):
    """N x N matrices (xx, xy, yy) of -G^+ (pseudo-inverse of the kernel): Phi = sum_ij s_i P(i-j) s_j"""
    if (L,ker) not in _PM:
        g=np.stack([np.fft.fft2(t[:,:L]).real for t in table(L,*ker).reshape(3,L,2*L).astype(f8)]); m=np.array([[g[0],g[1]],[g[1],g[2]]]).transpose(2,3,0,1); P_=-np.linalg.pinv(m,rcond=1e-5,hermitian=True); i=np.arange(L); d=(i[:,None]-i[None,:])%L; ix,iy=np.divmod(np.arange(L*L),L)
        _PM[(L,ker)]=np.ascontiguousarray(np.stack([np.fft.ifft2(P_[:,:,a,b]).real[d[ix][:,ix],d[iy][:,iy]] for a,b in ((0,0),(0,1),(1,1))]),f8).reshape(-1)
    return _PM[(L,ker)]
def gtime3(L,T,s,W,seed,tg,a,x0,af,ph0,cq,ker,nc=6):
    """guided cloning in real time with the complete guide (X+x0)^{-a} (Phi+ph0)^{-af} exp(-cq Q); all five with one value per block boundary tg (a = af = cq = 0 at the end); Q: one-body part of guide_tensor.json.  Returns as gtime2"""
    l=imp(); I,D=C.c_int,C.c_double; l.t_gtime6.argtypes=[I,P(f4),P(f8),D,D,I,P(f8),I]+[P(f8)]*6+[D,I,P(f4),C.c_uint64,P(f8),P(np.int64),P(f8),P(f8)]; l.t_gtime6.restype=I
    q=load_q(T); m=_q[sorted(_q)[0]]['m']; nb=len(tg)-1; v=[np.ascontiguousarray(np.broadcast_to(x,nb+1),f8).copy() for x in (tg,a,x0,af,ph0,cq)]; M=W.shape[0]; lz=np.zeros(1); K=np.zeros(M,np.int64); lw=np.zeros(M); xf=np.zeros(M)
    rc=l.t_gtime6(L,table(L,*ker),phi_matrix(L,ker),T,s,nb,v[0],M,v[1],v[2],v[3],v[4],v[5],np.ascontiguousarray(q,f8).reshape(-1).copy(),float(m),nc,W.reshape(-1),seed,lz,K,lw,xf); set_q(None); return dict(rc=rc,lnZ=float(lz[0]) if rc==0 else -1e300,K=K,lw=lw,X=xf)
