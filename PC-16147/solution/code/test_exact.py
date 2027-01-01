"""checks of the exact-scattering building blocks: Bessel functions, coaxial translation, rotations"""
import numpy as np, mpmath as mp
from exact import *
from scipy.special import sph_harm_y
z=37.3-0.4j; L=60
j=sph_j_all(L,z); h=sph_h_all(L,z); mp.mp.dps=30
for l in (0,1,20,37,60):
    J=complex(mp.sqrt(mp.pi/2/z)*mp.besselj(l+0.5,z)); H=complex(mp.sqrt(mp.pi/2/z)*mp.hankel1(l+0.5,z)); print("l",l,"rel err j %.1e h %.1e"%(abs(j[l]/J-1),abs(h[l]/H-1)))
# translation used in production (Gauss-Legendre projection, class Exact): W^m_{l'l} = j_l'(k)E^m_{l'l}/h_l(k).
# addition theorem at points INSIDE the target sphere:  h_l(k r)Y_lm(r) = sum_l' E^m_{l'l} j_l'(k r')Y_l'm(r'),  r=r'+d z
rng=np.random.default_rng(0); Y=lambda l,m,v:sph_harm_y(l,m,np.arccos(v[2]/np.linalg.norm(v)),np.arctan2(v[1],v[0]))
for k,L,M in ((12.0-0.3j,40,16),(60.0-0.4j,90,28)):
    X=Exact(6.0,'T1',L,M); X.setk(k); worst=0; jk=sph_j_all(L,k)
    for m in (0,1,4,10,M):
        W=X.PA[m]@(X.PB[m]*X.H); E=W*X.hl[None]/jk[:,None]
        for l in (m,m+1,m+7,int(k.real)):
            for _ in range(3):
                rp=rng.normal(size=3); rp=rp/np.linalg.norm(rp)*0.8; r=rp+np.array([0,0,6.0]); R=np.linalg.norm(r); Rp=np.linalg.norm(rp)
                lhs=sph_h_all(max(l,1),k*R)[l]*Y(l,m,r); jj=sph_j_all(L,k*Rp); top=min(L,int(k.real*0.8+12*k.real**(1/3)))     # terms above are < 1e-16 and would divide 0/0
                ref=abs(sph_h_all(max(l,1),k*R)[l])*max(abs(Y(l,m,r)),1e-3); rhs=sum(E[lp,l]*jj[lp]*Y(lp,m,rp) for lp in range(m,top+1)); worst=max(worst,abs(rhs-lhs)/ref)
    print("translation (production), addition theorem at |r'|=0.8, k=%.0f: worst relative error %.1e"%(k.real,worst))
# rotations: U(Q)f(n)=f(Q^-1 n) for real harmonics
rng=np.random.default_rng(0); X=Exact(6.0,'T1',14,14); a,b,g=X.abg
Rz=lambda t:np.array([[np.cos(t),-np.sin(t),0],[np.sin(t),np.cos(t),0],[0,0,1]]); Ry=lambda t:np.array([[np.cos(t),0,np.sin(t)],[0,1,0],[-np.sin(t),0,np.cos(t)]]); Q=Rz(a)@Ry(b)@Rz(g); worst=0
def RH(l,m,n,t):
    y=sph_harm_y(l,m,np.arccos(n[2]),np.arctan2(n[1],n[0])); s=(-1)**m
    return y.real if m==0 else (np.sqrt(2)*s*y.real if t>0 else np.sqrt(2)*s*y.imag)
for l in (1,3,9,14):
    for t in (1,-1):
        for m in range(0 if t>0 else 1,l+1,2):
            n=rng.normal(size=3); n/=np.linalg.norm(n); lhs=RH(l,m,Q.T@n,t); rhs=sum(X.rot[(tp,t)][l,mp_,m]*RH(l,mp_,n,tp) for tp in (1,-1) for mp_ in range(l+1)); worst=max(worst,abs(lhs-rhs))
print("rotation of real harmonics, worst error %.1e"%worst, "angles",np.degrees(X.abg))
