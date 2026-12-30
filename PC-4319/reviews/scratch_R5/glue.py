"""R5: own implementation of the glued metric of Section 5 with exact 2-jets (value, gradient, Hessian), vectorised numpy (longdouble)."""
import numpy as np
LD=np.longdouble
class Jet:
    __slots__=('v','g','h')
    def __init__(s,v,g,h): s.v,s.g,s.h=v,g,h
    @staticmethod
    def const(c,n): return Jet(np.full(n,c,dtype=LD),np.zeros((n,3),dtype=LD),np.zeros((n,3,3),dtype=LD))
    def _c(s,o): return o if isinstance(o,Jet) else Jet.const(LD(o),len(s.v))
    def __add__(s,o): o=s._c(o); return Jet(s.v+o.v,s.g+o.g,s.h+o.h)
    __radd__=__add__
    def __neg__(s): return Jet(-s.v,-s.g,-s.h)
    def __sub__(s,o): return s+(-s._c(o))
    def __rsub__(s,o): return s._c(o)-s
    def __mul__(s,o):
        o=s._c(o); gg=s.g[:,:,None]*o.g[:,None,:]
        return Jet(s.v*o.v,s.g*o.v[:,None]+o.g*s.v[:,None],s.h*o.v[:,None,None]+o.h*s.v[:,None,None]+gg+np.swapaxes(gg,1,2))
    __rmul__=__mul__
    def fn(s,f0,f1,f2):
        return Jet(f0,f1[:,None]*s.g,f1[:,None,None]*s.h+f2[:,None,None]*s.g[:,:,None]*s.g[:,None,:])
    def pow(s,p): p=LD(p); return s.fn(s.v**p,p*s.v**(p-1),p*(p-1)*s.v**(p-2))
    def inv(s): return s.pow(-1)
    def __truediv__(s,o): return s*(s._c(o).inv())
def coord(x):
    n=len(x); out=[]
    for i in range(3):
        g=np.zeros((n,3),dtype=LD); g[:,i]=1
        out.append(Jet(x[:,i].astype(LD),g,np.zeros((n,3,3),dtype=LD)))
    return out
def chi_fun(t):
    """C^infty cutoff: 1 on [0,1], 0 on [2,inf). returns chi, chi', chi''"""
    t=t.astype(LD); c0=np.where(t<=1,LD(1),LD(0)); c1=np.zeros_like(t); c2=np.zeros_like(t)
    I=(t>1)&(t<2); a=2-t[I]; b=t[I]-1   # chi=ga/(ga+gb), ga=exp(-1/a), gb=exp(-1/b)
    # q=log(gb/ga)=1/a-1/b ; chi=1/(1+e^q)
    q=1/a-1/b; q1=1/a**2+1/b**2; q2=2/a**3-2/b**3
    e=1/(1+np.exp(q)); de=-e*(1-e); dde=e*(1-e)*(1-2*e)
    c0[I]=e; c1[I]=de*q1; c2[I]=dde*q1**2+de*q2
    return c0,c1,c2
def chi(J): return J.fn(*chi_fun(J.v))
def configs():
    out={}
    for n in (3,4,5): out['%d-gon'%n]=np.array([[np.cos(2*np.pi*j/n),np.sin(2*np.pi*j/n),0] for j in range(n)])
    out['tetra']=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3)
    out['octa']=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],float)
    g=(1+5**.5)/2
    out['icosa']=np.array([[0,a,b*g] for a in(1,-1) for b in(1,-1)]+[[a,b*g,0] for a in(1,-1) for b in(1,-1)]+[[b*g,0,a] for a in(1,-1) for b in(1,-1)])/np.sqrt(1+g*g)
    return out
