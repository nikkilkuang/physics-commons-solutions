"""Independent check: put the surface into a spacelike slice t = F(x) of Minkowski space, compute g, K of the slice and
then H and tr_S K of the surface from (g,K) only, in Cartesian coordinates at points of the surface (3D formulas).
F(x) = T(s(x)) + beta(s) d(x), (s,d) = Euclidean normal coordinates of the profile curve in the (rho,z) half plane.
All derivatives of F by high-order finite differences of an accurately evaluated F (nearest-point projection by Newton)."""
import numpy as np
from scipy.interpolate import CubicSpline, make_interp_spline
from scipy.optimize import brentq
d=np.load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'gah_profile.npz'))
ss,R,Z,T,RP,ZP,TP=[d[k] for k in ('ss','R','Z','T','RP','ZP','TP')]
s1,L,sm=float(d['s1']),float(d['L']),float(d['sm'])
k=7
fR,fZ,fT=[make_interp_spline(ss,v,k=k) for v in (RP,ZP,TP)]
fR,fZ,fT=[f.antiderivative() for f in (fR,fZ,fT)]
z0=0.5*(fZ(ss[0])+fZ(ss[-1]))
rho=lambda s:fR(s)-fR(0); zz=lambda s:fZ(s)-z0; tt=lambda s:fT(s)-fT(0)
dr,dz=fR.derivative(),fZ.derivative()
def proj(r,z,s0):
    s=s0
    f=lambda s:(rho(s)-r)*dr(s)+(zz(s)-z)*dz(s)
    d2r,d2z=dr.derivative(),dz.derivative()
    for _ in range(30):
        fs=f(s); df=dr(s)**2+dz(s)**2+(rho(s)-r)*d2r(s)+(zz(s)-z)*d2z(s)
        ds=fs/df; s-=ds
        if abs(ds)<1e-14: break
    return s
def F(x,s0,beta):
    r=np.hypot(x[0],x[1]); s=proj(r,x[2],s0)
    # outward normal in the half plane: (-z', rho')/|.| : at the top rho'=1 -> +z  (outward)
    n=np.array([-dz(s),dr(s)]); n/=np.hypot(*n)
    dd=(r-rho(s))*n[0]+(x[2]-zz(s))*n[1]
    return tt(s)+beta*dd, dd
def derivs(fun,x,h):
    n=3; g=np.zeros(3); H=np.zeros((3,3)); c={-2:1/12,-1:-2/3,1:2/3,2:-1/12}; c2={-2:-1/12,-1:4/3,0:-5/2,1:4/3,2:-1/12}
    E=np.eye(3)*h
    for i in range(3):
        g[i]=sum(c[a]*fun(x+a*E[i]) for a in c)/h
        H[i,i]=sum(c2[a]*fun(x+a*E[i]) for a in c2)/h**2
        for j in range(i):
            H[i,j]=H[j,i]=sum(c[a]*c[b]*fun(x+a*E[i]+b*E[j]) for a in c for b in c)/h**2
    return g,H
def HP(s,beta,h=2e-3):
    x=np.array([rho(s),0.0,zz(s)])
    f=lambda y:F(y,s,beta)[0]; D=lambda y:F(y,s,beta)[1]
    g1,H1=derivs(f,x,h); gd,Hd=derivs(D,x,h)
    v2=g1@g1
    if v2>=1: return None
    W=np.sqrt(1-v2)
    g=np.eye(3)-np.outer(g1,g1); gi=np.eye(3)+np.outer(g1,g1)/W**2
    K=H1/W                                   # second fundamental form of the graph (one sign convention)
    Gam=-np.einsum('k,ij->kij',gi@g1,H1)     # Christoffel symbols of g = delta - dF^2
    # surface = {D=0}, outward normal nu = grad D/|grad D|_g ; H = tr_S (Hess_g D)/|grad D|
    HessD=Hd-np.einsum('k,kij->ij',gd,Gam)
    nD=np.sqrt(gd@gi@gd); nu=gi@gd/nD
    PS=gi-np.outer(nu,nu)
    return np.einsum('ij,ij',PS,HessD)/nD, np.einsum('ij,ij',PS,K), v2
print('   s      beta      |DF|^2        H              tr_S K        H-|tr_S K|')
bad=0; n=0; worst=0
rng=np.random.default_rng(1)
send=ss[-1]
for s in list(np.linspace(0.15,send-0.15,23)):
    for beta in (-0.3,0.0,0.25):
        r=HP(s,beta)
        if r is None: continue
        H,P,v2=r; n+=1; e=abs(H-abs(P)); worst=max(worst,e/(1+abs(H))); 
        if beta==0.0: print(f'{s:7.3f} {beta:6.2f} {v2:10.4f} {H:15.8f} {P:15.8f} {H-abs(P):12.2e}')
print('points tested:',n,' worst |H-|P||/(1+|H|):',worst)
