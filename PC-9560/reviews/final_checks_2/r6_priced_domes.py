"""Own test of (4.7) and (4.12) (signs and size) on explicit minimal discs with free boundary and price lambda.
Family as in r3: X={z>=0}, g=u^4 delta, u=1+m/|x-p|-m/|x-p*|, p=(0,0,h): R_g=0, S={z=0} flat, H_S=8mh/(rho^2+h^2)^{3/2}>0 (normal into X).
Gamma_0 = small sphere around p; f = 1 below a dome Sigma over p, trace D = disc of radius b, m_f = Sigma, P = |Sigma|+lambda|D|.
Axisymmetric minimal domes are shot from the axis (all start heights z1 at once, RK4, last step by Newton).  lambda is DEFINED by the contact
angle: cos(gamma) = -lambda, gamma measured inside {f>=1}.
(i)   first variation (Young's law):  d|Sigma|/dz1 + lambda d|D|/dz1 = 0 along the family;
(ii)  (4.12): -d|D|/dlambda >= (l/sin gamma)^2/q, q = 2 pi + oint H_S/sin(gamma), on the stable branch (d|D|/dz1 > 0 > dlambda/dz1), 0.02<lambda<0.98;
(iii) Q(1) = 2 pi - (1/2) int|A|^2 + oint H_S/sin(gamma) equals the second derivative of P along unit speed normal translation (finite differences)."""
import numpy as np, time
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
h=1.0; ds=0.004; t0=time.time()
def U(r,z,m):
    a=np.hypot(r,z-h); b=np.hypot(r,z+h)
    return 1+m/a-m/b,-m*r/a**3+m*r/b**3,-m*(z-h)/a**3+m*(z+h)/b**3
def rhs(y,m):
    r,z,th=y[:3]; u,ur,uz=U(r,z,m); dn=(-np.sin(th)*ur+np.cos(th)*uz)/u; st=np.sin(th)/r
    thp=4*dn-st                                                         # minimal in g: th'+sin th/r = 4 d_N log u
    k1=(-thp+2*dn)/u**2; k2=(-st+2*dn)/u**2; w=2*np.pi*r*u**4           # principal curvatures in g (their sum is 0)
    return np.array([np.cos(th),np.sin(th),thp,w,w*(k1**2+k2**2)])
def step(y,d,m):
    a=rhs(y,m); b=rhs(y+d/2*a,m); c=rhs(y+d/2*b,m); e=rhs(y+d*c,m); return y+d/6*(a+2*b+2*c+e)
def start(z1,m):
    u,_,uz=U(0*z1,z1,m); k=2*uz/u; e=1e-4                               # th = k s near the axis
    return np.array([0*z1+e,z1+k*e*e/2,k*e,np.pi*e*e*u**4,0*z1])
def shoot(z1,m,smax=14.):
    y=start(z1,m); n=len(z1); out=np.full((5,n),np.nan); alive=np.ones(n,bool)
    for _ in range(int(smax/ds)):
        yn=step(y,ds,m); hit=alive&(yn[1]<=0)
        if hit.any():
            y0=y[:,hit]; d=np.full(hit.sum(),ds/2)
            for _ in range(8): q=step(y0,d,m); d=d-q[1]/np.sin(q[2])
            out[:,hit]=step(y0,d,m)
        alive&=~hit&(yn[0]>1e-3)&(yn[0]<12)&(yn[1]<12)
        if not alive.any(): break
        y=np.where(alive,yn,y)
    return out
