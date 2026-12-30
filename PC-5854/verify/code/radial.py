"""Radial Teukolsky toolkit on extremal Kerr (M=a=1): angular eigenvalues, regular end solutions, Green kernel.
Conventions of solution.md: u'' + V u = g in y = log x, V = k^2 - lambda + 2 i s k', k = w x + 2 w + d/x, d = 2w - m."""
import numpy as np
from numba import njit
def angular_matrix(m,s,w,n=60):
    l0=max(abs(m),abs(s)); l=np.arange(l0,l0+n+1,dtype=float)
    A=lambda L:np.where(L>l0,np.sqrt(np.maximum((L**2-m**2)*(L**2-s**2),0)/(4*L**2-1))/L,0.0)
    X=np.diag(-m*s/(l*(l+1)))+np.diag(A(l[1:]),1)+np.diag(A(l[1:]),-1)
    X2=(X@X)[:n,:n]; X=X[:n,:n]; l=l[:n]
    return np.diag((l+.5)**2)+w*w*(np.eye(n)-X2)+2*s*w*X-2*m*w*np.eye(n)
def eig(m,s,w,k,n=60):
    """k-th eigenvalue (k = 0,1,...) of A(w) at azimuth m; label l = max(|m|,1)+k."""
    return np.linalg.eigvalsh(angular_matrix(m,s,w,n))[k]
def coeffs(sig,kap,kp,w,lam):
    b=.5-sig-2j*w
    return b,(.5-sig)**2-4j*w*(.5-sig)+2*kap*kp-lam,2*kp*(2*w+1j*sig),kp**2
@njit(cache=True)
def _series(b,c0,c1,c2,kap,z,nmax):
    """psi, D psi for the regular homogeneous solution with psi(0)=1; asymptotic series, optimally truncated."""
    a0=1.0+0j; am1=0j; am2=0j; p=1.0+0j; dp=0j; best=1e300; zn=1.0
    for n in range(nmax):
        a1=((n*n+2*b*n+c0)*a0+c1*am1+c2*am2)/(2j*kap*(n+1)); zn*=z; t=a1*zn
        if abs(t)>best: break
        best=abs(t); p+=t; dp+=(n+1)*t; am2=am1; am1=a0; a0=a1
        if best<1e-18: break
    return p,dp,best
@njit(cache=True)
def _rhs(Y,u,v,sig,kap,kp,w,lam):
    q=np.exp(Y); k=kp*q+2*w+kap/q
    return v,-(k*k+2j*sig*(kp*q-kap/q)-lam)*u
@njit(cache=True)
def _dopri(Y0,u,v,Yt,sig,kap,kp,w,lam,tol):
    n=len(Yt); U=np.empty(n,np.complex128); W=np.empty(n,np.complex128); Y=Y0; h=1e-4
    for i in range(n):
        while Y<Yt[i]-1e-15:
            last=False; hh=h
            if Y+hh>=Yt[i]: hh=Yt[i]-Y; last=True
            a1,b1=_rhs(Y,u,v,sig,kap,kp,w,lam)
            a2,b2=_rhs(Y+hh/5,u+hh*a1/5,v+hh*b1/5,sig,kap,kp,w,lam)
            a3,b3=_rhs(Y+.3*hh,u+hh*(3*a1/40+9*a2/40),v+hh*(3*b1/40+9*b2/40),sig,kap,kp,w,lam)
            a4,b4=_rhs(Y+.8*hh,u+hh*(44*a1/45-56*a2/15+32*a3/9),v+hh*(44*b1/45-56*b2/15+32*b3/9),sig,kap,kp,w,lam)
            a5,b5=_rhs(Y+8*hh/9,u+hh*(19372*a1/6561-25360*a2/2187+64448*a3/6561-212*a4/729),v+hh*(19372*b1/6561-25360*b2/2187+64448*b3/6561-212*b4/729),sig,kap,kp,w,lam)
            a6,b6=_rhs(Y+hh,u+hh*(9017*a1/3168-355*a2/33+46732*a3/5247+49*a4/176-5103*a5/18656),v+hh*(9017*b1/3168-355*b2/33+46732*b3/5247+49*b4/176-5103*b5/18656),sig,kap,kp,w,lam)
            un=u+hh*(35*a1/384+500*a3/1113+125*a4/192-2187*a5/6784+11*a6/84); vn=v+hh*(35*b1/384+500*b3/1113+125*b4/192-2187*b5/6784+11*b6/84)
            a7,b7=_rhs(Y+hh,un,vn,sig,kap,kp,w,lam)
            e1=hh*(71*a1/57600-71*a3/16695+71*a4/1920-17253*a5/339200+22*a6/525-a7/40); e2=hh*(71*b1/57600-71*b3/16695+71*b4/1920-17253*b5/339200+22*b6/525-b7/40)
            sc=np.sqrt(abs(_rhs(Y,1.0+0j,0j,sig,kap,kp,w,lam)[1])+1.0)
            nrm=abs(un)*sc+abs(vn); err=(abs(e1)*sc+abs(e2))/(tol*nrm+1e-300)
            if err<=1.0:
                Y+=hh; u=un; v=vn
                if last: Y=Yt[i]
            f=.9*(err+1e-12)**(-.2); f=min(4.0,max(.2,f))
            if not (last and err<=1.0): h=hh*f
        U[i]=u; W[i]=v
    return U,W
