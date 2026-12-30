# Own implementation of the approximate solution (5.4) with exact 2-jets (value, gradient, Hessian) in Cartesian x.
import numpy as np, math
from scipy.optimize import brentq
class Jet:
    __slots__=('v','g','h')
    def __init__(s,v,g,h): s.v,s.g,s.h=v,g,h
    @staticmethod
    def const(c,n): return Jet(np.full(n,float(c)),np.zeros((3,n)),np.zeros((3,3,n)))
    def __add__(s,o):
        if isinstance(o,Jet): return Jet(s.v+o.v,s.g+o.g,s.h+o.h)
        return Jet(s.v+o,s.g,s.h)
    __radd__=__add__
    def __neg__(s): return Jet(-s.v,-s.g,-s.h)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if isinstance(o,Jet):
            cr=s.g[:,None]*o.g[None,:]
            return Jet(s.v*o.v,s.v*o.g+o.v*s.g,s.v*o.h+o.v*s.h+cr+cr.transpose(1,0,2))
        return Jet(s.v*o,s.g*o,s.h*o)
    __rmul__=__mul__
    def f(s,f0,f1,f2):
        return Jet(f0,f1*s.g,f1*s.h+f2*s.g[:,None]*s.g[None,:])
    def pw(s,p): return s.f(s.v**p,p*s.v**(p-1),p*(p-1)*s.v**(p-2))
    def inv(s): return s.pw(-1.0)
    def __truediv__(s,o):
        if isinstance(o,Jet): return s*o.inv()
        return s*(1.0/o)
    def __rtruediv__(s,o): return s.inv()*o
def coords(x):
    n=x.shape[1]; e=np.eye(3)
    return [Jet(x[i].copy(),np.repeat(e[i][:,None],n,1),np.zeros((3,3,n))) for i in range(3)]
def chi012(t):
    # smooth cut-off: 1 on [0,1], 0 on [2,oo); returns value, first, second derivative
    t=np.asarray(t,float); v=np.where(t<=1,1.0,0.0); d=np.zeros_like(t); dd=np.zeros_like(t)
    m=(t>1)&(t<2); a=2-t[m]; b=t[m]-1
    # v = 1/(1+exp(q)), q = 1/a - 1/b
    q=1/a-1/b; q1=1/a**2+1/b**2; q2=2/a**3-2/b**3
    with np.errstate(over='ignore',invalid='ignore'):
        s=1/(1+np.exp(np.clip(q,-700,700)))
    v[m]=s; w=s*(1-s); d[m]=-w*q1; dd[m]=-w*q2+w*(1-2*s)*q1**2
    return v,d,dd
def chi(j,scale):
    k=j*(1.0/scale); return k.f(*chi012(k.v))
def configs():
    ph=(1+5**.5)/2; C={}
    for n in (3,4,5,6,7): C['%d-gon'%n]=np.array([[math.cos(2*math.pi*k/n),math.sin(2*math.pi*k/n),0] for k in range(n)])
    C['tetra']=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/3**.5
    C['octa']=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)
    C['cube']=np.array([[a,b,c] for a in(1,-1) for b in(1,-1) for c in(1,-1)])/3**.5
    I=[]
    for a in (1,-1):
        for b in (ph,-ph): I+= [[0,a,b],[a,b,0],[b,0,a]]
    I=np.array(I,float); C['icosa']=I/np.linalg.norm(I[0])
    Dd=[[a,b,c] for a in(1,-1) for b in(1,-1) for c in(1,-1)]
    for a in (1/ph,-1/ph):
        for b in (ph,-ph): Dd+=[[0,a,b],[a,b,0],[b,0,a]]
    C['dodeca']=np.array(Dd,float)/3**.5
    return C
