# own implementation of the glued metric of Section 5 with 2nd order jets (longdouble)
import numpy as np
LD=np.longdouble
class Jet:
    __slots__=('v','g','h')
    def __init__(s,v,g=None,h=None):
        s.v=v; n=v.shape
        s.g=np.zeros((3,)+n,LD) if g is None else g
        s.h=np.zeros((3,3)+n,LD) if h is None else h
    def _c(o,like): return o if isinstance(o,Jet) else Jet(np.full(like.v.shape,LD(o)))
    def __add__(a,b): b=Jet._c(b,a); return Jet(a.v+b.v,a.g+b.g,a.h+b.h)
    __radd__=__add__
    def __neg__(a): return Jet(-a.v,-a.g,-a.h)
    def __sub__(a,b): return a+(-Jet._c(b,a))
    def __rsub__(a,b): return Jet._c(b,a)-a
    def __mul__(a,b):
        b=Jet._c(b,a)
        o=a.g[:,None]*b.g[None,:]
        return Jet(a.v*b.v,a.g*b.v+b.g*a.v,a.h*b.v+b.h*a.v+o+np.swapaxes(o,0,1))
    __rmul__=__mul__
    def fun(a,f0,f1,f2): return Jet(f0,f1*a.g,f1*a.h+f2*(a.g[:,None]*a.g[None,:]))
    def pw(a,p): return a.fun(a.v**p,p*a.v**(p-1),p*(p-1)*a.v**(p-2))
    def __truediv__(a,b): b=Jet._c(b,a); return a*b.pw(-1)
    def __rtruediv__(a,b): return Jet._c(b,a)*a.pw(-1)
    def __pow__(a,p): return a.pw(p)
def coords(X):
    return [Jet(X[i],np.stack([np.full(X[i].shape,LD(1 if i==j else 0)) for j in range(3)])) for i in range(3)]
def chi_jet(u):
    # smooth cut-off chi(t): 1 for t<=1, 0 for t>=2 ; chi = E(2-t)/(E(2-t)+E(t-1)), E(s)=exp(-1/s)
    t=u.v
    def E(s):
        s_=np.where(s>0,s,1); e=np.where(s>0,np.exp(-1/s_),0); return e, np.where(s>0,e/s_**2,0), np.where(s>0,e*(1/s_**4-2/s_**3),0)
    a0,a1,a2=E(2-t); b0,b1,b2=E(t-1)
    a1=-a1
    S0=a0+b0; S1=a1+b1; S2=a2+b2
    c0=a0/S0; c1=(a1-c0*S1)/S0; c2=(a2-2*c1*S1-c0*S2)/S0
    return u.fun(c0,c1,c2)
class Conf:
    def __init__(s,P,m,sv):
        P=np.array(P,LD); s.P=P/np.sqrt((P**2).sum(1))[:,None]; n=len(P)
        d=np.sqrt(((s.P[:,None]-s.P[None])**2).sum(-1)); 
        sig=[sum(1/(2*d[a,b]) for b in range(n) if b!=a) for a in range(n)]
        assert max(sig)-min(sig)<1e-15
        s.sig=sig[0]; s.m=LD(m); s.s=LD(sv); s.D=(s.sig*s.m)**(LD(1)/3); s.R=s.s*s.D; s.q=s.R*s.P; s.c=s.sig/s.R; s.r1=s.m**LD(.5)
        s.beta=(d+10*np.eye(n)).min()/8
        mu=s.m
        for _ in range(200): mu=s.m*(1-s.R**2/4)*(1-mu*s.c)**3/(1+mu*s.c)
        s.mu=mu
        Ph=1+s.R**2/4; N0=(1-s.R**2/4)/Ph
        s.A=1/((1-mu*s.c)**2*Ph); s.B=N0*(1-mu*s.c)/(1+mu*s.c); s.Ms=s.A*mu
        assert abs(s.A*mu-s.m*s.B)<1e-17*s.m*100
        s.gam=-s.R/(1-s.R**4/16)+mu*s.sig/s.R**2
        s.n=n
    def conds(s): return dict(c16=float(16*s.mu/s.r1),c4=float(4*s.r1/(s.beta*s.D)),c3=float(s.R+s.beta*s.D),c3b=float(s.R+2*s.beta*s.D))
    def fields(s,X,a=0,which='glued'):
        """X absolute = q_a + Z ; pass Z (relative to q_a) for precision"""
        z=coords(X)
        x=[z[i]+s.q[a][i] for i in range(3)]
        mu=s.mu
        rho2=z[0]*z[0]+z[1]*z[1]+z[2]*z[2]; rho=rho2.pw(LD(.5))
        Ha=0.5/rho
        H=Ha
        for b in range(s.n):
            if b==a: continue
            w=[z[i]+(s.q[a][i]-s.q[b][i]) for i in range(3)]
            H=H+0.5*(w[0]*w[0]+w[1]*w[1]+w[2]*w[2]).pw(LD(-.5))
        r2=x[0]*x[0]+x[1]*x[1]+x[2]*x[2]
        Phi=1+r2*LD(.25); N0=(1-r2*LD(.25))/Phi
        chi0=chi_jet(2*r2.pw(LD(.5))) if which!='nochi0' else Jet(np.ones_like(X[0]))
        psi=1+(mu/(1-mu*s.c))*chi0*H; phi=1-(mu/(1+mu*s.c))*chi0*H
        No=N0*phi/psi; g_tt_o=No*No; g_s_o=psi**4/(Phi*Phi)
        Ni=s.B*(1-mu*Ha)/(1+mu*Ha); g_tt_i=Ni*Ni; g_s_i=s.A**2*(1+mu*Ha)**4
        ca=chi_jet(rho/s.r1)
        gt=ca*g_tt_i+(1-ca)*g_tt_o; gs=ca*g_s_i+(1-ca)*g_s_o
        return dict(gt=gt,gs=gs,gti=g_tt_i,gsi=g_s_i,gto=g_tt_o,gso=g_s_o,z=z,rho=rho)
