# Own implementation of the approximate solution of Section 5 and of J_1 (Section 8), with 2-jets in long double.
import numpy as np, itertools, sys
LD=np.longdouble
class Jet:
    __slots__=('v','g','h')
    def __init__(s,v,g,h): s.v,s.g,s.h=v,g,h
    def __add__(s,o):
        if isinstance(o,Jet): return Jet(s.v+o.v,s.g+o.g,s.h+o.h)
        return Jet(s.v+o,s.g,s.h)
    __radd__=__add__
    def __neg__(s): return Jet(-s.v,-s.g,-s.h)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if isinstance(o,Jet):
            return Jet(s.v*o.v, s.g*o.v[...,None]+o.g*s.v[...,None],
              s.h*o.v[...,None,None]+o.h*s.v[...,None,None]+s.g[...,:,None]*o.g[...,None,:]+o.g[...,:,None]*s.g[...,None,:])
        return Jet(s.v*o,s.g*o,s.h*o)
    __rmul__=__mul__
    def fun(s,f,f1,f2):
        return Jet(f,f1[...,None]*s.g,f1[...,None,None]*s.h+f2[...,None,None]*s.g[...,:,None]*s.g[...,None,:])
    def pow(s,p):
        v=s.v; return s.fun(v**p,p*v**(p-1),p*(p-1)*v**(p-2))
    def inv(s): return s.pow(-1)
    def __truediv__(s,o):
        if isinstance(o,Jet): return s*o.inv()
        return s*(1/LD(o))
    def __rtruediv__(s,o): return s.inv()*o
    def log(s): return s.fun(np.log(s.v),1/s.v,-1/s.v**2)
def coord(x):
    e=np.zeros(x.shape[:-1]+(3,3),LD)
    return [Jet(x[...,i],np.broadcast_to(np.eye(3,dtype=LD)[i],x.shape).copy(),e.copy()) for i in range(3)]
def bump(t):  # g(t)=exp(-1/t), t>0 with derivatives
    t=np.asarray(t,LD); v=np.zeros_like(t); d=np.zeros_like(t); dd=np.zeros_like(t)
    m=t>LD(1e-3)
    tt=t[m]; e=np.exp(-1/tt); v[m]=e; d[m]=e/tt**2; dd[m]=e*(1/tt**4-2/tt**3)
    return v,d,dd
def chi_fun(t):
    # chi = g(2-t)/(g(2-t)+g(t-1)) with first two derivatives
    a,a1,a2=bump(2-t); a1=-a1
    b,b1,b2=bump(t-1)
    s=a+b; s1=a1+b1; s2=a2+b2
    v=a/s; d=(a1*s-a*s1)/s**2
    dd=(a2*s-a*s2)/s**2-2*s1*(a1*s-a*s1)/s**3
    return v,d,dd
def chi(j):
    v,d,dd=chi_fun(j.v); return j.fun(v,d,dd)

def config(name):
    if name.startswith('gon'):
        n=int(name[3:]); return np.array([[np.cos(2*np.pi*LD(k)/n) if False else np.cos(2*LD(np.pi)*k/n),np.sin(2*LD(np.pi)*k/n),0] for k in range(n)],LD)
    if name=='tetra': P=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    if name=='octa': P=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    if name=='cube': P=list(itertools.product((1,-1),repeat=3))
    if name=='icosa':
        f=(1+np.sqrt(LD(5)))/2; P=[]
        for a in (1,-1):
            for b in (f,-f): P+= [(0,a,b),(a,b,0),(b,0,a)]
    if name=='dodeca':
        f=(1+np.sqrt(LD(5)))/2; P=list(itertools.product((1,-1),repeat=3))
        for a in (1/f,-1/f):
            for b in (f,-f): P+= [(0,a,b),(a,b,0),(b,0,a)]
    P=np.array(P,LD); return P/np.sqrt((P**2).sum(1))[:,None]

