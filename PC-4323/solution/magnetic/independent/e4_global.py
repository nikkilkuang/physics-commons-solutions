"""Check by a referee of the run (a subagent of the same model): global numerics by a method different from Section 8.8.  gam_B=e^L|dz|^2 on the FIXED conformal domain
  D = {0<=arg z<=pi/(2k), |z|<=1} minus the disc (orthogonal to |z|=1) that meets |z|=1 at angle delta;   R=1, V=sin(theta), a=V dtheta, c=kappa=0.
Unknowns (theta,f=ln Gamma,L); equations (8.9),(8.6),(8.7); boundary conditions from regularity at the axis and from the reflection symmetries.
z=0 is the pole (critical point of theta of order k): in the z plane everything is smooth there.  One Chebyshev collocation element (Gordon-Hall map), Newton.
Remaining equations: trace-free part (8.8), T1=(xx)-(yy), T2=2(xy), invariant size |T|=e^{-L} sqrt(T1^2+T2^2)."""
import numpy as np, sys
import os
def cheb(N):
    x=np.cos(np.pi*np.arange(N+1)/N); c=np.hstack([2,np.ones(N-1),2])*(-1)**np.arange(N+1); X=np.tile(x,(N+1,1)).T; dX=X-X.T
    D=np.outer(c,1/c)/(dX+np.eye(N+1)); D-=np.diag(D.sum(1)); return D*2,(x+1)/2           # nodes on [0,1], x[0]=1
class Dom:
    def __init__(s,k,delta,N,M=None):
        M=M or N; s.k,s.delta=k,delta; al=np.pi/(2*k); D1,x=cheb(N); D2,y=cheb(M); s.x,s.y=x,y
        XI,ET=np.meshgrid(x,y,indexing='ij'); s.shape=XI.shape; I1,I2=np.eye(N+1),np.eye(M+1)
        z0=(1-np.sin(delta))/np.cos(delta); ctr=1/np.cos(delta); rh=np.tan(delta)
        a=lambda t:t*z0+0j; b=lambda t:ctr+rh*np.exp(1j*(np.pi+(delta-np.pi/2)*t)); c=lambda t:np.exp(1j*(al+(delta-al)*t)); d=lambda t:t*np.exp(1j*al)
        P1,P2,P3,P4=0,z0,np.exp(1j*delta),np.exp(1j*al)
        z=(1-ET)*a(XI)+ET*c(XI)+(1-XI)*d(ET)+XI*b(ET)-((1-XI)*(1-ET)*P1+XI*(1-ET)*P2+XI*ET*P3+(1-XI)*ET*P4)
        s.z=z.ravel(); Dxi,Det=np.kron(D1,I2),np.kron(I1,D2); X,Y=z.real.ravel(),z.imag.ravel(); xx,xe,yx,ye=Dxi@X,Det@X,Dxi@Y,Det@Y; J=xx*ye-xe*yx; assert (J>0).all() or (J<0).all()
        s.Dx=(ye/J)[:,None]*Dxi-(yx/J)[:,None]*Det; s.Dy=-(xe/J)[:,None]*Dxi+(xx/J)[:,None]*Det; s.Lap=s.Dx@s.Dx+s.Dy@s.Dy; s.J=abs(J)
        i,j=np.meshgrid(np.arange(N+1),np.arange(M+1),indexing='ij'); i,j=i.ravel(),j.ravel()
        s.hole=i==0; s.rayal=i==N; s.unit=j==0; s.ray0=j==M; s.int=~(s.hole|s.rayal|s.unit|s.ray0)
        # outward normals (constant vectors on rays, radial on unit circle, towards centre on hole)
        n=s.z.size; s.nb={}
        s.nb['ray0']=np.full(n,-1j); s.nb['rayal']=np.full(n,1j*np.exp(1j*al)); s.nb['unit']=s.z.copy(); s.nb['hole']=(ctr-s.z)/rh
        w=lambda N:_cc(N); s.w1,s.w2=w(N),w(M); s.b_len=lambda: abs(Det@s.z)
