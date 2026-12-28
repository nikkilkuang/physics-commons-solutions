#!/usr/bin/env python3
"""Numerical solution of the general axisymmetric remainder system (6.4)-(6.7) with arbitrary analytic data; independent check.
Truncated Taylor polynomials in (z,x), RK4 in v.   Test data (nothing special about them):
 c=exp(0.1x-0.15x^2), U0=0.2+0.3x-0.1x^2, kick beta=beta_delta(v)(1+0.5x-0.3x^2), initial Y=0.1+0.05z-0.04x+0.03zx, N=0.05-0.07x, m=0.1+0.06x.
Check: Ric+3g (all ten components) by finite differences from the metric components only, during and after the kick.
Usage: general_pulse.py            (Ricci residual for decreasing finite-difference steps)"""
import sys, numpy as np, sympy as sp
from math import factorial
from scipy.signal import convolve2d
from scipy.integrate import quad
NZ,NX=14,9; KM=10
s_=sp.symbols('s'); e_=sp.exp(-1/(s_*(1-s_))); raw=[sp.lambdify(s_,sp.diff(e_,s_,k),'numpy') for k in range(3)]
safe=lambda f,x: float(f(x)) if 1e-3<x<1-1e-3 else 0.0
A0=np.sqrt(0.5/quad(lambda x:safe(raw[2],x)**2,0,1,limit=400,epsabs=1e-14,epsrel=1e-12)[0]); bp_=[lambda x,k=k:A0*safe(raw[k],x) for k in range(3)]
i_=np.arange(NZ+1)[:,None]; j_=np.arange(NX+1)[None,:]
def mul_(a,b):                     # truncated product; factors depending on x only are treated separately (fast)
    if not b[1:].any(): b=b[:1]
    elif not a[1:].any(): a,b=b,a[:1]
    r=convolve2d(a,b)[:NZ+1,:NX+1]
    return r if r.shape==(NZ+1,NX+1) else np.vstack([r,np.zeros((NZ+1-r.shape[0],NX+1))])
def mul(*a):
    r=a[0]
    for b in a[1:]: r=mul_(r,b)
    return r
def dz(a): r=np.zeros_like(a); r[:-1]=a[1:]*i_[1:]; return r
def dx(a): r=np.zeros_like(a); r[:,:-1]=a[:,1:]*j_[:,1:]; return r
def zz(a,k=1): r=np.zeros_like(a); r[k:]=a[:-k]; return r
I=lambda k,a: a/(i_+k+1.0)
def const(c): r=np.zeros((NZ+1,NX+1)); r[0,0]=c; return r
def poly(co): r=np.zeros((NZ+1,NX+1)); r[0,:len(co)]=co; return r
def entire(a,off):                 # sum a^k/(k+off)!  (a without z^0 term)
    r=const(1/factorial(KM+off))
    for k in range(KM-1,-1,-1): r=mul_(r,a); r[0,0]+=1/factorial(k+off)
    return r
def xexp(a):                       # exp of a series in x only
    r=const(1.0); a0=a[0,0]; b=a.copy(); b[0,0]=0
    for k in range(12,0,-1): r=mul_(r,b)/k; r[0,0]+=1
    return r*np.exp(a0)
# ---- test data
tau=poly([0.1,-0.3]); KK=-(dx(tau)+mul(tau,tau)); U0=poly([.2,.3,-.1]); psi=poly([1,.5,-.3]); cf=lambda x: np.exp(.1*x-.15*x*x)
Y0=poly([.1,-.04]); Y0[1,0]=.05; Y0[1,1]=.03; N0=poly([.05,-.07]); m0=poly([.1,.06]); one=const(1.0)
U1,U2=dx(U0),dx(dx(U0)); K1,K2=dx(KK),dx(dx(KK)); sig=.5*(U1-mul(tau,U0)); F1=-(U1+mul(tau,U0)); dt_=lambda a: dx(a)+mul(tau,a)
def kick(v,delta):
    be,bv,bvv=[delta**(1.5-k)*bp_[k](v/delta) for k in range(3)]
    b0=be*psi; b1=bv*psi+be*mul(U0,dx(psi))+sig; b1d=bvv*psi+bv*mul(U0,dx(psi)); return b0,b1,b1d