class Glue:
    def __init__(S,P,m,s):
        S.P=np.array(P,dtype=LD); S.P/=np.sqrt((S.P**2).sum(1))[:,None]
        S.m=LD(m); S.s=LD(s); n=len(S.P)
        dist=lambda a,b: np.sqrt(((S.P[a]-S.P[b])**2).sum())
        S.sigma=sum(1/(2*dist(0,b)) for b in range(1,n))
        S.D=(S.sigma*S.m)**(LD(1)/3); S.R=S.s*S.D; S.q=S.R*S.P; S.c=S.sigma/S.R; S.r1=np.sqrt(S.m)
        S.beta=min(dist(a,b) for a in range(n) for b in range(a))/8
        mu=S.m
        for _ in range(200): mu=S.m*(1-S.R**2/4)*(1-mu*S.c)**3/(1+mu*S.c)
        S.mu=mu; S.mup=mu/(1-mu*S.c); S.mum=mu/(1+mu*S.c)
        S.Phiq=1+S.R**2/4; S.N0q=(1-S.R**2/4)/S.Phiq
        S.A=1/((1-mu*S.c)**2*S.Phiq); S.B=S.N0q*(1-mu*S.c)/(1+mu*S.c); S.Ms=S.A*mu
        S.gamma=-S.R/(1-S.R**4/16)+mu*S.sigma/S.R**2
        S.ok=(16*mu<=S.r1,4*S.r1<=S.beta*S.D,S.R+S.beta*S.D<=0.25)
    def Hs(S,X):
        H=[]
        for q in S.q:
            r2=None
            for i in range(3):
                d=X[i]-q[i]; r2=d*d if r2 is None else r2+d*d
            H.append((r2.pow(LD(-1)/2))*LD(0.5))
        return H
    def inner(S,X,a):
        Ha=S.Hs(X)[a]; mH=S.mu*Ha
        N=S.B*((1-mH)/(1+mH)); return N*N, (S.A**2)*(1+mH).pow(4)
    def outer(S,X):
        H=S.Hs(X); Ht=H[0]
        for h in H[1:]: Ht=Ht+h
        r2=X[0]*X[0]+X[1]*X[1]+X[2]*X[2]
        ch=chi((r2*LD(4)).pow(LD(0.5))) if np.any(r2.v>0.2499) else Jet.const(LD(1),len(r2.v))
        psi=1+S.mup*(ch*Ht); phi=1-S.mum*(ch*Ht)
        Phi=1+r2*LD(0.25); N0=(1-r2*LD(0.25))/Phi
        N=N0*phi/psi
        return N*N, psi.pow(4)*Phi.pow(-2)
    def metric(S,X):
        No,Uo=S.outer(X); n=len(No.v)
        N2,U=No,Uo
        for a in range(len(S.q)):
            z2=None
            for i in range(3):
                d=X[i]-S.q[a][i]; z2=d*d if z2 is None else z2+d*d
            if np.all(z2.v>=4*S.r1**2): continue
            ca=chi((z2*(1/S.r1**2)).pow(LD(0.5)))
            Ni,Ui=S.inner(X,a)
            N2=N2+ca*(Ni-No); U=U+ca*(Ui-Uo)
        return N2,U
def ein3(N2,U):
    """(Ein+3g) of N2 dtau^2+U|dx|^2 (jets) -> (E_tt, E_ij) using u=U^{1/4},P=N u  (Appendix B, verified in s3)"""
    N=N2.pow(LD(0.5)); u=U.pow(LD(0.25)); P=N*u
    a=u.g/u.v[:,None]; b=P.g/P.v[:,None]
    lu=np.trace(u.h,axis1=1,axis2=2)/u.v; lP=np.trace(P.h,axis1=1,axis2=2)/P.v
    ab=a[:,:,None]*b[:,None,:]
    I=np.eye(3,dtype=LD)[None]
    E=-(u.h/u.v[:,None,None]+P.h/P.v[:,None,None])+3*(ab+np.swapaxes(ab,1,2))+I*(lu+lP-2*(a*b).sum(1)+3*u.v**4)[:,None,None]
    Et=N2.v*(3+4*u.v**-4*lu)
    return Et,E
def normE(Et,E,N2,U): return np.sqrt((Et/N2.v)**2+(E**2).sum((1,2))/U.v**2)
def Ta(S,X,a):
    """T_a=2 Hess phi_a w.r.t. g_in"""
    p=S.P[a]; z=[X[i]-S.q[a][i] for i in range(3)]
    zp=z[0]*p[0]+z[1]*p[1]+z[2]*p[2]; z2=z[0]*z[0]+z[1]*z[1]+z[2]*z[2]
    ph=S.A*(zp*(1+(S.mu**2/4)*z2.inv()))
    N2,U=S.inner(X,a)
    w=U.g/(2*U.v[:,None])
    gw=(ph.g*w).sum(1)
    o=ph.g[:,:,None]*w[:,None,:]; I=np.eye(3,dtype=LD)[None]
    T=2*(ph.h-o-np.swapaxes(o,1,2)+I*gw[:,None,None])
    Tt=(N2.g*ph.g).sum(1)/U.v
    return Tt,T