def _cc(N):   # Clenshaw-Curtis on [0,1]
    th=np.pi*np.arange(N+1)/N; w=np.zeros(N+1); v=np.ones(N-1)
    if N%2==0:
        w[0]=w[N]=1/(N**2-1)
        for k in range(1,N//2): v-=2*np.cos(2*k*th[1:-1])/(4*k*k-1)
        v-=np.cos(N*th[1:-1])/(N**2-1)
    else:
        w[0]=w[N]=1/N**2
        for k in range(1,(N-1)//2+1): v-=2*np.cos(2*k*th[1:-1])/(4*k*k-1)
    w[1:-1]=2*v/N; return w/2
def resjac(d,u,want=True):
    n=d.z.size; t,f,L=u[:n],u[n:2*n],u[2*n:]; Dx,Dy,Lp=d.Dx,d.Dy,d.Lap; tx,ty,fx,fy=Dx@t,Dy@t,Dx@f,Dy@f
    I=d.int; ct=np.zeros(n); cs2=np.zeros(n); ct[I]=np.cos(t[I])/np.sin(t[I]); cs2[I]=1/np.sin(t[I])**2; e=2*np.exp(L-f); tf=tx*fx+ty*fy; t2=tx**2+ty**2
    F1=Lp@t+tf; F2=Lp@f+fx**2+fy**2+ct*tf+e-t2; F3=Lp@L-(fx**2+fy**2)/2-2*ct*tf+t2/2-e
    def nd(name): m=d.nb[name]; return m.real[:,None]*Dx+m.imag[:,None]*Dy
    Nb={k:nd(k) for k in d.nb}; Z=np.zeros((n,n)); Id=np.eye(n)
    gt=tx[:,None]*Dx+ty[:,None]*Dy; gf=fx[:,None]*Dx+fy[:,None]*Dy
    A11=Lp+gf; A12=gt; A13=Z.copy()
    A21=ct[:,None]*gf-np.diag(cs2*tf)-2*gt; A22=Lp+2*gf+ct[:,None]*gt-np.diag(e); A23=np.diag(e)
    A31=-2*ct[:,None]*gf+np.diag(2*cs2*tf)+gt; A32=-gf-2*ct[:,None]*gt+np.diag(e); A33=Lp-np.diag(e)
    ho,ra,un,r0=d.hole,d.rayal,d.unit,d.ray0
    def setrow(mask,F,As,val,rows): F[mask]=val[mask]; [A.__setitem__(mask,r[mask]) for A,r in zip(As,rows)]
    # theta
    setrow(r0,F1,(A11,A12,A13),Nb['ray0']@t,(Nb['ray0'],Z,Z)); setrow(un,F1,(A11,A12,A13),Nb['unit']@t,(Nb['unit'],Z,Z))
    setrow(ho,F1,(A11,A12,A13),t,(Id,Z,Z)); setrow(ra,F1,(A11,A12,A13),t-np.pi/2,(Id,Z,Z))
    # f : Neumann everywhere; corners: sum of the two
    S=sum(Nb[k]*m[:,None] for k,m in (('ray0',r0),('unit',un),('hole',ho),('rayal',ra))); B=~d.int
    setrow(B,F2,(A21,A22,A23),S@f,(Z,S,Z))
    # L : Neumann on rays, d_r L=-2 on unit circle, L=ln|dtheta|^2 on the hole
    setrow(B,F3,(A31,A32,A33),S@L+2*un,(Z,Z,S)); 
    F3[ho]=L[ho]-np.log(t2[ho]); A31[ho]=-(2*gt/t2[:,None])[ho]; A32[ho]=0; A33[ho]=Id[ho]
    return np.concatenate([F1,F2,F3]),np.block([[A11,A12,A13],[A21,A22,A23],[A31,A32,A33]])
def guess(d,G0=4.0):
    n=d.z.size; f=np.full(n,np.log(G0)); F,A=resjac(d,np.concatenate([np.full(n,1.0),f,np.zeros(n)])); A11=A[:n,:n].copy(); rhs=np.zeros(n); rhs[d.rayal]=np.pi/2; A11[d.int]=d.Lap[d.int]
    t=np.linalg.solve(A11,rhs); t=np.clip(t,0,np.pi/2); L=np.zeros(n)
    u=np.concatenate([t,f,L])
    for _ in range(40):     # L-equation alone (monotone)
        F,A=resjac(d,u); dl=np.linalg.solve(A[2*n:,2*n:],-F[2*n:]); st=min(1,1/abs(dl).max()); u[2*n:]+=st*dl
        if abs(dl).max()<1e-8: break
    for _ in range(30):     # alternate f, L with damping
        for b in (1,2):
            F,A=resjac(d,u); sl=slice(b*n,(b+1)*n); dl=np.linalg.solve(A[sl,sl],-F[sl]); u[sl]+=min(1,.7/abs(dl).max())*dl
    return u
def newton(d,u,tol=1e-9,verbose=False,itmax=40):
    for it in range(itmax):
        F,A=resjac(d,u); du=np.linalg.solve(A,-F); m=abs(du).max(); u=u+min(1,.5/m)*du
        if verbose: print('      it',it,'step %.2e'%m)
        if not np.isfinite(m) or m>1e6: return None
        if m<tol: return u
    return None
def analyse(d,u):
    n=d.z.size; t,f,L=u[:n],u[n:2*n],u[2*n:]; Dx,Dy=d.Dx,d.Dy; G=np.exp(f); V=np.sin(t); tx,ty=Dx@t,Dy@t; Lx,Ly=Dx@L,Dy@L; fx,fy=Dx@f,Dy@f
    def H(F): a,b=Dx@F,Dy@F; return Dx@a-Dy@b-Lx*a+Ly*b, 2*(Dx@b)-Ly*a-Lx*b
    HV,HG=H(V),H(G); I=d.int; T1,T2=np.zeros(n),np.zeros(n)
    T1[I]=(HV[0]/np.where(I,V,1)+HG[0]/G-(fx**2-fy**2)/2+1.5*(tx**2-ty**2))[I]; T2[I]=(HV[1]/np.where(I,V,1)+HG[1]/G-fx*fy+3*tx*ty)[I]
    T=np.exp(-L)*np.hypot(T1,T2); Om=G*V; X=np.exp(-L)*(tx**2+ty**2); nu=G**2*X/(4*G*V**2+np.exp(-L)*((Dx@Om)**2+(Dy@Om)**2))
    # C11 of (8.18):  (8.8)_{11}-(8.8)_{22} in the frame along grad theta = X(2 C11 - (8.16)) , (8.16)=0
    tt=tx**2+ty**2; c2,s2=(tx**2-ty**2)/tt,2*tx*ty/np.where(tt>0,tt,1); par=np.exp(-L)*(T1*c2+T2*s2); C11=np.zeros(n); C11[I]=(par/(2*X))[I]
    c1=np.sum((d.w2*(G*np.hypot(tx,ty)*d.b_len())[d.hole])) ; return dict(T=T,C11=C11,nu=nu,Om=Om,G=G,theta=t,c1=c1,X=X,V=V,L=L,T1=T1,T2=T2)