def geom(v,Y,N,m,delta):
    b0,b1,b1d=kick(v,delta); b0x,b1x=dx(b0),dx(b1); em=xexp(-2*b0)
    q=I(1,Y); A=q+Y; Bz=b1+zz(A,2); Ax=dx(A); qx=dx(q); Yx=dx(Y); chi=-zz(I(1,mul(Bz,Bz)),2)
    ph=mul(b1,Ax)+mul(b1x,A)+zz(mul(A,Ax),2); Xi=-2*I(3,ph); X=-mul(b1,b1x)+zz(Xi,2); P=2*(b1x-2*mul(b0x,b1)+2*mul(tau,b1))
    om=chi-2*zz(b1)-2*zz(q,3); E0=entire(om,0); E=mul(em,E0); c2=-I(1,mul(Bz,Bz)); omz=zz(c2)-2*b1-2*zz(q,2); E1=mul(omz,entire(om,1)); E2=c2-2*zz(q)+mul(omz,omz,entire(om,2))
    R=-2*Ax+4*mul(b0x,A)-4*mul(tau,A)+4*zz(mul(b1x,A)+mul(b1,qx))+4*zz(mul(qx,A),3)+2*zz(Xi)-2*zz(ph)
    NN=N+zz(I(0,R)); W=P+zz(NN); V=mul(P,I(1,E))+zz(I(2,mul(E,NN))); Vz=dz(V); V1=I(0,Vz); EW2=.25*mul(E,W,W)
    f2=-1.5*mul(b1,b1)+mul(em,KK+dx(b0x)+3*mul(tau,b0x)-2*mul(b0x,b0x)); chh=-2*mul(b1,I(3,A))-zz(I(5,mul(A,A)),2)
    Q0=4*mul(b0x,b0x)-6*mul(tau,b0x)-2*dx(b0x)-2*KK; Q1=8*mul(b0x,b1x)-6*mul(tau,b1x)-2*dx(b1x)
    Q2=4*mul(b1x,b1x)+8*zz(mul(qx,b0x))+8*zz(mul(qx,b1x),2)+4*zz(mul(qx,qx),4)-2*mul(b0x+zz(b1x)+zz(qx,3),X)-6*zz(mul(tau,qx))-2*zz(dx(qx))+.5*zz(mul(X,X),2)+mul(tau,X)+dx(X)
    G0=-3*chh-3*mul(c2,c2,entire(chi,2))+dt_(V1-.5*Vz)+EW2+.5*mul(em,mul(E0,Q2)+mul(E1,Q1)+mul(E2,Q0))
    G=I(0,G0); F=one+zz(F1)+zz(f2,2)-2*zz(m,3)+zz(G,4)
    return dict(b0=b0,b1=b1,b1d=b1d,b0x=b0x,b1x=b1x,em=em,q=q,A=A,Bz=Bz,Yx=Yx,qx=qx,chi=chi,X=X,E=E,V=V,Vz=Vz,G=G,G0=G0,F=F,EW2=EW2,f2=f2,B=b0+zz(b1)+zz(q,3),U=U0+zz(V,2))
