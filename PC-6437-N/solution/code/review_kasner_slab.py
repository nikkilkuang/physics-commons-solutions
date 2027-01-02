#!/usr/bin/env python3
"""Integral identities of Section 3 on an exact static vacuum slab (Kasner):
   g = dr^2 + r^{2p}dx^2 + r^{2q}dy^2, u = r^k, (p,q,k)=(-2/7,3/7,6/7), x,y in T^2 (period 2pi).
   Sigma_1 = {r=rho1(x,y)} (normal up), Sigma_2={r=rho2(x,y)} (normal down); normal geodesics of Sigma_1 computed by ODE,
   derivatives along T^2 by FFT.  Checks: (3.2) integrated, (3.4), (3.12), N.(1.5) with weight chi=a*eta^2, (3.9)-(3.11)."""
import numpy as np, sys
p,q,k=-2/7,3/7,6/7
assert abs(p+q+k-1)<1e-14 and abs(p*p+q*q+k*k-1)<1e-14
def metric(r): return np.stack([r**(2*p),r**(2*q),np.ones_like(r)])   # diag in (x,y,r)
def acc(X,V):    # -Gamma(V,V); coordinates (x,y,r)
    r=X[2]; vx,vy,vr=V
    return np.stack([-2*p/r*vx*vr,-2*q/r*vy*vr, p*r**(2*p-1)*vx**2+q*r**(2*q-1)*vy**2])
def Gam(X,U,V):  # Gamma(U,V)
    r=X[2]
    return np.stack([p/r*(U[0]*V[2]+U[2]*V[0]), q/r*(U[1]*V[2]+U[2]*V[1]), -p*r**(2*p-1)*U[0]*V[0]-q*r**(2*q-1)*U[1]*V[1]])
def ip(X,U,V): return (metric(X[2])*U*V).sum(0)
# Ricci of g: u Ric = Hess u.  Hess u(U,V) for u=r^k: k(k-1)r^{k-2}UrVr - Gamma^r(U,V) k r^{k-1}
def RicF(X,U,V):
    r=X[2]; return k*(k-1)/r**2*U[2]*V[2]-Gam(X,U,V)[2]*k/r
def Ric2(X):   # |Ric|^2 ; eigen directions x,y,r
    r=X[2]; l=[p*k/r**2,q*k/r**2,k*(k-1)/r**2]; return l[0]**2+l[1]**2+l[2]**2
class Graph:
    """explicit trig graph r=rho(x,y): coefficient list (amp,mx,my,phase)"""
    def __init__(s,c0,T): s.c0=c0; s.T=T
    def __call__(s,x,y,dx=0,dy=0):
        res=s.c0*np.ones_like(x) if dx==dy==0 else np.zeros_like(x)
        for (A,mx,my,ph) in s.T:
            res=res+A*mx**dx*my**dy*np.cos(mx*x+my*y+ph+(dx+dy)*np.pi/2)
        return res
    def geom(s,x,y,sign):
        """unit normal (sign=+1 up, -1 down), second fundamental form A(X_i,X_j)=<D_i N,X_j>, induced metric, at the points (x,y)"""
        r=s(x,y); X=np.stack([x,y,r]); rx,ry=s(x,y,1,0),s(x,y,0,1)
        gi=1/metric(r); gradF=np.stack([-rx*gi[0],-ry*gi[1],np.ones_like(r)]); n=np.sqrt(1+rx**2*gi[0]+ry**2*gi[1])
        N=sign*gradF/n
        T=[np.stack([np.ones_like(r),0*r,rx]),np.stack([0*r,np.ones_like(r),ry])]
        # A = sign*Hess F/|grad F| on tangent vectors, F=r-rho
        H2=[[s(x,y,2,0),s(x,y,1,1)],[s(x,y,1,1),s(x,y,0,2)]]
        def HF(i,j):
            G=Gam(X,T[i],T[j]); return -H2[i][j]-(-rx*G[0]-ry*G[1]+G[2])
        A=np.array([[sign*HF(i,j)/n for j in range(2)] for i in range(2)])
        g2=np.array([[ip(X,T[i],T[j]) for j in range(2)] for i in range(2)])
        return X,N,T,A,g2
def inv2(g):
    D=g[0,0]*g[1,1]-g[0,1]*g[1,0]; return np.array([[g[1,1],-g[0,1]],[-g[1,0],g[0,0]]])/D, D
