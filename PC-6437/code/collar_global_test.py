"""Global check of Lemmas 2.2/2.3 on a closed NON-round surface of revolution (meridian (r(u),z(u)), u in [0,pi]); formal contact point u=0.
alpha=1+a has -Lap alpha large near u=0, alpha=1 on V+={u>=v1}; beta patch near u=pi; P=Q/sqrt(gamma) d_u from the flux integral.
3D scalar curvature of g^c computed directly (jets), for t->0: bounded on S^2, positive over U (about 0.003 here, since -Lap alpha is only about 4.5 on U), exact boundary data at both ends.
usage: collar_global_test.py [t]   (without argument t = 4e-2, 1e-2, 2.5e-3, 6e-4)"""
import numpy as np, sys
from scipy.integrate import quad
from jets import *
u1,u2=0.55,1.0; v1,v2=1.15,2.6; s2=0.40; a0=0.85; Uend=0.28
def step(x):                       # smooth step of a jet, 0 for x<=0, 1 for x>=1
    x0=x.v()
    if x0<=1e-3: return J.const(0.0)
    if x0>=1-1e-3: return J.const(1.0)
    a=(-(x.inv())).exp(); b=(-((1-x).inv())).exp(); return a/(a+b)
def curve(U):
    s,c=U.sincos(); c2=(2*U).sincos()[1]; c1=c
    return s*(1+0.22*c2+0.08*c1), -(c*(1+0.15*c1+0.05*c2))
def geom(U):
    r,z=curve(U); rp,zp=r.d(0),z.d(0); q=(rp*rp+zp*zp).sqrt(); nr,nz=zp/q,-(rp/q)
    return r,z,rp,zp,q,nr,nz
def dataH(U):
    r,z,rp,zp,q,nr,nz=geom(U); Auu=nr.d(0)*rp+nz.d(0)*zp; Aff=r*nr
    return q*q, r*r, Auu, Aff, Auu/(q*q)+nr/r, q*r
def alpha(U): return 1+a0*((-(U*U)/(2*s2*s2)).exp()*(1-step((U-u1)/(u2-u1))))
def eta1(U): return step((U-v1)/(v2-v1))
def beta0(U):
    x=(U-v1)/(v2-v1); x0=x.v()
    if x0<=1e-2 or x0>=1-1e-2: return J.const(0.0)
    return (4-(x*(1-x)).inv()).exp()
def val(fn): return lambda x: fn(J.var(0,x)).v()
Hs=lambda x:(lambda d:(d[4]*d[5]).v())(dataH(J.var(0,x)))
xs,wx=np.polynomial.legendre.leggauss(40)
def integ(fn,a,b,n=24):
    e=np.linspace(a,b,n+1); return sum(0.5*(e[i+1]-e[i])*sum(w*fn(0.5*(e[i]+e[i+1])+0.5*(e[i+1]-e[i])*x) for x,w in zip(xs,wx)) for i in range(n))
cc=integ(lambda x:(alpha(J.var(0,x)).v()-eta1(J.var(0,x)).v())*Hs(x),1e-9,np.pi-1e-9)/integ(lambda x:beta0(J.var(0,x)).v()*Hs(x),v1,v2)
beta=lambda U: eta1(U)+cc*beta0(U)
rhs=lambda x:(beta(J.var(0,x)).v()-alpha(J.var(0,x)).v())*Hs(x)
print("H range:",min(Hs(x)/(dataH(J.var(0,x))[5].v()) for x in np.linspace(.01,3.13,200)),max(Hs(x)/(dataH(J.var(0,x))[5].v()) for x in np.linspace(.01,3.13,200)),"  c=",cc)
Qcache={1e-9:0.0}
def Q(x):                          # integral of rhs from 0 to x, continued from the nearest smaller point that is already known
    if x not in Qcache:
        if x>=v2: Qcache[x]=0.0
        else: y=max(z for z in Qcache if z<x); Qcache[x]=Qcache[y]+integ(rhs,y,x,max(1,int(np.ceil(12*(x-y)/x))))
    return Qcache[x]
def L_P(P,g11,g22):   # P=P d_u ; diagonal metric
    return P*g11.d(0)+2*(g11*P.d(0)), P*g22.d(0)
def r0(q):
    c=np.zeros(SH); c[:,:,0]=q.c[:,:,0]; return J(c)