def column(end,s,m,w,lam,ys,N,tol=1e-10):
    """Regular (radiating) column at the given end, normalised psi(0)=1, on the increasing grid ys: returns u, u'.
    For z <= z_s = |kappa|/(20 N^2) the end series is used (its terms decrease like (N^2 z/|kappa|)^n); beyond z_s the
    equation is integrated away from the end, the direction in which the column grows, so the integration is stable."""
    d=2*w-m; x=np.exp(ys)
    if end=='H': sig,kap,kp,z,dr=s,d,w,x,1
    else:        sig,kap,kp,z,dr=-s,w,d,1/x,-1
    b,c0,c1,c2=coeffs(sig,kap,kp,w,lam); zs=abs(kap)/(20*N*N); err=0.
    P=lambda q:np.exp((.5-sig-2j*w)*np.log(q)+1j*kap/q)
    def ser(q):
        p,dp,e=_series(b,complex(c0),complex(c1),complex(c2),kap,q,80); return P(q)*p,P(q)*(dp+(b-1j*kap/q)*p),e
    u=np.empty(len(ys),complex); du=np.empty(len(ys),complex); inn=z<=zs
    for i in np.where(inn)[0]:
        u[i],v,e=ser(z[i]); du[i]=v*dr; err=max(err,e)
    out=np.where(~inn)[0]
    if len(out):
        u0,v0,e=ser(zs); err=max(err,e); Y=np.log(z[out]); o=np.argsort(Y)
        U,W=_dopri(np.log(zs),complex(u0),complex(v0),Y[o],float(sig),float(kap),float(kp),float(w),float(lam),tol)
        u[out[o]]=U; du[out[o]]=W*dr
    return u,du,err
def kernel_columns(m,s,k,w,ys):
    lam=eig(m,s,w,k); ell=max(abs(m),1)+k; N=1+ell+abs(w)
    uL,dL,e1=column('H',s,m,w,lam,ys,N); uR,dR,e2=column('I',s,m,w,lam,ys,N)
    W=uL*dR-dL*uR; i=len(ys)//2
    return uL,dL,uR,dR,W[i],np.max(abs(W/W[i]-1)),lam,N,max(e1,e2)
def kernel_test(m,s,k,w,C2=300.,ny=400):
    ell=max(abs(m),1)+k; N=1+ell+abs(w); T=C2*N*N; d=2*w-m
    a0,b0=np.log(abs(d)/T),np.log(T/abs(w)); ys=np.linspace(a0,b0,ny)
    uL,dL,uR,dR,W,spread,lam,N,e=kernel_columns(m,s,k,w,ys)
    wt=1+np.minimum(np.abs(ys),np.minimum(ys-a0,b0-ys)); den=N*np.outer(wt,wt)
    R=np.max(np.triu(np.abs(np.outer(uL,uR)/W))/den)
    R1=max(np.max(np.triu(np.abs(np.outer(dL,uR)/W))/den),np.max(np.triu(np.abs(np.outer(uL,dR)/W))/den))/T
    # the same ratio restricted to the core |k_r| <= 30 N, where the arm factor sqrt(|k|/N) is absent
    kr=np.abs(w*np.exp(ys)+2*w+d*np.exp(-ys)); c=kr<=30*N; Kc=np.triu(np.abs(np.outer(uL,uR)/W))/den
    Rc=np.max(Kc[np.ix_(c,c)]) if c.any() else 0.
    return R,R1,spread,lam,Rc
