"""Galerkin test of Lemma A.2: smallest generalized eigenvalues of ||T_0 y||^2_{L^2_psi} against ||y||^2_{L^2_psi} on the document's annulus
(r_a=1.801, r_b=22, m=1, a=3/5, psi=exp(-1/x), phi=x^2), azimuthal mode m.  u = psi*y, variable sigma with dr = x^2 dsigma, cubic Hermite in sigma
with u=u'=0 at the truncation x = xmin (conforming: extension by zero), spherical-harmonic type basis in angle."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','2')
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla, sys, time
from numpy.polynomial import polynomial as Pn
# ---------- vectorized 2-variable truncated series ----------
class VR:
    def __init__(s,D,np_): 
        s.D=D;s.mon=[(i,j) for i in range(D+1) for j in range(D+1-i)];s.idx={m:n for n,m in enumerate(s.mon)};s.n=len(s.mon);s.np=np_
        s.pr=[(a,b,s.idx[(m[0]+q[0],m[1]+q[1])]) for a,m in enumerate(s.mon) for b,q in enumerate(s.mon) if m[0]+q[0]+m[1]+q[1]<=D]
        s.T=0
    def const(s,c):
        v=np.zeros((s.n,s.np));v[s.idx[(0,0)]]=c;return VS(s,v)
    def var(s,ax,x0):
        v=np.zeros((s.n,s.np));v[s.idx[(0,0)]]=x0;v[s.idx[(1,0) if ax==0 else (0,1)]]=1;return VS(s,v)
class VS:
    __array_priority__=100
    def __init__(s,R,v): s.R,s.v=R,v
    def _c(s,o): return o if isinstance(o,VS) else s.R.const(o)
    def __add__(s,o): return VS(s.R,s.v+s._c(o).v)
    __radd__=__add__
    def __neg__(s): return VS(s.R,-s.v)
    def __sub__(s,o): return VS(s.R,s.v-s._c(o).v)
    def __rsub__(s,o): return VS(s.R,s._c(o).v-s.v)
    def __mul__(s,o):
        if not isinstance(o,VS): return VS(s.R,s.v*o)
        w=np.zeros_like(s.v)
        for a,b,c in s.R.pr: w[c]+=s.v[a]*o.v[b]
        return VS(s.R,w)
    __rmul__=__mul__
    def inv(s):
        a0=s.v[0];n=s*(1/a0)-1.0;r=s.R.const(1.0);p=s.R.const(1.0)
        for k in range(s.R.D): p=p*(-n);r=r+p
        return r*(1/a0)
    def __truediv__(s,o): return s*o.inv() if isinstance(o,VS) else s*(1.0/o)
    def __rtruediv__(s,o): return s._c(o)*s.inv()
    def pw(s,al):
        a0=s.v[0];n=s*(1/a0)-1.0;r=s.R.const(1.0);p=s.R.const(1.0);c=1.0
        for k in range(1,s.R.D+1): c=c*(al-k+1)/k;p=p*n;r=r+p*c
        return r*(a0**al)
    def d(s,ax):
        w=np.zeros_like(s.v)
        if ax<2:
            for a,m in enumerate(s.R.mon):
                if m[ax]>0:
                    q=list(m);q[ax]-=1;w[s.R.idx[tuple(q)]]=s.v[a]*m[ax]
        return VS(s.R,w)
    @property
    def val(s): return s.v[0]
import ts
r3=range(3)
def geometry(r0,z0,m=1.0,a=0.6):
    R=VR(3,len(r0));r=R.var(0,r0);z=R.var(1,z0)
    Sg=r*r+a*a*(z*z);De=r*r-2*m*r+a*a;D=(r*r+a*a)*Sg+2*m*a*a*(r*(1-z*z))
    A1=Sg/De;A2=Sg/(1-z*z);X2=D*(1-z*z)/Sg;be=-2*m*a*(r/D);N=(Sg*De/D).pw(0.5);O=R.const(0.0)
    g=[[A1,O,O],[O,A2,O],[O,O,X2]];Kr=-0.5*(X2*be.d(0)/N);Kz=-0.5*(X2*be.d(1)/N);K=[[O,O,Kr],[O,O,Kz],[Kr,Kz,O]]
    G=ts.Geo(g);DK=G.cd2(K)
    V=lambda f:f.val
    out=dict(g=np.array([[V(g[i][j]) for j in r3] for i in r3]),gi=np.array([[V(G.gi[i][j]) for j in r3] for i in r3]),
      Gam=np.array([[[V(G.G[k][i][j]) for j in r3] for i in r3] for k in r3]),K=np.array([[V(K[i][j]) for j in r3] for i in r3]),
      DK=np.array([[[V(DK[k][i][j]) for j in r3] for i in r3] for k in r3]),Ric=np.array([[V(G.Ric[i][j]) for j in r3] for i in r3]),
      dg=np.array([[[V(G.dg[i][j][k]) for k in r3] for j in r3] for i in r3]),sq=V(G.sq),N=V(N),be=V(be))
    return out
# ---------- defining function x(r): x = s for s<=1/4, smooth, constant 0.45 for s>=0.65 ----------
def S5(t): t=np.clip(t,0,1);return t**4*(35-84*t+70*t**2-20*t**3)
def dS5(t): 
    tt=np.clip(t,0,1);return 140*tt**3*(1-tt)**3
def IS5(t):
    tt=np.clip(t,0,1);I=7*tt**5-14*tt**6+10*tt**7-2.5*tt**8;return I+np.maximum(t-1,0)
def hfun(s): t=(s-0.25)/0.4;return np.where(s<0.25,s,s-0.4*IS5(t)),np.where(s<0.25,1.0,1-S5(t)),np.where(s<0.25,0.0,-dS5(t)/0.4)
RA,RB=1.801,22.0
def xfun(r):
    m=0.5*(RA+RB);L=hfun(r-RA);Rr=hfun(RB-r);c=r<m
    return np.where(c,L[0],Rr[0]),np.where(c,L[1],-Rr[1]),np.where(c,L[2],Rr[2])
def make_grid(xmin,h):
    # integrate dr/dsigma = x^2 with RK4 on a fine grid, starting from r_a+xmin
    n=16;r=[RA+xmin];hs=h/n
    f=lambda q:float(xfun(np.array(q))[0])**2
    while r[-1]<RB-xmin:
        q=r[-1];k1=f(q);k2=f(q+hs*k1/2);k3=f(q+hs*k2/2);k4=f(q+hs*k3);r.append(q+hs*(k1+2*k2+2*k3+k4)/6)
    r=np.array(r);ne=(len(r)-1)//n
    return r,n,ne,hs
def legendre_basis(m,lmin,lmax,z):
    """orthonormal-ish functions (1-z^2)^{m/2} q_l(z), values and first two z-derivatives"""
    from scipy.special import eval_gegenbauer
    out=[]
    for l in range(lmin,lmax+1):
        k=l-m;al=m+0.5
        q=eval_gegenbauer(k,al,z);q1=2*al*eval_gegenbauer(k-1,al+1,z) if k>0 else 0*z;q2=4*al*(al+1)*eval_gegenbauer(k-2,al+2,z) if k>1 else 0*z
        w=(1-z*z)**(m/2.0);w1=-m*z*(1-z*z)**(m/2.0-1) if m>0 else 0*z
        w2=(-m*(1-z*z)**(m/2.0-1)+m*(m-2)*z*z*(1-z*z)**(m/2.0-2)) if m>0 else 0*z
        f=w*q;f1=w1*q+w*q1;f2=w2*q+2*w1*q1+w*q2
        c=1/np.sqrt(np.max(f*f)+1e-300);out.append((f*c,f1*c,f2*c))
    return out
def assemble(m,lmax,xmin,h,nz=14,p=6,ng=8,chunk=64):
    from scipy.interpolate import CubicHermiteSpline,BSpline
    r,n,ne,hs=make_grid(xmin,h)
    zq,wz=np.polynomial.legendre.leggauss(nz)
    xg,wg=np.polynomial.legendre.leggauss(ng);tg=0.5*(xg+1);wg=wg*0.5*h
    spl=CubicHermiteSpline(np.arange(len(r))*hs,r,xfun(r)[0]**2)
    lo=max(m,0);lo1=max(m,1)
    BN=legendre_basis(m,lo,lmax,zq);BA=legendre_basis(m,lo1,lmax,zq)
    basis=[('N',b) for b in BN]+[('R',b) for b in BN]+[('A',b) for b in BA]+[('C',b) for b in BA]
    nb=len(basis);im=1j*m;ndof=(p+1)*nb
    H0=np.zeros((p+1,ng));H1=np.zeros((p+1,ng));H2=np.zeros((p+1,ng))
    for a in range(p+1):
        b_=BSpline.basis_element(np.arange(a-p,a+2,dtype=float),extrapolate=False)
        H0[a]=b_(tg);H1[a]=b_.derivative(1)(tg)/h;H2[a]=b_.derivative(2)(tg)/h**2
    loc=[(b,a) for b in range(nb) for a in range(p+1)]
    pairs=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)];wt=np.sqrt(np.array([1,2,2,1,2,1.0]))
    ty=float if m==0 else complex
    I,Jm,VA,VB=[],[],[],[]
    ein=lambda s_,*a:np.einsum(s_,*a,optimize=True)
    for c0 in range(0,ne,chunk):
        els=np.arange(c0,min(ne,c0+chunk));nc=len(els)
        Rq=spl((els[:,None]+tg[None,:])*h).ravel();x,x1,x2=xfun(Rq)
        rr=np.repeat(Rq,nz);zz=np.tile(zq,len(Rq));P=len(rr);geo=geometry(rr,zz)
        xx=np.repeat(x,nz);xx1=np.repeat(x1,nz);xx2=np.repeat(x2,nz);ph=xx*xx
        g,gi,Gam,K,DK,Ric,dg,sq=[geo[k] for k in ('g','gi','Gam','K','DK','Ric','dg','sq')]
        e=1/np.sqrt(np.array([g[i,i] for i in r3]))
        Ku=ein('lap,aip->lip',gi,K);Kuu=ein('iap,jbp,abp->ijp',gi,gi,K);dK=ein('qap,lbp,qabp->lp',gi,gi,DK);trK=ein('ijp,ijp->p',gi,K);KK=ein('lip,jlp->ijp',Ku,K)
        feat=np.zeros((ndof,16,P),ty);ang=lambda f:np.tile(f,len(Rq));gidx=np.tile(np.repeat(np.arange(ng),nz),nc);s2=1-zz*zz
        for b,(typ,(f,f1,f2)) in enumerate(basis):
            f,f1,f2=ang(f),ang(f1),ang(f2)
            Yv=np.zeros((3,P),complex);Yz=np.zeros((3,P),complex);Nv=np.zeros(P,complex);Nz=np.zeros(P,complex);Nzz=np.zeros(P,complex)
            if typ=='N': Nv=f+0j;Nz=f1+0j;Nzz=f2+0j
            elif typ=='R':
                er=e[0];er_r=-0.5*er**3*dg[0,0,0];er_z=-0.5*er**3*dg[0,0,1];Yv[0]=f*er;Yz[0]=f1*er+f*er_z
            elif typ=='A': Yv[1]=s2*f1;Yz[1]=s2*f2-2*zz*f1;Yv[2]=im*f/s2;Yz[2]=im*(f1/s2+2*zz*f/s2**2)
            else: Yv[1]=im*f;Yz[1]=im*f1;Yv[2]=-f1;Yz[2]=-f2
            for a in range(p+1):
                u0=H0[a][gidx];u1=H1[a][gidx];u2=H2[a][gidx]
                d0=u0;d1=u1-xx1*u0;d2=u2-2*xx1*u1-xx**2*xx2*u0+xx1**2*u0-2*xx*xx1*d1
                Y=Yv*d0;pDY=np.zeros((3,3,P),complex);pDY[0]=Yv*d1;pDY[1]=ph*Yz*d0;pDY[2]=ph*im*Yv*d0
                if typ=='R': pDY[0,0]+=ph*f*er_r*d0
                N=Nv*d0;pDN=np.array([Nv*d1,ph*Nz*d0,ph*im*Nv*d0]);pH=np.zeros((3,3,P),complex)
                pH[0,0]=Nv*d2;pH[0,1]=pH[1,0]=ph*Nz*d1;pH[0,2]=pH[2,0]=ph*im*Nv*d1;pH[1,1]=ph**2*Nzz*d0;pH[1,2]=pH[2,1]=ph**2*im*Nz*d0;pH[2,2]=ph**2*(im**2)*Nv*d0
                pcY=pDY+ph*ein('kijp,jp->ikp',Gam,Y);pcYl=ein('ikp,kjp->ijp',pcY,g);pcH=pH-ph*ein('kijp,kp->ijp',Gam,pDN);pdv=ein('iip->p',pcY)
                T1=pcYl+np.swapaxes(pcYl,0,1)-2*pdv*g-2*ph*N*K+2*ph*trK*N*g
                lap=ein('ijp,ijp->p',gi,pcH);KDY=ein('qlp,qlp->p',Kuu,pcYl);KD=ein('lip,jlp->ijp',Ku,pcYl)
                t2=ph*(pdv*K-KD-np.swapaxes(KD,0,1)+KDY*g)+pcH-lap*g
                Yl=ein('klp,lp->kp',g,Y)
                t2=t2+ph**2*(ein('lp,lp->p',dK,Yl)*g-ein('lp,lijp->ijp',Y,DK)-N*Ric+2*N*KK-2*N*trK*K)
                F=np.zeros((16,P),complex)
                for c,(i,j) in enumerate(pairs): F[c]=wt[c]*T1[i,j]*e[i]*e[j];F[6+c]=wt[c]*t2[i,j]*e[i]*e[j]
                for i in r3: F[12+i]=Y[i]/e[i]
                F[15]=N
                feat[(p+1)*b+a]=F if m else F.real
        W=(np.repeat(np.tile(wg,nc)*x*x,nz)*np.tile(wz,len(Rq))*sq*2*np.pi);Pe=ng*nz
        for q,el in enumerate(els):
            sl=slice(q*Pe,(q+1)*Pe);w=np.sqrt(W[sl])
            FA=(feat[:,:12,sl]*w).reshape(ndof,-1);FB=(feat[:,12:,sl]*w).reshape(ndof,-1)
            gl=np.array([(el+a)*nb+b for (b,a) in loc]);I.append(np.repeat(gl,ndof));Jm.append(np.tile(gl,ndof));VA.append((FA.conj()@FA.T).ravel());VB.append((FB.conj()@FB.T).ravel())
    nt=(ne+p)*nb;I=np.concatenate(I);Jm=np.concatenate(Jm)
    A=sp.csr_matrix((np.concatenate(VA),(I,Jm)),shape=(nt,nt));B=sp.csr_matrix((np.concatenate(VB),(I,Jm)),shape=(nt,nt))
    keep=np.arange(p*nb,nt-p*nb)
    return A[keep][:,keep],B[keep][:,keep],ne,nb
if __name__=="__main__":
    lmax=int(sys.argv[1]);xmin=float(sys.argv[2]);h=float(sys.argv[3])
    for m in [int(q) for q in sys.argv[4].split(',')]:
        t0=time.time();A,B,ne,nb=assemble(m,lmax,xmin,h)
        A=0.5*(A+A.conj().T);B=0.5*(B+B.conj().T)
        if m==0: A=A.real;B=B.real
        w=sla.eigsh(A.tocsc(),k=7,M=B.tocsc(),sigma=-1e-9,which='LM',return_eigenvectors=False)
        print('m=%d lmax=%d xmin=%.3f h=%.2f elements=%d unknowns=%d: smallest eigenvalues'%(m,lmax,xmin,h,ne,A.shape[0]),np.array2string(np.sort(w),precision=3),' %.0fs'%(time.time()-t0),flush=True)
