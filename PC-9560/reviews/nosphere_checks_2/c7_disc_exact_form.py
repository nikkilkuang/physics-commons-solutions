"""c7: for the discs of c4 (chi=1, scalar-flat neck near a wall) compare -dG'/dlambda (finite differences along the family of critical discs) with the EXACT value
 sup_phi L(phi)^2/Q(phi) = L Q^{-1} L computed from the quadratic form (4.7) on radial functions.  This tests (4.6), (4.7) for discs, including the term 2 pi."""
import numpy as np, sys
from scipy.integrate import solve_ivp
from numpy.polynomial.legendre import leggauss, legvander, legder
src=open('reviews/nosphere_checks_2/c4_neck_disc.py').read(); exec(src.split("ok=True\n# (m1")[0])
def one(m1,m2,h,z1,K=14):
    psi=lambda r,z:1+m1/(2*np.hypot(r,z-h))+m2/(2*np.hypot(r,z+h))
    def dpsi(r,z):
        a=np.hypot(r,z-h); b=np.hypot(r,z+h); return -m1*r/(2*a**3)-m2*r/(2*b**3), -m1*(z-h)/(2*a**3)-m2*(z+h)/(2*b**3)
    def rhs(s,y):
        r,z,cr,cz,l=y; p=psi(r,z); pr,pz=dpsi(r,z); fr=1/r+4*pr/p; fz=4*pz/p; q=fr*cr+fz*cz
        return [cr,cz,fr-q*cr,fz-q*cz,p*p]
    ev=lambda s,y:y[1]; ev.terminal=True; ev.direction=-1
    e=1e-4; k=2*dpsi(0.0,z1)[1]/psi(0.0,z1)
    sol=solve_ivp(rhs,(0,8),[e,z1+k*e*e/2,1.0,k*e,e*psi(0,z1)**2],method='DOP853',rtol=1e-12,atol=1e-14,events=ev,dense_output=True)
    L=sol.t_events[0][0]; x,w=leggauss(80); s=e+(L-e)*(x+1)/2; r,z,cr,cz,l=sol.sol(s); n=np.hypot(cr,cz); cr/=n; cz/=n
    p=psi(r,z); pr,pz=dpsi(r,z); ltot=sol.y_events[0][0][4]
    b=r*p*p; bl=(cr/r+2*(pr*cr+pz*cz)/p)*b/p**2                         # d b/d l
    dN=((1/r+2*pr/p)*(-cz)+2*pz/p*cr)/p**2; A2=2*dN**2                    # |A|^2 (minimal), R=0
    dl=w*(L-e)/2*p*p; xi=2*l/ltot-1; V=legvander(xi,K-1)
    # derivative of Legendre basis with respect to l
    D=np.stack([np.polynomial.legendre.legval(xi,legder(np.eye(K)[j])) if j>0 else 0*xi for j in range(K)],1)*2/ltot
    # int K_V phi^2 b dl + k_g phi^2 b|_end = int 2 b_l phi phi' dl  + (b_l phi^2)|_{l=0} ;  2 pi b_l(0) phi(0)^2 = 2 pi phi(0)^2  (this is Gauss-Bonnet)
    V0=legvander(np.array([-1.0]),K-1)[0]; V1=legvander(np.array([1.0]),K-1)[0]
    M=2*np.pi*((D*(b*dl)[:,None]).T@D+(V*(bl*dl)[:,None]).T@D+(D*(bl*dl)[:,None]).T@V-0.5*(V*(A2*b*dl)[:,None]).T@V)+2*np.pi*np.outer(V0,V0)
    rr,zz,c1,c2,_=sol.y_events[0][0]; c1/=np.hypot(c1,c2); lam=-c1; sg=np.sqrt(1-lam**2); pe=psi(rr,0.0); H=4*dpsi(rr,0.0)[1]/pe**3; ell=2*np.pi*rr*pe*pe
    M+=H*ell/sg*np.outer(V1,V1); u=ell/sg
    ex=(u*V1)@np.linalg.solve(M,u*V1); one_=np.zeros(K); one_[0]=1; Q1=one_@M@one_
    y,wy=leggauss(60); q=rr*(y+1)/2; sp=np.sum(wy*2*np.pi*q*psi(q,0.0)**4)*rr/2
    return lam,sp,ex,u*u/Q1,Q1,np.linalg.eigvalsh(M).min()
ok=True
for m1,m2,h,z in ((1,1,.3,.85),(1,1,.15,.55),(1,1,.15,.75),(1,1,.07,.42),(1,.9,.3,.85),(1,.95,.15,.6),(1,.99,.07,.52)):
    d=1e-3; a=one(m1,m2,h,z); p=one(m1,m2,h,z+d); q=one(m1,m2,h,z-d)
    fd=-(p[1]-q[1])/(p[0]-q[0]); good=abs(fd/a[2]-1)<1e-3 and a[2]>=a[3]*(1-1e-9); ok&=good
    print(f'm=({m1},{m2}) h={h} z1={z}: lambda={a[0]:.3f} s^+={a[1]:.2f}  -ds^+/dlambda={fd:.4f}  exact form L Q^-1 L={a[2]:.4f}  u^2/Q(1)={a[3]:.4f}  Q(1)={a[4]:.4f} (2 pi={2*np.pi:.4f}) {"ok" if good else "FAIL"}')
print('ALL OK' if ok else 'FAILURES'); sys.exit(0 if ok else 1)