class Glue:
    def __init__(s,P,m,sp,r1=None):
        s.P=P=np.asarray(P,float); s.m=m; s.s=sp; n=len(P)
        d=[np.linalg.norm(P[0]-P[b]) for b in range(1,n)]
        s.sigma=sum(1/(2*x) for x in d); s.beta=min(d)/8
        s.D=(s.sigma*m)**(1/3); s.R=sp*s.D; s.q=s.R*P; s.c=s.sigma/s.R; s.r1=m**.5 if r1 is None else r1
        c,R=s.c,s.R
        s.mu=brentq(lambda mu:mu-m*(1-R*R/4)*(1-mu*c)**3/(1+mu*c),0,2*m,xtol=1e-30,rtol=1e-15)
        mu=s.mu
        s.PhiR=1+R*R/4; s.N0R=(1-R*R/4)/s.PhiR
        s.A=1/((1-mu*c)**2*s.PhiR); s.B=s.N0R*(1-mu*c)/(1+mu*c); s.Ms=s.A*mu
        s.mup=mu/(1-mu*c); s.mum=mu/(1+mu*c)
        s.gamma=-R/(1-R**4/16)+mu*s.sigma/R**2
    def smallness(s): return (16*s.mu<=s.r1, 4*s.r1<=s.beta*s.D, s.R+s.beta*s.D<=.25)
    def inner(s,X,a):
        z=[X[i]-s.q[a,i] for i in range(3)]
        rho=(z[0]*z[0]+z[1]*z[1]+z[2]*z[2]).pw(.5); Ha=0.5*rho.inv()
        N=s.B*(1-s.mu*Ha)*(1+s.mu*Ha).inv(); u=(s.A**.5)*(1+s.mu*Ha)
        return N,u,rho,z
    def outer(s,X):
        r2=X[0]*X[0]+X[1]*X[1]+X[2]*X[2]; Phi=1+r2*.25; N0=(2-Phi)*Phi.inv()
        H=None
        for a in range(len(s.P)):
            z=[X[i]-s.q[a,i] for i in range(3)]; h=0.5*(z[0]*z[0]+z[1]*z[1]+z[2]*z[2]).pw(-.5)
            H=h if H is None else H+h
        if np.max(r2.v)>0.25: H=H*chi(r2.pw(.5),0.5)
        psi=1+s.mup*H; phi=1-s.mum*H
        return N0*phi*psi.inv(), psi*Phi.pw(-.5)
    def metric(s,x):
        # returns N,u jets of the glued metric N^2 dtau^2+u^4|dx|^2
        X=coords(x); No,uo=s.outer(X); N2=No*No; u4=uo.pw(4)
        for a in range(len(s.P)):
            Ni,ui,rho,_=s.inner(X,a)
            if np.min(rho.v)<2*s.r1:
                ch=chi(rho,s.r1); N2=N2+ch*(Ni*Ni-No*No); u4=u4+ch*(ui.pw(4)-uo.pw(4))
        return N2.pw(.5),u4.pw(.25)
def Efield(N,u):
    # conformal formulas (checked in s2c): (Ein+3g)_tautau, (Ein+3g)_ij
    P=N*u; a=u.g/u.v; b=P.g/P.v; lu=np.einsum('iik->k',u.h); lP=np.einsum('iik->k',P.h)
    I=np.eye(3)[:,:,None]
    Eij=-(u.h/u.v+P.h/P.v)+3*(a[:,None]*b[None]+b[:,None]*a[None])+I*(lu/u.v+lP/P.v-2*(a*b).sum(0)+3*u.v**4)
    Ett=N.v**2*(3+4*u.v**-5*lu)
    return Ett,Eij
def hess(N,u,ph):
    # 2 Hess phi for the static metric N^2 dtau^2+u^4|dx|^2 (phi static): returns (tautau, ij)
    a=u.g/u.v; I=np.eye(3)[:,:,None]
    G=2*(a[:,None]*ph.g[None]+ph.g[:,None]*a[None]-I*(a*ph.g).sum(0))
    return 2*N.v*(N.g*ph.g).sum(0)/u.v**4, 2*(ph.h-G)
def inner_prod(N,u,S,T): return S[0]*T[0]/N.v**4+np.einsum('ijk,ijk->k',S[1],T[1])/u.v**8
def sphere_quad(nt,nphi,axis):
    c,w=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*np.arange(nphi)/nphi
    axis=axis/np.linalg.norm(axis); t=np.array([1,0,0.]) if abs(axis[0])<.6 else np.array([0,1.,0]); e1=np.cross(axis,t); e1/=np.linalg.norm(e1); e2=np.cross(axis,e1)
    C,Ph=np.meshgrid(c,ph,indexing='ij'); Sn=np.sqrt(1-C**2)
    om=(C[...,None]*axis+Sn[...,None]*(np.cos(Ph)[...,None]*e1+np.sin(Ph)[...,None]*e2)).reshape(-1,3).T
    W=np.repeat(w[:,None],nphi,1).ravel()*2*np.pi/nphi
    return om,W
