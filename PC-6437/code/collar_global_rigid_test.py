"""Global check of Lemmas 2.2/2.3 for a contact opened by a rigid motion, on a closed surface of revolution (meridian (r(u),z(u)), u in [0,pi]).
N = {u<=u1} (a curved cap), alpha = 1, Y = nu + V on N with the translation V = -lam*nu(pole), Y = nu on V = {u>=v2}; P = Q/sqrt(gamma) d_u from the flux integral of div_f Y - H.
Checks: P = 0 on N and V, the collar is flat over N and V, exact boundary data at both ends, bounded curvature in between. Usage: python3 collar_global_rigid_test.py [t]"""
import numpy as np, sys
from scipy.integrate import quad
from jets import *
u1,u2=0.55,1.05; v1,v2=1.15,2.6; lam=4.0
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
nz0=geom(J.var(0,1e-6))[6].v()                       # normal at the pole is (0,nz0)
def Yvec(U,c):
    nr,nz=geom(U)[5:7]; w=1-step((U-u1)/(u2-u1)); b=w+eta1(U)+c*beta0(U); return b*nr, b*nz+w*(-lam*nz0)
def divY(U,c):
    r,z,rp,zp,q,nr,nz=geom(U); a,b=Yvec(U,c); return (rp*a.d(0)+zp*b.d(0))/(q*q)+a/r
def rhs0(x,c): U=J.var(0,x); d=dataH(U); return ((divY(U,c)-d[4])*d[5]).v()
I0=integ(lambda x:rhs0(x,0.0),1e-9,np.pi-1e-9); I1=integ(lambda x:rhs0(x,1.0),1e-9,np.pi-1e-9); cc=-I0/(I1-I0)
Qcache={u1:0.0}
def Q(x):                          # integral from u1 to x, continued from the nearest smaller point that is already known
    if x not in Qcache:
        if x<=u1 or x>=v2: Qcache[x]=0.0
        else: y=max(z for z in Qcache if u1<=z<x); Qcache[x]=Qcache[y]+integ(lambda w:rhs0(w,cc),y,x,max(1,int(np.ceil(12*(x-y)/(x-u1)))))
    return Qcache[x]
def L_P(P,g11,g22): return P*g11.d(0)+2*(g11*P.d(0)), P*g22.d(0)
def r0(q): c=np.zeros(SH); c[:,:,0]=q.c[:,:,0]; return J(c)
def build(x,t,s0):
    U=J.var(0,x); S=J.var(2); sig=S+s0; g11,g22,A11,A22,H,sq=dataH(U); al=J.const(1.0)
    fl=((divY(U,cc)-H)*sq).integ(0)+Q(x); P=fl/sq; r,z,rp,zp,q,nr,nz=geom(U); Yr,Yz=Yvec(U,cc)
    def ind(sg): rr=r+t*(sg*Yr); zz=z+t*(sg*Yz); return rr.d(0)*rr.d(0)+zz.d(0)*zz.d(0), rr*rr
    rt,zt=r+t*Yr,z+t*Yz; rtp,ztp=rt.d(0),zt.d(0); qt=(rtp*rtp+ztp*ztp).sqrt(); ntr,ntz=ztp/qt,-(rtp/qt)
    gt11,gt22=qt*qt,rt*rt; At11=ntr.d(0)*rtp+ntz.d(0)*ztp; At22=rt*ntr
    def Ah(s1):
        h1,h2=ind(S+s1); l1,l2=L_P(P,h1,h2); c=1/(2*t); return r0((h1.d(2)-t*l1)*c), r0((h2.d(2)-t*l2)*c)
    a1,a2=Ah(1.0); z1,z2=Ah(0.0); D1,D2=At11-a1,At22-a2; tr=D1/gt11+D2/gt22; T1=2*(D1-0.5*tr*gt11); T2=2*(D2-0.5*tr*gt22)
    b1=t*tr; b0=t*(H-z1/g11-z2/g22)+0.5*t*(T1/g11+T2/g22); b=b0*sig*(1-sig)*(1-sig)+b1*sig*sig*(sig-1)
    h1,h2=ind(sig); p=sig*sig-sig; G1=h1+t*p*T1+b*h1; G2=h2+t*p*T2+b*h2; O=J.const(0.0)
    R=scalar_curvature([[G1,O,t*P*G1],[O,G2,O],[t*P*G1,O,t*t+t*t*P*P*G1]],[0,1,2])
    l1,l2=L_P(P,G1,G2); As=((G1.d(2)-t*l1)*(1/(2*t)),(G2.d(2)-t*l2)*(1/(2*t))); Hs=As[0]/G1+As[1]/G2
    e0=(abs(G1.v()-g11.v())+abs(G2.v()-g22.v())+abs(Hs.v()-H.v())) if s0==0 else 0
    e1=(abs(G1.v()-gt11.v())+abs(G2.v()-gt22.v())+abs(As[0].v()-At11.v())+abs(As[1].v()-At22.v())) if s0==1 else 0
    return R,e0,e1,P.v()
if __name__=="__main__":
    us=np.concatenate([np.linspace(0.012,u1,6),np.linspace(u1+.01,v2,26),np.linspace(v2+.02,3.12,4)]); ss=[0,.4,1.0]
    print("c =",cc,"  flux left at v2 (should be 0):",integ(lambda y:rhs0(y,cc),u1,v2,24),"  max|P| on N and V:",max(abs(build(x,1e-2,.5)[3]) for x in us if x<=u1 or x>=v2),"  max|P|:",max(abs(build(x,1e-2,.5)[3]) for x in us))
    for t in ([float(sys.argv[1])] if len(sys.argv)>1 else (1e-2,2.5e-3,6e-4)):
        mR=mN=e0=e1=0
        for x in us:
            for s0 in ss:
                R,a,b,_=build(x,t,s0); e0=max(e0,a); e1=max(e1,b)
                if x<=u1 or x>=v2: mN=max(mN,abs(R))
                else: mR=max(mR,abs(R))
        print(f"t={t:.1e}: sup|R| in the transition region={mR:9.4f}   sup|R| over N and V={mN:.1e}   boundary data error s=0: {e0:.1e}  s=1: {e1:.1e}")