bad=0; tot=0; samples=[]; worst1=0; ratio=[]
for m in (0.6,0.8,1.2,1.5,2.0,3.0,5.0):
    z=np.linspace(1.02,1.5+1.6*np.sqrt(m)+0.4*m,500); o=shoot(z,m); lam=-np.cos(o[2]); ok=np.isfinite(lam)&(lam>0.02)&(lam<0.98)
    if not ok.any(): print("m=%.1f: no dome with 0.02<lambda<0.98 on the coarse grid"%m); continue
    lo,hi=z[ok].min(),z[ok].max(); zz=np.linspace(lo,hi,60); e=2e-5
    c,p,q=[shoot(x,m) for x in (zz,zz+e,zz-e)]; r,_,th,A,B=c; lam=-np.cos(th); sg=np.abs(np.sin(th)); D=np.pi*r*r
    f=np.isfinite(lam+p[0]+q[0])&(lam>0.02)&(lam<0.98); dA=(p[3]-q[3])/(2*e); dD=np.pi*(p[0]**2-q[0]**2)/(2*e); dl=-(np.cos(p[2])-np.cos(q[2]))/(2*e)
    err=np.abs(dA+lam*dD)/(np.abs(dA)+np.abs(lam*dD)); worst1=max(worst1,np.nanmax(err[f]))
    ell=2*np.pi*r; HS=8*m*h/(r**2+h**2)**1.5; Q=2*np.pi+ell*HS/sg; Q1=Q-B/2; st=f&(dD>0)&(dl<0); slope=-dD/dl; low=(ell/sg)**2/Q; low1=(ell/sg)**2/Q1
    v=st&(slope<low*(1-1e-6)); v1=st&(Q1>0)&(slope<low1*(1-1e-6)); bad+=v.sum()+v1.sum(); tot+=st.sum(); ratio+=list((slope/low1)[st&(Q1>0)])
    print("m=%.1f z1 in [%.4f,%.4f]: %3d domes, %3d stable; lambda in [%.3f,%.3f]; slope/low in [%.4f,%.4f], slope/low(Q(1)) >= %.4f; violations %d"%(m,lo,hi,f.sum(),st.sum(),lam[f].min(),lam[f].max(),(slope/low)[st].min() if st.any() else np.nan,(slope/low)[st].max() if st.any() else np.nan,(slope/low1)[st&(Q1>0)].min() if (st&(Q1>0)).any() else np.nan,v.sum()+v1.sum()),flush=True)
    g=np.flatnonzero(st&(lam<0.7))                                          # (iii) needs a transversal crossing of S also for the shifted curves
    for i in g[::max(1,len(g)//3)][:3]: samples.append((m,zz[i],lam[i],Q1[i]))
print("time %.0f s"%(time.time()-t0)); print("(i) worst relative defect of the first variation: %.1e"%worst1); print("(ii) stable domes tested: %d, violations: %d"%(tot,bad))
def curve(z1,m):                                                         # nodes of one dome, continued a little below S by the same ODE
    y=start(np.array([z1]),m); Y=[y]; extra=0
    while extra<100 and len(Y)<20000: y=step(y,ds,m); Y.append(y); extra+=(y[1,0]<=0 or extra>0)
    return np.concatenate(Y,axis=1)[:3]
xg,wg=np.polynomial.legendre.leggauss(600); w3=0
for m,z1,lam,Q1 in samples:
    r,z,th=curve(z1,m); r=np.r_[0,r]; z=np.r_[z1,z]; th=np.r_[0,th]; u=U(r,z,m)[0]; F=[]
    for eps in (-0.02,-0.01,0,0.01,0.02):
        X=r-eps*np.sin(th)/u**2; Z=z+eps*np.cos(th)/u**2; par=np.r_[0,np.cumsum(np.hypot(np.diff(r),np.diff(z)))]; cx,cz=CubicSpline(par,X),CubicSpline(par,Z)
        pe=brentq(cz,par[-1]*0.6,par[-1]); pp=pe*(xg+1)/2; F.append(np.sum(wg*pe/2*2*np.pi*cx(pp)*U(cx(pp),cz(pp),m)[0]**4*np.hypot(cx(pp,1),cz(pp,1)))+lam*np.pi*cx(pe)**2)
    d1=(F[0]-8*F[1]+8*F[3]-F[4])/0.12; d2=(-F[0]+16*F[1]-30*F[2]+16*F[3]-F[4])/(12*0.0001); w3=max(w3,abs(d2-Q1)/max(1,abs(Q1)))
    print("(iii) m=%.1f lambda=%.3f: dP=%9.1e  d2P=%10.5f  Q(1)=%10.5f"%(m,lam,d1,d2,Q1))
print("(iii) worst relative difference: %.1e over %d domes"%(w3,len(samples)))
print("ALL OK" if tot>=100 and bad==0 and worst1<1e-4 and w3<5e-3 and len(samples)>=6 else "CHECK OUTPUT", " time %.0f s"%(time.time()-t0))
