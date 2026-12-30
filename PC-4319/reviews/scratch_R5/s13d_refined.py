"""R5 script 13d: as s13_onehole.run, with knots refined where cut-offs act: [mu/2.. ] coarse, annulus r1..2r1, |x| in [1/2,1], and (for Theta) 4mu..8mu."""
import numpy as np, sympy as sp, pickle, sys
import scipy.linalg as sl
from scipy.interpolate import BSpline
from s13_onehole import background, chi_fun
def mesh(m,coarse,fine):
    r1=np.sqrt(m); t0,t1=np.log(m/2),np.log(2.)
    zones=[(np.log(4*m),np.log(8*m)),(np.log(r1),np.log(2*r1)),(np.log(.5),0.0)]
    pts=[t0]; cur=t0
    for a,b in zones:
        if a>cur+1e-9: pts+=list(np.linspace(cur,a,max(2,int(np.ceil((a-cur)*coarse))+1))[1:])
        a=max(a,cur); pts+=list(np.linspace(a,b,int(np.ceil((b-a)*fine))+1)[1:]); cur=b
    pts+=list(np.linspace(cur,t1,int(np.ceil((t1-cur)*coarse))+1)[1:]); return np.array(pts)
def run(l,par,m,nu,coarse,fine,deg,aug):
    co,names=pickle.load(open('oh_%d_%s.pkl'%(l,par),'rb')); sy=sp.symbols('n0 n1 n2 w0 w1 w2')
    lam=[[[sp.lambdify(sy,q,'numpy') for q in x] for x in row] for row in co]
    br=mesh(m,coarse,fine); kn=np.r_[[br[0]]*deg,br,[br[-1]]*deg]
    gx,gw=np.polynomial.legendre.leggauss(deg+3); T=(br[:-1,None]+(gx+1)/2*np.diff(br)[:,None]).ravel(); w_=(gw/2*np.diff(br)[:,None]).ravel()
    nb=len(kn)-deg-1; I=np.eye(nb); Bs=[np.nan_to_num(BSpline(kn,I,deg)(T))]+[np.nan_to_num(BSpline(kn,I,deg).derivative(k)(T)) for k in (1,2)]
    N,W,e=background(T,m); w=np.minimum(1,m+e); meas=np.sqrt(np.abs(N.v)*W.v/w*w_); L=l*(l+1)
    cw=dict(a=1,b=1,j=np.sqrt(2),i=np.sqrt(2*L),g=np.sqrt(L*(L-2)/2.) if L>2 else 1,p=np.sqrt(2*L),q=np.sqrt(2.*L*(L-2)) if L>2 else 1)
    n=len(names); M=len(T); K=np.zeros((n*M,n*nb)); B0=np.zeros((n*M,n*nb)); bg=(N.v,N.d,N.dd,W.v,W.d,W.dd)
    for r_ in range(n):
        for q in range(n):
            c2,c1,c0=[np.broadcast_to(np.asarray(f(*bg),float),T.shape) for f in lam[r_][q]]
            K[r_*M:(r_+1)*M,q*nb:(q+1)*nb]=(cw[names[r_]]*meas*w**(2-nu))[:,None]*(c2[:,None]*Bs[2]+c1[:,None]*Bs[1]+c0[:,None]*Bs[0])
        B0[r_*M:(r_+1)*M,r_*nb:(r_+1)*nb]=(cw[names[r_]]*meas*w**(-nu))[:,None]*Bs[0]
    sc=np.sqrt((B0**2).sum(0)); B0/=sc; K/=sc; R=np.linalg.qr(B0,mode='r'); KK=sl.solve_triangular(R.T,K.T,lower=True).T
    # reduce rows by QR to speed up the SVD
    RK=np.linalg.qr(KK,mode='r'); out=[np.linalg.svd(RK,compute_uv=False)[-2:][::-1]]
    if aug:
        mu=m; rr=W.v; f=1-2*mu/rr; ct=np.asarray(chi_fun(e/(4*mu))[0],float)
        th=dict(a=2*mu/rr**2,b=2*mu/rr**2,i=np.sqrt(np.maximum(f,0))*2*mu/rr**2,j=-2*mu/rr**2)
        Th=np.concatenate([cw[nm]*meas*w**(2-nu)*ct*th[nm] for nm in names]); Th/=np.linalg.norm(Th)
        lin=np.concatenate([((cw[nm]**2*np.abs(N.v)*W.v**3*w_*ct*th[nm])[:,None]*Bs[0]).sum(0) for nm in names])/sc
        lin=sl.solve_triangular(R.T,lin,lower=True); lin/=np.linalg.norm(lin)
        P=KK-np.outer(Th,Th@KK); Pk=np.linalg.qr(P,mode='r'); Z=sl.null_space(lin[None,:]); out.append(np.linalg.svd(Pk@Z,compute_uv=False)[-2:][::-1])
    return out,n*nb
if __name__=='__main__':
    l,par=int(sys.argv[1]),sys.argv[2]
    for m in (1e-3,1e-5,1e-7):
        for nu in (-0.5,-0.1):
            row=[]
            for (c,f,d) in ((5,20,6),(6,45,7),(8,80,8)):
                o,sz=run(l,par,m,nu,c,f,d,l==1 and par=='even'); row.append('[dim %d: %.3e'%(sz,o[0][0])+(', with lambda %.4f'%o[1][0] if len(o)>1 else '')+']')
            print('l=%d %s m=%.0e nu=%.1f '%(l,par,m,nu),' '.join(row),flush=True)
