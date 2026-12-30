"""Independent time-domain solver (not part of the proof). Teukolsky master equation in Boyer-Lindquist coordinates (textbook form,
a = M = 1, fixed azimuthal number m, spin s = +-1), transformed to tau = t + h(x), phi~ = phi - 1/x, X = x/(1+x) in [0,1], x = r-1,
h = 2 log x - 2/x - x - 4 log(1+x), for the regular variable Psi = r Delta^s psi. Slices tau = const are spacelike and reach H+ (X=0)
and null infinity (X=1); no boundary conditions are needed. Chebyshev-Lobatto collocation in X, spin-weighted spherical harmonics in
theta, exact propagator exp(L dt) by scaling and squaring, then repeated squaring."""
import os,sys
import numpy as np, sympy as sp, scipy.linalg as sl
def coefficients(s,m):
    """coefficients of the transformed equation as numpy functions of X; derived symbolically from the BL form."""
    X=sp.symbols('X',positive=True); x=X/(1-X); r=1+x; D=x**2; Xx=(1-X)**2            # dX/dx
    dx=lambda F: sp.cancel(sp.together(Xx*sp.diff(F,X)))
    hp=2/x**2+2/x-1-4/(1+x); c=sp.I*m/x**2; w1=2/x-1/r; w2=-2*sp.Integer(s)/x-1/r
    simp=lambda F: sp.factor(sp.cancel(sp.together(F)))
    # D (∂_r)_BL = Xx d_X + hp d_tau + c ;  radial part: x^2 (∂_r + w1)(∂_r + w2)
    tt=simp(D*hp**2-(r**2+1)**2/D)                                  # + sin^2 theta
    tX=simp(2*D*hp*Xx); XX=simp(D*Xx**2)
    t1=simp(D*(dx(hp)+hp*(w1+w2)+2*c*hp)-4*sp.I*m*r/D+2*s*((r**2-1)/D-r))   # - 2 i s cos theta
    X1=simp(D*(Xx*sp.diff(Xx,X)+Xx*(w1+w2)+2*c*Xx))
    one=simp(D*(dx(c)+c**2+c*(w1+w2)+dx(w2)+w1*w2)+sp.Integer(m)**2/D+2*sp.I*s*m*x/D) # - (l(l+1)-s(s+1))
    fs=[]
    for F in (tt,tX,XX,t1,X1,one):
        n,d=sp.fraction(sp.cancel(F)); assert d.subs(X,0)!=0 and d.subs(X,1)!=0,(F,d)
        f=sp.lambdify(X,F,'numpy'); fs.append(lambda v,f=f: np.broadcast_to(np.asarray(f(v),dtype=complex),v.shape).copy())
    return fs,(tt,tX,XX,t1,X1,one)
def cheb(N):
    k=np.arange(N+1); X=np.sin(np.pi*k/(2*N))**2                     # nodes on [0,1], X[0]=0
    c=np.ones(N+1); c[0]=c[-1]=2; c=c*(-1)**k
    j=np.arange(N+1)[:,None]; kk=np.arange(N+1)[None,:]
    dX=np.sin(np.pi*(j+kk)/(2*N))*np.sin(np.pi*(j-kk)/(2*N))         # X_j - X_k, accurate
    Dm=np.outer(c,1/c)/(dX+np.eye(N+1)); Dm=Dm-np.diag(Dm.sum(axis=1)); return X,Dm
def clencurt(N):
    """weights for the nodes of cheb(N) on [0,1]"""
    k=np.arange(N+1); th=np.pi*k/N; w=np.zeros(N+1)
    for j in range(N+1):
        v=1.0
        for q in range(1,N//2+1): v-=(1 if 2*q==N else 2)*np.cos(2*q*th[j])/(4*q*q-1)
        w[j]=v*(1 if j in(0,N) else 2)/N/2
    return w
def cosmatrix(s,m,Nl):
    l0=max(abs(m),1); L=np.arange(l0,l0+Nl); C=np.zeros((Nl,Nl))
    al=lambda l: np.sqrt((l*l-m*m)*(l*l-s*s)/(4*l*l-1.))/l
    for i,l in enumerate(L):
        C[i,i]=-m*s/(l*(l+1.))
        if i+1<Nl: C[i,i+1]=C[i+1,i]=al(l+1.)
    return L,C
def build(s,m,N,Nl):
    f,_=coefficients(s,m); X,Dm=cheb(N); L,C=cosmatrix(s,m,Nl)
    # one more l for sin^2 so that the truncated matrix is the compression of the exact one
    _,C2=cosmatrix(s,m,Nl+1); S2=np.eye(Nl)-(C2@C2)[:Nl,:Nl]
    tt,tX,XX,t1,X1,one=[g(X) for g in f]; n=N+1; I=np.eye(Nl)
    Dm2=Dm@Dm; M0=np.zeros((n*Nl,n*Nl),complex); M1=np.zeros_like(M0)
    lam=L*(L+1.)-s*(s+1)
    for i in range(n):
        Ainv=np.linalg.inv(tt[i]*I+S2)
        r0=np.zeros((Nl,n*Nl),complex); r1=np.zeros_like(r0)
        for j in range(n):
            r0[:,j*Nl:(j+1)*Nl]+=(XX[i]*Dm2[i,j]+X1[i]*Dm[i,j])*I
            r1[:,j*Nl:(j+1)*Nl]+=tX[i]*Dm[i,j]*I
        r0[:,i*Nl:(i+1)*Nl]+=one[i]*I-np.diag(lam)
        r1[:,i*Nl:(i+1)*Nl]+=t1[i]*I-2j*s*C
        M0[i*Nl:(i+1)*Nl]=-Ainv@r0; M1[i*Nl:(i+1)*Nl]=-Ainv@r1
    Z=np.zeros_like(M0); Lop=np.block([[Z,np.eye(n*Nl)],[M0,M1]])
    return dict(L=Lop,X=X,D=Dm,ell=L,C=C,S2=S2,n=n,Nl=Nl,s=s,m=m,w=clencurt(N))
def powers(Lop,dt,kmax):
    """[exp(L dt 2^k)], k=0..kmax, Pade(13) with scaling and squaring"""
    A=Lop*dt; nrm=np.abs(A).sum(axis=0).max(); q=max(0,int(np.ceil(np.log2(nrm/5.4)))); E=sl.expm(A/2.0**q)
    for _ in range(q): E=E@E
    P=[E]
    for _ in range(kmax): P.append(P[-1]@P[-1])
    return P
def data(P,kind='bump',x0=1.0,wid=0.5,lidx=0):
    """initial data: Psi at tau = 0, d_tau Psi = 0"""
    X=P['X']; n,Nl=P['n'],P['Nl']; U=np.zeros((2,n,Nl),complex)
    if kind=='gauss': prof=np.exp(-((X-0.5)/0.12)**2)
    elif kind=='horizon': prof=np.exp(-(X/0.25)**2)                  # reaches H+
    elif kind=='hor1': prof=X*np.exp(-(X/0.25)**2)
    elif kind=='both': prof=1-X/2                                    # reaches H+ and null infinity
    U[0,:,lidx]=prof; return U.reshape(-1)
