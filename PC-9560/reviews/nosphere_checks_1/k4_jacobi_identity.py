"""Exact test of (4.7) as used in Step 4 (cos gamma = -lambda, trace on S priced lambda, H_S != 0, non-constant phi, curved ambient metric).
For the family Sigma_lambda of critical points of |Sigma|+lambda|D| with normal speed phi (w.r.t. lambda, in the direction N out of the priced set) one has
     Q(phi) = -(1/sin g) oint phi = -ds/dlambda ,     Q(phi) = J(phi) - 1/2 int(R+|A|^2)phi^2 + (1/sin g) oint H_S phi^2 .
Here N is taken out of E = {priced side}; s = |D| = |E cap S|; ds/dlambda = +(1/sin g) oint phi_N.
Two-centre metric u^4 delta, R = 0 (see k2)."""
import numpy as np
from scipy.integrate import solve_ivp, quad, simpson
m=1.0
def F(a,h):
    u=lambda r,z:1+m/(2*np.hypot(r,z-h))+a*m/(2*np.hypot(r,z+h))
    def du(r,z):
        d1=np.hypot(r,z-h); d2=np.hypot(r,z+h)
        return (-m/2*r/d1**3-a*m/2*r/d2**3, -m/2*(z-h)/d1**3-a*m/2*(z+h)/d2**3)
    return u,du
def curve(a,h,z0,n=4001):
    u,du=F(a,h)
    def rhs(t,y):
        r,z,th=y; c,s=np.cos(th),np.sin(th); U=u(r,z); ur,uz=du(r,z); dn=(-s*ur+c*uz)/U
        k2=s/r if r>1e-9 else 2*dn
        return [c,s,4*dn-k2]
    ev=lambda t,y:y[1]; ev.terminal=True; ev.direction=-1
    e=1e-6; k=2*du(0,z0)[1]/u(0,z0)
    sol=solve_ivp(rhs,(0,60),[e,z0+k*e*e/2,k*e],events=ev,rtol=1e-12,atol=1e-14,dense_output=True,max_step=0.05)
    if not len(sol.t_events[0]): return None
    T=sol.t_events[0][0]; x=np.linspace(0,1,n); return T,x,sol.sol(x*T)
def data(a,h,z0,d=1e-4):
    u,du=F(a,h)
    c0,cp,cm=curve(a,h,z0),curve(a,h,z0+d),curve(a,h,z0-d)
    T,x,y=c0; r,z,th=y; t=x*T
    U=u(r,z); ur,uz=du(r,z); n=np.array([-np.sin(th),np.cos(th)])          # upward/outward from p at the top: n points out of E (E = side of p)
    k1=np.array([4*(-np.sin(b)*p+np.cos(b)*q)/w-(np.sin(b)/max(rr,1e-12)) for b,p,q,w,rr in zip(th,ur,uz,U,r)]); k2=np.sin(th)/np.maximum(r,1e-12)
    k1[0]=k2[0]=2*uz[0]/U[0]
    lam=lambda c:-np.cos(c[2][2,-1]); s=lambda c:quad(lambda q:2*np.pi*q*u(q,0)**4,0,c[2][0,-1],epsabs=1e-13,epsrel=1e-13,limit=300)[0]
    dl=(lam(cp)-lam(cm)); ds=(s(cp)-s(cm))/dl
    phi=U**2*((cp[2][0]-cm[2][0])*n[0]+(cp[2][1]-cm[2][1])*n[1])/dl
    L=lam(c0); sg=np.sqrt(1-L*L); l=2*np.pi*r[-1]*U[-1]**2
    phit=np.gradient(phi,t,edge_order=2)
    # R(tau)=u^2 r, dtau=u^2 dt ; R_tau = (u^2 r)_t/u^2
    Rtau=(2*U*(ur*np.cos(th)+uz*np.sin(th))*r+U**2*np.cos(th))/U**2
    J=2*np.pi*(simpson(r*phit**2,x=t)+phi[0]**2+simpson(Rtau*2*phi*phit,x=t))
    A2=simpson((k1-k2)**2/2*2*np.pi*r*phi**2,x=t)
    HS=4*du(r[-1],0.)[1]/u(r[-1],0.)**3
    Q=J-0.5*A2+HS*l*phi[-1]**2/sg
    return L,s(c0),ds,Q,l*phi[-1]/sg,HS,J,phi
print('   a    h    lambda      s         ds/dl     (1/sin)oint phi    Q(phi)      -ds/dl-Q   H_S-term share')
for a,h in ((1.0,0.35),(0.8,0.4),(0.5,0.45),(0.3,0.45)):
    for z0 in (h+0.45,h+0.6,h+0.9,h+1.4):
        try: L,s,ds,Q,b,HS,J,phi=data(a,h,z0)
        except Exception as e: continue
        print('%5.2f %5.2f %8.4f %10.4f %11.5f %14.5f %14.5f %11.2e   %8.4f'%(a,h,L,s,ds,b,Q,(-ds-Q)/abs(ds),HS*phi[-1]**2/np.sqrt(1-L*L)))