def build(x,t,s0,full=False):
    U=J.var(0,x); S=J.var(2); sig=S+s0; g11,g22,A11,A22,H,sq=dataH(U); al,be=alpha(U),beta(U)
    fl=((be-al)*H*sq).integ(0)+Q(x); P=fl/sq
    r,z,rp,zp,q,nr,nz=geom(U)
    def ind(sg):
        rr=r+t*(sg*be*nr); zz=z+t*(sg*be*nz); return rr.d(0)*rr.d(0)+zz.d(0)*zz.d(0), rr*rr
    rt=r+t*(be*nr); zt=z+t*(be*nz); rtp,ztp=rt.d(0),zt.d(0); qt=(rtp*rtp+ztp*ztp).sqrt(); ntr,ntz=ztp/qt,-(rtp/qt)
    gt11,gt22=qt*qt,rt*rt; At11=ntr.d(0)*rtp+ntz.d(0)*ztp; At22=rt*ntr
    def Ah(s1):
        h1,h2=ind(S+s1); l1,l2=L_P(P,h1,h2); c=(2*t*al).inv(); return r0((h1.d(2)-t*l1)*c), r0((h2.d(2)-t*l2)*c)
    a1,a2=Ah(1.0); z1,z2=Ah(0.0); D1,D2=At11-a1,At22-a2; tr=D1/gt11+D2/gt22
    T1=2*al*(D1-0.5*tr*gt11); T2=2*al*(D2-0.5*tr*gt22)
    b1=t*al*tr; b0=t*al*(H-z1/g11-z2/g22)+0.5*t*(T1/g11+T2/g22); b=b0*sig*(1-sig)*(1-sig)+b1*sig*sig*(sig-1)
    h1,h2=ind(sig); p=sig*sig-sig; G1=h1+t*p*T1+b*h1; G2=h2+t*p*T2+b*h2; O=J.const(0.0)
    g=[[G1,O,t*P*G1],[O,G2,O],[t*P*G1,O,t*t*al*al+t*t*P*P*G1]]
    R=scalar_curvature(g,[0,1,2])
    l1,l2=L_P(P,G1,G2); c=(2*t*al).inv(); As=((G1.d(2)-t*l1)*c,(G2.d(2)-t*l2)*c); Hsig=As[0]/G1+As[1]/G2
    e0=(abs(G1.v()-g11.v())+abs(G2.v()-g22.v())+abs(Hsig.v()-H.v())) if s0==0 else 0
    e1=(abs(G1.v()-gt11.v())+abs(G2.v()-gt22.v())+abs(As[0].v()-At11.v())+abs(As[1].v()-At22.v())) if s0==1 else 0
    lap=((sq/g11*al.d(0)).d(0)/sq).v(); T2n=((T1/g11)*(T1/g11)+(T2/g22)*(T2/g22)).v(); A2=((A11/g11)*(A11/g11)+(A22/g22)*(A22/g22)).v()
    B1=(A11/g11+(s0-1)*(T1/(al*g11))).v(); B2=(A22/g22+(s0-1)*(T2/(al*g22))).v(); a=al.v()
    lim=-A2-B1**2-B2**2+(2/a)*(-lap+(P*H.d(0)).v())+(6*s0*s0-6*s0+1)*T2n/a**2
    return R,e0,e1,lim,lap,a,P.v(),T2n
us=np.concatenate([np.linspace(0.012,0.6,22),np.linspace(0.62,3.12,64)]); ss=[0,.2,.4,.6,.8,1.0]
al=[alpha(J.var(0,x)).v() for x in us]; print("alpha range",min(al),max(al)," min of -Lap(alpha) over U:",min(-build(x,1e-2,0.5)[4] for x in us if x<=Uend))
print("max |P| on S^2:",max(abs(build(x,1e-2,.5)[6]) for x in us),"  max|T|^2:",max(build(x,1e-2,.5)[7] for x in us))
for t in ((float(sys.argv[1]),) if len(sys.argv)>1 else (4e-2,1e-2,2.5e-3,6e-4)):
    mR=0;mU=1e9;er0=er1=0;dl=0
    for x in us:
        for s0 in ss:
            R,e0,e1,lim,*_=build(x,t,s0); mR=max(mR,abs(R)); er0=max(er0,e0); er1=max(er1,e1)
            if x<=Uend: mU=min(mU,R)
            if x<v1: dl=max(dl,abs(R-lim))
    print(f"t={t:.1e}: sup|R|={mR:9.4f}  min R over U={mU:7.4f}  sup_(beta=0)|R-(2.4)|={dl:.2e}  boundary data error s=0: {er0:.1e}  s=1: {er1:.1e}")
