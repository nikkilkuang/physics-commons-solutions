import numpy as np, sympy as sp
exec(open('inner_pillar_dense.py').read().split("th=np.linspace(0,2*np.pi,361)")[0])
sd,h,rhs,B,a=dense(0.001,1.1)
# (1) finite differences of the embedding on the pillar at several nodes (high precision with mpmath)
import mpmath as mp
mp.mp.dps=40
def SN(r,t):
    u,v=r*mp.cos(t),r*mp.sin(t); D=1+u*u+v*v
    return mp.matrix([u-u**3/3+u*v*v,-v+v**3/3-v*u*u,u*u-v*v]), mp.matrix([2*u/D,2*v/D,(D-2)/D])
def cross(p,q): return mp.matrix([p[1]*q[2]-p[2]*q[1],p[2]*q[0]-p[0]*q[2],p[0]*q[1]-p[1]*q[0]])
dt=lambda p,q: sum(p[i]*q[i] for i in range(3))
def H_taylor(y,t0):
    # local profile as Taylor polynomial of degree 2 in outward arclength from the ODE data (H needs only the 2-jet)
    d=rhs(0,y); r,z,psi=[mp.mpf(float(q)) for q in y]; ps=-mp.mpf(float(d[2]))
    rp=mp.cos(psi)/(1+r*r); zp=mp.sin(psi); rpp=-mp.sin(psi)*ps/(1+r*r)-mp.cos(psi)*2*r*rp/(1+r*r)**2; zpp=mp.cos(psi)*ps
    def X(e,t):
        R=r+rp*e+rpp*e*e/2; Z=z+zp*e+zpp*e*e/2
        S,N=SN(R,t); return S+Z*N
    hh=mp.mpf(10)**(-12); ht=mp.mpf(10)**(-8); t0=mp.mpf(t0)
    Xe=(X(hh,t0)-X(-hh,t0))/(2*hh); Xt=(X(0,t0+ht)-X(0,t0-ht))/(2*ht)
    Xee=(X(hh,t0)-2*X(0,t0)+X(-hh,t0))/hh**2; Xtt=(X(0,t0+ht)-2*X(0,t0)+X(0,t0-ht))/ht**2
    Xet=(X(hh,t0+ht)-X(hh,t0-ht)-X(-hh,t0+ht)+X(-hh,t0-ht))/(4*hh*ht)
    n=cross(Xe,Xt); n=n/mp.sqrt(dt(n,n))
    # orientation: away from the axis at the neck / -N far away: normal nu=(sin psi) d_R - cos psi N
    S,N=SN(r,t0); S2,N2=SN(r*(1+mp.mpf(10)**-10),t0); dR=(S2-S)/mp.sqrt(dt(S2-S,S2-S))
    ref=mp.sin(psi)*dR-mp.cos(psi)*N
    if dt(n,ref)<0: n=-n
    E,F,G=dt(Xe,Xe),dt(Xe,Xt),dt(Xt,Xt); e,f,g=-dt(n,Xee),-dt(n,Xet),-dt(n,Xtt)
    return (e*G-2*f*F+g*E)/(E*G-F*F)
class Q: pass
n=sd.y.shape[1]
for i in (5,n//4,n//2,3*n//4,n-400,n-50,n-1):
    q=Q(); q.y=np.stack([sd.y[:,0],sd.y[:,i]],1)
    for t0 in (0.0,0.9,2.2):
        Hc=exactH(q,rhs,np.array([t0]))[1,0]; Hm=H_taylor(sd.y[:,i],t0)
        print('node %d r=%.4e z=%.3e psi=%.4f theta=%.1f: exactH=%.8f  mp finite differences=%s'%(i,sd.y[0,i],sd.y[1,i],sd.y[2,i],t0,Hc,mp.nstr(Hm,9)))
# (2) continuity with the wall at r0: H from the wall S+s w N at r0
u,v,s=sp.symbols('u v s',real=True)
r2=u**2+v**2; S=sp.Matrix([u-u**3/3+u*v**2,-v+v**3/3-v*u**2,u**2-v**2]); N=sp.Matrix([2*u,2*v,r2-1])/(1+r2)
c=(1-r2)/(1+r2); w=(c+sp.Rational(1,3))**2*(6-4*c+c**2); X=S+s*w*N
pt={u:sp.Float('1.1',30)*sp.cos(sp.Rational(9,10)),v:sp.Float('1.1',30)*sp.sin(sp.Rational(9,10)),s:sp.Rational(1,1000)}
ev=lambda M: sp.Matrix([sp.N(e.subs(pt),25) for e in M])
Xu,Xv,Xuu,Xuv,Xvv,X0=map(ev,(X.diff(u),X.diff(v),X.diff(u,2),X.diff(u,v),X.diff(v,2),X)); nn=-Xu.cross(Xv); nn=nn/sp.sqrt(nn.dot(nn))
E,F,G=Xu.dot(Xu),Xu.dot(Xv),Xv.dot(Xv); e,f,g=-nn.dot(Xuu),-nn.dot(Xuv),-nn.dot(Xvv)
print('wall at r0=1.1, theta=0.9: H/s =',sp.N((e*G-2*f*F+g*E)/(E*G-F**2)/sp.Rational(1,1000),8),'  s*Lw/s =',Lw(1.1),'  pillar side at r0: H/s =',exactH(type('q',(),{'y':sd.y[:,:2]})(),rhs,np.array([0.9]))[0,0]/0.001,' (1-beta) Lw =',(1-B)*Lw(1.1))
