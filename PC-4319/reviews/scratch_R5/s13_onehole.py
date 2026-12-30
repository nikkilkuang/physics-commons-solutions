"""R5 script 13b: weighted L^2 lower bound of L on type-l tensors for the glued metric with one hole at the origin (Section 5 with R=0,c=0), m->0.
 sigma_min = min ||w^{2-nu} L u|| / ||w^{-nu} u||, measure N W/w dt.  For l=1 also with lambda*Theta and <u,Theta>=0."""
import numpy as np, sympy as sp, pickle, sys
from scipy.interpolate import BSpline
from glue import chi_fun
class J1:  # 1D 2-jets
    def __init__(s,v,d,dd): s.v,s.d,s.dd=v,d,dd
    def _c(s,o): return o if isinstance(o,J1) else J1(np.full_like(s.v,o),0*s.v,0*s.v)
    def __add__(s,o): o=s._c(o); return J1(s.v+o.v,s.d+o.d,s.dd+o.dd)
    __radd__=__add__
    def __neg__(s): return J1(-s.v,-s.d,-s.dd)
    def __sub__(s,o): return s+(-s._c(o))
    def __rsub__(s,o): return s._c(o)-s
    def __mul__(s,o): o=s._c(o); return J1(s.v*o.v,s.d*o.v+s.v*o.d,s.dd*o.v+2*s.d*o.d+s.v*o.dd)
    __rmul__=__mul__
    def fn(s,a,b,c): return J1(a,b*s.d,c*s.d**2+b*s.dd)
    def pow(s,p): return s.fn(s.v**p,p*s.v**(p-1.),p*(p-1.)*s.v**(p-2.))
    def __truediv__(s,o): return s*s._c(o).pow(-1.)
def background(t,m):
    e=np.exp(t); rho=J1(e,e,e); H=0.5*rho.pow(-1.); mu=m
    Nin=(1-mu*H)/(1+mu*H); Uin=(1+mu*H).pow(4.)
    c0=(2*rho); chi0=c0.fn(*[np.asarray(q,float) for q in chi_fun(c0.v)])
    psi=1+mu*(chi0*H); phi=1-mu*(chi0*H); Phi=1+0.25*rho*rho; N0=(1-0.25*rho*rho)/Phi
    Nout=N0*phi/psi; Uout=psi.pow(4.)*Phi.pow(-2.)
    r1=np.sqrt(m); ca=(1/r1)*rho; ch=ca.fn(*[np.asarray(q,float) for q in chi_fun(ca.v)])
    inn=e<=r1*1.0000001; out=e>=2*r1
    N2=ch*(Nin*Nin)+(1-ch)*(Nout*Nout); U=ch*Uin+(1-ch)*Uout
    N=N2.pow(.5); W=U.pow(.5)*rho
    return N,W,e
def run(l,par,m,nu,nper=7.0,deg=6,aug=False,vecs=False):
    co,names=pickle.load(open('oh_%d_%s.pkl'%(l,par),'rb')); sy=sp.symbols('n0 n1 n2 w0 w1 w2')
    lam=[[[sp.lambdify(sy,q,'numpy') for q in x] for x in row] for row in co]
    t0,t1=np.log(m/2),np.log(2.); ne=int(np.ceil((t1-t0)*nper)); br=np.linspace(t0,t1,ne+1); kn=np.r_[[t0]*deg,br,[t1]*deg]
    gx,gw=np.polynomial.legendre.leggauss(deg+3); T=(br[:-1,None]+(gx+1)/2*np.diff(br)[:,None]).ravel(); w_=(gw/2*np.diff(br)[:,None]).ravel()
    nb=len(kn)-deg-1; Bs=[np.nan_to_num(BSpline(kn,np.eye(nb),deg).derivative(k)(T) if k else BSpline(kn,np.eye(nb),deg)(T)) for k in (0,1,2)]
    N,W,e=background(T,m); w=np.minimum(1,m+e); meas=np.sqrt(np.abs(N.v)*W.v/w*w_)
    L=l*(l+1); cw=dict(a=1,b=1,j=np.sqrt(2),i=np.sqrt(2*L),g=np.sqrt(L*(L-2)/2.),p=np.sqrt(2*L),q=np.sqrt(2.*L*(L-2)) if L>2 else 1)
    n=len(names); M=len(T); K=np.zeros((n*M,n*nb)); B0=np.zeros((n*M,n*nb)); bg=(N.v,N.d,N.dd,W.v,W.d,W.dd)
    for r_ in range(n):
        for q in range(n):
            c2,c1,c0=[np.broadcast_to(np.asarray(f(*bg),float),T.shape) for f in lam[r_][q]]
            K[r_*M:(r_+1)*M,q*nb:(q+1)*nb]=(cw[names[r_]]*meas*w**(2-nu))[:,None]*(c2[:,None]*Bs[2]+c1[:,None]*Bs[1]+c0[:,None]*Bs[0])
        B0[r_*M:(r_+1)*M,r_*nb:(r_+1)*nb]=(cw[names[r_]]*meas*w**(-nu))[:,None]*Bs[0]
    # rescale columns for conditioning, then orthonormalise
    sc=np.sqrt((B0**2).sum(0)); B0/=sc; K/=sc
    Q,R=np.linalg.qr(B0); 
    import scipy.linalg as sl
    KK=sl.solve_triangular(R.T,K.T,lower=True).T
    res=[np.linalg.svd(KK,compute_uv=False)[-3:][::-1]]
    if aug:
        mu=m; rr=W.v; f=1-2*mu/rr; ct=np.asarray(chi_fun(e/(4*mu))[0],float); in_=e<=8*mu
        th=dict(a=2*mu/rr**2,b=2*mu/rr**2,i=np.sqrt(np.maximum(f,0))*2*mu/rr**2,j=-2*mu/rr**2)
        Th=np.concatenate([cw[nm]*meas*w**(2-nu)*ct*th[nm] for nm in names]); Th/=np.linalg.norm(Th)
        # <u,Theta> = int N W^3 sum cw^2 u th dt
        lin=np.concatenate([((cw[nm]**2*np.abs(N.v)*W.v**3*w_*ct*th[nm])[:,None]*Bs[0]).sum(0) for nm in names])/sc
        lin=sl.solve_triangular(R.T,lin,lower=True); lin/=np.linalg.norm(lin)
        P=KK-np.outer(Th,Th@KK)
        # restrict to lin^perp
        Z=sl.null_space(lin[None,:]); res.append(np.linalg.svd(P@Z,compute_uv=False)[-3:][::-1])
    return res
if __name__=='__main__':
    for nu in (-0.5,-0.1):
        for (l,par) in [(0,'even'),(1,'even'),(1,'odd'),(2,'even'),(2,'odd'),(3,'even'),(3,'odd')]:
            row=[]
            for m in (1e-2,1e-3,1e-4,1e-6,1e-8,1e-10):
                r_=run(l,par,m,nu,aug=(l==1 and par=='even'))
                row.append('%.0e:%s'%(m,np.array2string(r_[0][:2],precision=3))+(' with lambda:%s'%np.array2string(r_[1][:1],precision=3) if len(r_)>1 else ''))
            print('nu=%.1f l=%d %s '%(nu,l,par),' | '.join(row),flush=True)