class Setup:
    def __init__(S,name,m,s,rexp=LD(1)/2):
        S.P=config(name); S.m=LD(m); S.s=LD(s)
        P=S.P; d=np.sqrt(((P[0]-P[1:])**2).sum(1))
        S.sigma=(1/(2*d)).sum(); S.D=(S.sigma*S.m)**(LD(1)/3); S.R=S.s*S.D; S.c=S.sigma/S.R
        S.r1=S.m**rexp; S.beta=d.min()/8
        mu=S.m
        for _ in range(200): mu=S.m*(1-S.R**2/4)*(1-mu*S.c)**3/(1+mu*S.c)
        S.mu=mu; S.q=S.R*P
        S.Phiq=1+S.R**2/4; S.Nq=(1-S.R**2/4)/S.Phiq
        S.A=1/((1-mu*S.c)**2*S.Phiq); S.B=S.Nq*(1-mu*S.c)/(1+mu*S.c); S.Ms=S.A*mu
        assert abs(S.Ms/(S.m*S.B)-1)<1e-15
        S.gamma=-S.R/(1-S.R**4/16)+mu*S.sigma/S.R**2
        S.mup=mu/(1-mu*S.c); S.mum=mu/(1+mu*S.c)
    def parts(S,x,a=0):
        X=coord(x)
        r2=X[0]*X[0]+X[1]*X[1]+X[2]*X[2]
        Phi=1+r2*(LD(1)/4); N0=(1-r2*(LD(1)/4))/Phi
        Hs=[]
        for q in S.q:
            z=[X[i]-q[i] for i in range(3)]
            rr=(z[0]*z[0]+z[1]*z[1]+z[2]*z[2]).pow(LD(1)/2); Hs.append((rr,rr.inv()*(LD(1)/2)))
        H=Hs[0][1]
        for k in range(1,len(Hs)): H=H+Hs[k][1]
        c0=chi(r2.pow(LD(1)/2)*2) if np.any(r2.v>0.25) else None
        HH=H if c0 is None else c0*H
        psi=1+S.mup*HH; phi=1-S.mum*HH
        Uo=psi.pow(4)/(Phi*Phi); Wo=(N0*phi/psi).pow(2)
        rr,Ha=Hs[a]
        Ui=(1+S.mu*Ha).pow(4)*S.A**2; Wi=((1-S.mu*Ha)/(1+S.mu*Ha)).pow(2)*S.B**2
        return X,rr,Ha,Uo,Wo,Ui,Wi,Hs
    def metric(S,x,a=0):
        X,rr,Ha,Uo,Wo,Ui,Wi,Hs=S.parts(x,a)
        c=chi(rr/S.r1)
        return X,rr,c*(Ui-Uo)+Uo, c*(Wi-Wo)+Wo,Ui,Wi,Hs
    @staticmethod
    def E(U,W):
        lu=U.log()*(LD(1)/4); lP=W.log()*(LD(1)/2)+lu
        a=lu.g; b=lP.g
        uu=lu.h+a[...,:,None]*a[...,None,:]; pp=lP.h+b[...,:,None]*b[...,None,:]
        tr=np.trace(uu,axis1=-2,axis2=-1)+np.trace(pp,axis1=-2,axis2=-1)-2*(a*b).sum(-1)+3*U.v
        Eij=-(uu+pp)+3*(a[...,:,None]*b[...,None,:]+b[...,:,None]*a[...,None,:])+tr[...,None,None]*np.eye(3,dtype=LD)
        Ett=W.v*(3+4*np.trace(uu,axis1=-2,axis2=-1)/U.v)
        return Ett,Eij
    @staticmethod
    def hess2(Ui,Wi,f):  # 2 nabla^2 f for metric Wi dt^2+Ui|dx|^2
        l=Ui.g/(2*Ui.v[...,None])
        dot=(l*f.g).sum(-1)
        Tij=2*(f.h-(l[...,:,None]*f.g[...,None,:]+f.g[...,:,None]*l[...,None,:])+dot[...,None,None]*np.eye(3,dtype=LD))
        Ttt=(Wi.g*f.g).sum(-1)/Ui.v
        return Ttt,Tij