class Slab:
    def __init__(S,rho1,rho2,nx,ny,nsteps=40,ng=8):
        S.nx,S.ny=nx,ny
        x=2*np.pi*np.arange(nx)/nx; y=2*np.pi*np.arange(ny)/ny
        S.x,S.y=np.meshgrid(x,y,indexing='ij'); S.w=(2*np.pi)**2/(nx*ny)
        S.X0,S.N0,S.T0,S.A0,S.g0=rho1.geom(S.x,S.y,+1)
        # find a by Newton on the flow
        def flow(sv):
            X=S.X0.copy(); V=S.N0.copy(); h=sv/nsteps
            for _ in range(nsteps):
                k1x,k1v=V,acc(X,V); k2x,k2v=V+h/2*k1v,acc(X+h/2*k1x,V+h/2*k1v)
                k3x,k3v=V+h/2*k2v,acc(X+h/2*k2x,V+h/2*k2v); k4x,k4v=V+h*k3v,acc(X+h*k3x,V+h*k3v)
                X=X+h/6*(k1x+2*k2x+2*k3x+k4x); V=V+h/6*(k1v+2*k2v+2*k3v+k4v)
            return X,V
        a=rho2(S.x,S.y)-rho1(S.x,S.y)
        for it in range(30):
            X,V=flow(a); F=X[2]-rho2(X[0],X[1]); dF=V[2]-rho2(X[0],X[1],1,0)*V[0]-rho2(X[0],X[1],0,1)*V[1]
            da=-F/dF; a=a+da
            if abs(da).max()<1e-15: break
        S.a=a; S.da=S.grad(a)
        t,wt=np.polynomial.legendre.leggauss(ng); S.t=(t+1)/2; S.wt=wt/2
        def level(tt):
            X,V=flow(tt*a)
            XX=X-np.stack([S.x,S.y,0*S.x])      # periodic part
            dX=[S.D(XX,i)+np.eye(3)[i][:,None,None] if i<2 else None for i in range(2)]
            dXs=[dX[i]-tt*S.da[i]*V for i in range(2)]                     # derivative at fixed s
            AC=acc(X,V); dV=[S.D(V,i)-tt*S.da[i]*AC for i in range(2)]
            g=np.array([[ip(X,dXs[i],dXs[j]) for j in range(2)] for i in range(2)])
            A=np.array([[ip(X,dV[i]+Gam(X,dXs[i],V),dXs[j]) for j in range(2)] for i in range(2)])
            return X,V,dXs,g,A
        S.lev=[level(tt) for tt in S.t]; S.top=level(1.0)
        S.rho2=rho2
        Xt=S.top[0]; S.Xsig,S.Nsig,_,S.Asig,S.gsig=rho2.geom(Xt[0],Xt[1],-1)
        gi,_=inv2(S.gsig); S.Hsig=sum(gi[i,j]*S.Asig[i,j] for i in range(2) for j in range(2))
        gi0,D0=inv2(S.g0); S.H0=sum(gi0[i,j]*S.A0[i,j] for i in range(2) for j in range(2)); S.g0i=gi0; S.dA=np.sqrt(D0)
        S.gai,Da=inv2(S.top[3]); S.dmu=np.sqrt(Da); S.Ga=S.top[3]; S.Aa=S.top[4]
        S.up=np.array([sum(S.gai[i,j]*S.da[j] for j in range(2)) for i in range(2)])
        S.W=np.sqrt(1+S.up[0]*S.da[0]+S.up[1]*S.da[1])
        S.Ha=sum(S.gai[i,j]*S.Aa[i,j] for i in range(2) for j in range(2))
    def D(S,f,i):
        n=f.shape[-2+i]; kk=np.fft.fftfreq(n,1/n); kk[n//2]=0
        F=np.fft.fft(f,axis=-2+i); sh=[1]*f.ndim; sh[-2+i]=n
        return np.real(np.fft.ifft(1j*kk.reshape(sh)*F,axis=-2+i))
    def grad(S,f): return np.array([S.D(f,0),S.D(f,1)])
    def I(S,f): return f.sum()*S.w
    def ell(S,X): return k*np.log(X[2])
def checks(S,phi):
    u=lambda X: X[2]**k
    dphi=S.grad(phi); a=S.a; W=S.W
    r0=S.X0[2]; rt=S.Xsig[2]
    om0=k*r0**(k-1)*S.N0[2]; omt=k*rt**(k-1)*S.Nsig[2]        # inward normal derivatives
    lu=om0/u(S.X0); lt=omt/u(S.Xsig)
    T1=S.I((S.up*dphi).sum(0)/W*S.dmu)
    AaUU=sum(S.Aa[i,j]*S.up[i]*S.up[j] for i in range(2) for j in range(2))
    T2=S.I(phi*(S.Hsig+W*S.Ha-AaUU/W)*S.dmu)
    # fibres
    def nA2(g,A):
        gi,_=inv2(g); M=np.einsum('ij...,jk...->ik...',gi,A); return np.einsum('ij...,ji...->...',M,M)
    IA=sum(w*nA2(L[3],L[4]) for w,L in zip(S.wt,S.lev))*a
    IR=sum(w*RicF(L[0],L[1],L[1]) for w,L in zip(S.wt,S.lev))*a
    Iu=sum(w*(k*L[1][2]/L[0][2])**2 for w,L in zip(S.wt,S.lev))*a
    dls=S.grad(S.ell(S.Xsig))                         # gradient of log(u∘sigma)
    dl0=S.grad(S.ell(S.X0))
    e34=IR-(Iu-lt/W+(S.up*dls).sum(0)/W**2-lu)
    eHa=S.Ha-(S.H0-IA-IR)
    # (3.12)
    vol=[w*a*np.sqrt(inv2(L[3])[1]) for w,L in zip(S.wt,S.lev)]
    def gr(L):   # horizontal derivative of log u, norm^2
        dl=np.array([k*L[2][i][2]/L[0][2] for i in range(2)]); gi,_=inv2(L[3]); ds=k*L[1][2]/L[0][2]
        return dl,gi,ds
    R1=0;R2=0
    for v,L in zip(vol,S.lev):
        dl,gi,ds=gr(L); hh=np.einsum('i...,ij...,j...->...',dl,gi,dl)
        R1+=S.I(phi*(hh+ds**2)*v); R2+=S.I(np.einsum('i...,ij...,j...->...',dphi,gi,dl)*v)
    e312=S.I(phi*lu*S.dA)+S.I(phi*lt*W*S.dmu)-(R1-R2)
    Rphi=T1+S.I(phi*(S.H0+S.Hsig)*S.dA)
    # bounds
    Q=sum(w*np.sqrt(Ric2(L[0])) for w,L in zip(S.wt,S.lev))*a
    n0=nA2(S.g0,S.A0); nt=nA2(S.gsig,S.Asig)
    gu0=(k/r0)**2; gut=(k/rt)**2
    m=n0+nt+gu0+gut+Q**2+abs(RicF(S.X0,S.N0,S.N0))
    ga=np.sqrt(np.einsum('i...,ij...,j...->...',S.da,S.g0i,S.da)); gp=np.sqrt(np.einsum('i...,ij...,j...->...',dphi,S.g0i,dphi))
    B10=S.I(abs(phi)*(a*m+ga*np.sqrt(m))*S.dA)+S.I(gp*a*np.sqrt(m)*S.dA)
    B11=S.I(abs(phi)*(a*m+ga**2*np.sqrt(m)+ga*(Q+a*m))*S.dA)+S.I(gp*a*(Q+a*m)*S.dA)
    lin=S.I(phi*np.einsum('i...,ij...,j...->...',S.da,S.g0i,dl0)*S.dA)
    return dict(T1=T1,e32=T1+T2,e34=abs(e34).max(),eHa=abs(eHa).max(),e312=e312,Rphi=Rphi,B10=B10,B11=B11,lin=lin,maxslope=ga.max(),Qmax=Q.max())
def check15(S,eta):
    """N.(1.5) on the slab with chi=a eta^2:  int chi u|Ric|^2+int chi H om^2/u = int chi{-2 om Ric(nu,nu) - om|grad u|^2/u^2 + A_M(grad,grad)/u} + int om<grad chi,grad u>/u - int Ric(grad u,grad chi)"""
    chi=S.a*eta**2; dchi=S.grad(chi); a=S.a
    u=lambda X: X[2]**k
    L1=0;L2=0
    for w,L in zip(S.wt,S.lev):
        gi,Dg=inv2(L[3]); v=w*a*np.sqrt(Dg); X,V,dX,_,_=L
        du=k*X[2]**(k-1)*np.array([dX[0][2],dX[1][2]]); us=k*X[2]**(k-1)*V[2]
        gradu=sum(gi[i,j]*du[j]*dX[i] for i in range(2) for j in range(2))+us*V
        gradchi=sum(gi[i,j]*dchi[j]*dX[i] for i in range(2) for j in range(2))
        L1+=S.I(chi*u(X)*Ric2(X)*v); L2+=S.I(RicF(X,gradu,gradchi)*v)
    def face(X,N,A,g,dA,um):     # um: derivatives of u on the face in the parameter x
        gi,_=inv2(g); om=k*X[2]**(k-1)*N[2]; uu=u(X); H=sum(gi[i,j]*A[i,j] for i in range(2) for j in range(2))
        gu=np.array([sum(gi[i,j]*um[j] for j in range(2)) for i in range(2)]); g2=(gu*um).sum(0)
        AA=sum(A[i,j]*gu[i]*gu[j] for i in range(2) for j in range(2))
        lhs=S.I(chi*H*om**2/uu*dA)
        rhs=S.I(chi*(-2*om*RicF(X,N,N)-om*g2/uu**2+AA/uu)*dA)+S.I(om*(gu*dchi).sum(0)/uu*dA)
        return lhs,rhs
    l0,r0=face(S.X0,S.N0,S.A0,S.g0,S.dA,S.grad(u(S.X0)))
    # top face in the parameter x: pull back Asig from Sigma_2 coordinates with the Jacobian of sigma
    Xt=S.Xsig; J=np.array([[S.D(Xt[m]-[S.x,S.y][m],i)+(1.0 if i==m else 0.0) for m in range(2)] for i in range(2)])
    At=np.einsum('im...,mn...,jn...->ij...',J,S.Asig,J); gt=np.einsum('im...,mn...,jn...->ij...',J,S.gsig,J)
    _,Dt=inv2(gt); l1,r1=face(Xt,S.Nsig,At,gt,np.sqrt(Dt),S.grad(u(Xt)))
    return L1+l0+l1-(r0+r1-L2),L1,l0+l1,r0+r1,L2
if __name__=="__main__":
    rho1=Graph(1.0,[(0.10,1,0,0.3),(0.05,1,1,1.1),(0.04,0,2,0.2)])
    rho2=Graph(1.35,[(0.06,1,1,2.0),(0.05,2,1,0.4),(0.04,0,1,-0.5)])
    S=Slab(rho1,rho2,64,64)
    phi=1.3+np.cos(S.x+0.2)*np.sin(S.y)+0.4*np.sin(2*S.x-S.y)
    r=checks(S,phi)
    print("generic slab: gap in [%.3f,%.3f], max slope %.3f"%(S.a.min(),S.a.max(),r['maxslope']))
    print("  (3.2) integrated: T1=%.10f  T1+T2=%.2e"%(r['T1'],r['e32']))
    print("  H_a = H - int|A|^2 - int Ric : max err %.2e ; (3.4): max err %.2e ; (3.12): err %.2e"%(r['eHa'],r['e34'],r['e312']))
    eta=0.8+0.5*np.cos(S.x)*np.cos(S.y+0.3)
    c=check15(S,eta); print("  N.(1.5) on the slab, chi=a eta^2: defect %.2e  (terms %.6f %.6f %.6f %.6f)"%c)
    print("\nfamilies for (3.9)-(3.11): gap tau(1.5+cos(Nx)), slope s=tau*N, phi=sin(Nx)cos(x+..)")
    print("   N    tau       slope     R(phi)       lin=int phi<da,dlog u>   R/slope    R/B(3.10)  R/B(3.11)")
    for s in (0.2,0.1,0.05,0.025):
        for N in (8,16,32):
            tau=s/N
            T=[(0.10,1,0,0.3),(0.05,1,1,1.1),(0.04,0,2,0.2)]
            r1=Graph(1.0,T); r2=Graph(1.0+1.5*tau,T+[(tau,N,0,0.0)])
            S=Slab(r1,r2,max(128,8*N),32,nsteps=10,ng=4)
            phi=np.sin(N*S.x)*np.cos(S.x+0.3+np.pi/2)
            r=checks(S,phi)
            print("  %3d  %.5f  %.4f   %+.4e   %+.4e            %+.4f     %.4f     %.4f"%(N,tau,r['maxslope'],r['Rphi'],r['lin'],r['Rphi']/s,abs(r['Rphi'])/r['B10'],abs(r['Rphi'])/r['B11']))