def rhs(v,u,delta):
    Y,N,m=u; g=geom(v,Y,N,m,delta); A,Bz,V,Vz,b0x,b1,b1x,b1d,em,qx,X=[g[k] for k in ('A','Bz','V','Vz','b0x','b1','b1x','b1d','em','qx','X')]
    r=mul(g['F'],dz(A))+2*mul(F1,A)-2*mul(U0,g['Yx'])+2*zz(mul(A,g['f2']-2*zz(m)+zz(g['G'],2)))+mul(Bz,-2*m+zz(g['G']+g['G0']))-mul(b0x,Vz)-mul(b1x+zz(qx,2),2*V+zz(Vz))\
      -2*zz(mul(g['Yx'],V),2)-mul(Bz,dt_(V))-.5*(dx(Vz)-mul(tau,Vz))+g['EW2']+mul(g['E'],.25*zz(mul(X,X),2)-.5*mul(tau,X)+.5*dx(X))
    q0=np.zeros_like(Y); q0[0]=g['q'][0]; a1,a2=b0x,dx(b0x); a3,a4=dx(a2),dx(dx(a2)); p,p1=b1,b1x; p2=dx(p1); p3=dx(p2); T,T2=tau,mul(tau,tau); pp=mul(p,p); d1,d2=dx(b1d),dx(dx(b1d))
    LN=mul(p,d1)-3*mul(p1,b1d)+mul(pp,U2+mul(T,U1)-mul(T2+KK,U0))-mul(T,U0,p,p1)+mul(U0,p,p2)-3*mul(U0,p1,p1)+6*mul(T-a1,pp,p)+9*mul(pp,p1)\
       +mul(em,p,6*mul(T2,a1)+12*mul(T,a1,a1)-6*mul(T,a2)+10*mul(KK,a1)-2*K1-8*mul(a1,a1,a1)+12*mul(a1,a2)-2*a3)
    Nv=-2*dx(m)-mul(U0,dx(N))-mul(2*U1+mul(T,U0),N)-6*(dx(q0)+2*mul(T-a1,q0))+LN
    sq=b1d+mul(U0,p1)+.5*mul(U1+mul(T,U0),p)
    lm=.5*d2+mul(1.5*T-2*a1,d1)-mul(KK+3*mul(T,a1)-2*mul(a1,a1)+a2,b1d)\
       +mul(U0,.5*p3+mul(1.75*T-2*a1,p2)+mul(.25*T2-4*mul(T,a1)-1.5*KK+2*mul(a1,a1)-a2,p1)+mul(-mul(T2,T)-.5*mul(T2,a1)-1.5*mul(T,KK)+mul(T,a1,a1)-.5*mul(T,a2)+mul(KK,a1),p))\
       +mul(U1,1.25*p2+mul(2.75*T-3*a1,p1)+mul(T2-2.5*mul(T,a1)-.5*KK+mul(a1,a1)-.5*a2,p))+mul(U2,p1+mul(T-a1,p))\
       +mul(pp,-2*T2-2*mul(T,a1)-2*KK+2*mul(a1,a1)-2*a2)+mul(p,.25*mul(T,p1)-.5*mul(a1,p1)+.25*p2)-.25*mul(p1,p1)
    l4=-.75*mul(T2,T,a1)-3*mul(T2,a1,a1)+.75*mul(T2,a2)-.25*mul(T,KK,a1)-.25*mul(T,K1)-7*mul(T,a1,a1,a1)+7.5*mul(T,a1,a2)-mul(T,a3)-6.5*mul(KK,a1,a1)+2*mul(KK,a2)+2.25*mul(K1,a1)-.25*K2\
       +4*mul(a1,a1,a1,a1)-9*mul(a1,a1,a2)+2.5*mul(a1,a3)+1.5*mul(a2,a2)-.25*a4
    mv=-mul(U0,dx(m))-1.5*mul(U1+mul(T,U0),m)-3*mul(b1,q0)-.25*mul(em,dx(N)+mul(T-2*a1,N))+mul(sq,sq)+1.5*mul(pp,pp)+mul(em,lm)+mul(em,em,l4)
    return [r/2,Nv,mv]
def run(delta,n1,nstop):
    u=[Y0.copy(),N0.copy(),m0.copy()]; H=delta/n1; hist={0:u}
    for n in range(nstop):
        v=n*H; k1=rhs(v,u,delta); k2=rhs(v+H/2,[a+H/2*b for a,b in zip(u,k1)],delta); k3=rhs(v+H/2,[a+H/2*b for a,b in zip(u,k2)],delta); k4=rhs(v+H,[a+H*b for a,b in zip(u,k3)],delta)
        u=[a+H/6*(p+2*q+2*r+s) for a,p,q,r,s in zip(u,k1,k2,k3,k4)]; hist[n+1]=u
    return hist