def rot_to(p):
    p=np.array(p,LD); h=np.array([1,0,0],LD) if abs(p[0])<0.7 else np.array([0,1,0],LD)
    e1=np.cross(p,h); e1/=np.sqrt((e1**2).sum()); e2=np.cross(p,e1); return np.stack([e1,e2,p],1)
def J1(S,nr=40,nt=24,nf=32,segs=6):
    p=S.P[0]; Q=rot_to(p)
    gx,gw=np.polynomial.legendre.leggauss(nr); tx,tw=np.polynomial.legendre.leggauss(nt)
    fx=(np.arange(nf)+0.5)*2*np.pi/nf; fw=2*np.pi/nf
    st=np.sqrt(1-tx**2)
    dirs=np.stack([np.outer(st,np.cos(fx)),np.outer(st,np.sin(fx)),np.outer(tx,np.ones(nf))],-1).astype(LD)@Q.T
    edges=[S.r1,1.25*S.r1,1.5*S.r1,1.75*S.r1,2*S.r1]
    bD=S.beta*S.D
    e2=np.exp(np.linspace(np.log(float(2*S.r1)),np.log(float(bD/2)),segs+1)).astype(LD); e2[0]=2*S.r1; e2[-1]=bD/2
    e3=np.linspace(float(bD/2),float(bD),4).astype(LD); e3[0]=bD/2
    allr=[(edges[i],edges[i+1]) for i in range(4)]+[(e2[i],e2[i+1]) for i in range(segs)]+[(e3[i],e3[i+1]) for i in range(3)]
    tot=LD(0); ann=LD(0)
    for k,(r0,r1) in enumerate(allr):
        r=(r0+r1)/2+(r1-r0)/2*gx.astype(LD); w=(r1-r0)/2*gw.astype(LD)
        x=S.q[0]+r[:,None,None,None]*dirs[None]
        X,rr,U,W,Ui,Wi,Hs=S.metric(x)
        Ett,Eij=S.E(U,W)
        zp=(X[0]-S.q[0][0])*p[0]+(X[1]-S.q[0][1])*p[1]+(X[2]-S.q[0][2])*p[2]
        f=S.A*zp*(1+S.mu**2/4*rr.pow(-2))
        Ttt,Tij=S.hess2(Ui,Wi,f)
        ip=Ett*Ttt/W.v**2+(Eij*Tij).sum((-1,-2))/U.v**2
        eta=chi_fun(2*rr.v/bD)[0]
        dens=ip*eta*np.sqrt(W.v)*U.v**(LD(3)/2)*rr.v**2
        val=(dens*w[:,None,None]*tw[None,:,None].astype(LD)).sum()*fw
        tot+=val
        if k<4: ann+=val
    return tot,ann
if __name__=='__main__':
    print('config      m      s     J1/(-16 pi B Ms gamma/A)   (J1-lead)/m^1.5  annulus part only')
    for name in ('gon3','gon4','gon7','tetra','cube','icosa','dodeca'):
        for m in (1e-9,1e-11,1e-13):
            for s in (0.5,1.0,2.0):
                S=Setup(name,m,s)
                if 4*S.r1>S.beta*S.D: print(name,m,s,'violates 4 r1<=beta D'); continue
                j,ann=J1(S)
                lead=-16*LD(np.pi)*S.B*S.Ms*S.gamma/S.A
                print('%-7s %7.0e %4.1f  %14.8f   %11.5f   %11.5f'%(name,m,s,float(j/lead) if s!=1 else np.nan,float((j-lead)/S.m**1.5),float((ann-lead)/S.m**1.5)))