def EinP3(gt,gs):
    """(Ein+3g) components for g=gt dtau^2+gs|dx|^2 : returns Ett, Eij"""
    u=gs.pw(LD(.25)); N=gt.pw(LD(.5)); P=N*u
    a=u.g/u.v; b=P.g/P.v
    lu=(u.h[0,0]+u.h[1,1]+u.h[2,2])/u.v; lP=(P.h[0,0]+P.h[1,1]+P.h[2,2])/P.v
    ab=(a*b).sum(0)
    E=-(u.h/u.v+P.h/P.v)+3*(a[:,None]*b[None,:]+b[:,None]*a[None,:])
    for i in range(3): E[i,i]+=lu+lP-2*ab+3*u.v**4
    Et=gt.v*(3+4*u.v**-5*(lu*u.v))
    return Et,E
def Ta(s,f,a=0):
    """T_a=2 Hess phi_a wrt g_in ; returns Ttt,Tij"""
    z=f['z']; p=s.P[a]
    zp=z[0]*p[0]+z[1]*p[1]+z[2]*p[2]; r2=z[0]*z[0]+z[1]*z[1]+z[2]*z[2]
    ph=s.A*zp*(1+s.mu**2/4*r2.pw(-1))
    gs,gt=f['gsi'],f['gti']
    dl=gs.g/gs.v/2  # d(log sqrt gs)
    T=ph.h-(dl[:,None]*ph.g[None,:]+ph.g[:,None]*dl[None,:])
    dd=(dl*ph.g).sum(0)
    for i in range(3): T[i,i]+=dd
    Tt=(gt.g*ph.g).sum(0)/gs.v/2
    return 2*Tt,2*T
def polygon(n): return [[np.cos(2*np.pi*LD(j)/n),np.sin(2*np.pi*LD(j)/n),0] for j in range(n)]
# exact longdouble pi
PI=LD('3.14159265358979323846264338327950288')
def polygon(n): return [[np.cos(2*PI*j/n),np.sin(2*PI*j/n),LD(0)] for j in range(n)]
gr=(1+np.sqrt(LD(5)))/2
import itertools
def cyc(v): return [v,(v[1],v[2],v[0]),(v[2],v[0],v[1])]
SOL={'tetra':[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)],
 'octa':[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)],
 'cube':list(itertools.product((1,-1),repeat=3)),
 'icosa':[w for a in (1,-1) for b in (1,-1) for w in cyc((0,a,b*gr))],
 'dodeca':list(itertools.product((1,-1),repeat=3))+[w for a in (1,-1) for b in (1,-1) for w in cyc((0,a/gr,b*gr))]}
def sphere(nt,nph,p):
    x,w=np.polynomial.legendre.leggauss(nt); x=x.astype(LD); w=w.astype(LD)
    ph=2*PI*(np.arange(nph)+LD(.5))/nph
    p=np.array(p,LD); e1=np.cross(p,np.array([LD(.3),LD(.5),LD(-.7)])); e1/=np.sqrt((e1**2).sum()); e2=np.cross(p,e1)
    st=np.sqrt(1-x**2)
    dirs=x[:,None,None]*p+st[:,None,None]*(np.cos(ph)[None,:,None]*e1+np.sin(ph)[None,:,None]*e2)
    W=np.repeat(w[:,None],nph,1)*2*PI/nph
    return dirs.reshape(-1,3).T,W.reshape(-1)