def ricci_residual(arg):
    n0,z0,x0,sv=arg; delta=0.3; n1=200; h=run(delta,n1,n0+3*max(sv)+1); H=delta/n1; res=[]; pv=np.polynomial.polynomial.polyval2d
    def metric(n,z,x):
        g=geom(n*H,*h[n],delta); ch,F,B,U=[pv(z,x,g[k]) for k in ('chi','F','B','U')]; c=cf(x); G=np.zeros((4,4))
        G[0,0]=-np.exp(ch)*F+np.exp(2*B)*U*U; G[0,1]=G[1,0]=-np.exp(ch); G[0,2]=G[2,0]=-np.exp(2*B)*U; G[2,2]=np.exp(2*B); G[3,3]=np.exp(-2*B)*c*c
        return G/z**2
    c1=np.array([-1/60,3/20,-3/4,0,3/4,-3/20,1/60]); c2=np.array([1/90,-3/20,3/2,-49/18,3/2,-3/20,1/90]); off=range(-3,4)
    for s_v in sv:
        sz=.005*s_v; hh=(s_v*H,sz,sz); cache={}; unit=np.eye(3,dtype=int)
        def f(o):
            o=tuple(int(t) for t in o)
            if o not in cache: cache[o]=metric(n0+o[0]*s_v,z0+o[1]*sz,x0+o[2]*sz)
            return cache[o]
        g=f((0,0,0)); dg=np.zeros((4,4,4)); ddg=np.zeros((4,4,4,4))
        for a in range(3):
            dg[a]=sum(c1[k+3]*f(k*unit[a]) for k in off)/hh[a]; ddg[a,a]=sum(c2[k+3]*f(k*unit[a]) for k in off)/hh[a]**2
            for b in range(a):
                ddg[a,b]=ddg[b,a]=sum(c1[k+3]*c1[l+3]*f(k*unit[a]+l*unit[b]) for k in off for l in off if k and l)/hh[a]/hh[b]
        gi=np.linalg.inv(g); L=.5*(np.einsum('bda->dab',dg)+np.einsum('adb->dab',dg)-np.einsum('dab->dab',dg)); Gam=np.einsum('cd,dab->cab',gi,L)
        Rie=.5*(np.einsum('bcad->abcd',ddg)+np.einsum('adbc->abcd',ddg)-np.einsum('acbd->abcd',ddg)-np.einsum('bdac->abcd',ddg))+np.einsum('ebc,ead->abcd',L,Gam)-np.einsum('ebd,eac->abcd',L,Gam)
        Ri=np.einsum('ac,abcd->bd',gi,Rie); fr=np.diag([z0]*4); res.append(np.abs(fr@(Ri+3*g)@fr).max())
    gg=geom(n0*H,*h[n0],delta); return n0/n1,z0,x0,res,np.abs(fr@Ri@fr).max(),np.abs(Rie).max()*z0**4,pv(z0,x0,gg['F']),pv(z0,x0,gg['U'])
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    sv=(8,4,2,1); print('max|Ric+3g| (all components, frame z d_a), delta=0.3, finite-difference steps h_v=s*delta/200, h_z=h_x=0.005 s; s =',sv)
    with ProcessPoolExecutor(4) as ex:
        for r in ex.map(ricci_residual,[(60,.25,.15,sv),(100,.3,-.15,sv),(140,.2,.2,sv),(225,.25,.1,sv)]):
            print('  v/delta=%.2f z=%.2f x=%5.2f : '%r[:3]+' '.join('%.2e'%t for t in r[3])+'   (max|Ric|=%.2f, max|Riem|=%.2f, F=%.3f, U=%.3f)'%r[4:])
