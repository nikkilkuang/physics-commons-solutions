# Does the bent tube of Theorem Q satisfy (H1)-(H3)?  Theorem Q only asks for caps of revolution with positive profile curvature; (H3) needs kappa_2 < 3 kappa_1 at the contact point.
# Construct one admissible choice: cap exactly round (radius Rc < a) for polar angles <= th1, smooth C^infty junction with the cylinder, and locate the contact point.
import numpy as np
from scipy.integrate import quad, cumulative_trapezoid
from scipy.optimize import brentq
a,rho,ell,ellp,Rc,th1=1.0,2.5,0.3,0.1,1.0,np.radians(60)
# curvature of the profile as a function of arclength: 1/Rc on [0,Rc*th1], then (1/Rc)*phi((s-s1)/L), phi smooth, 1 -> 0 flat to infinite order at both ends, with a shape parameter c
bump=lambda x: np.where(x>0,np.exp(-1/np.maximum(x,1e-12)),0.0)
def phi(x,c):
    return bump(1-x)/(bump(1-x)+c*bump(x))
def profile(c,n=200001):
    I=quad(lambda x: float(phi(np.array(x),c)),0,1)[0]; L=(np.pi/2-th1)*Rc/I; s1=Rc*th1
    s=np.linspace(0,s1+L,n); k=np.where(s<=s1,1/Rc,phi(np.clip((s-s1)/L,0,1),c)/Rc); th=cumulative_trapezoid(k,s,initial=0)
    r=cumulative_trapezoid(np.cos(th),s,initial=0); z=-cumulative_trapezoid(np.sin(th),s,initial=0); return s,k,th,r,z-z[-1]
Rc=a/profile(1.0)[3][-1]        # the radius at the junction scales with Rc
s,k,th,r,z=profile(1.0); kp=np.sin(th)[1:]/r[1:]; print('radius of the round part Rc =',round(Rc,4),'< a = 1')
print(f'cap: radius at junction {r[-1]:.6f} (=a), polar angle at junction {np.degrees(th[-1]):.4f} deg, height {z[0]:.4f}, profile curvature >= 0: {k.min()>=0}, min H on cap = {(k[1:]+kp).min():.4f}')
ratio=np.maximum(k[1:],kp)/np.maximum(np.minimum(k[1:],kp),1e-300); i=np.argmax(ratio>=3); print(f'kappa_2/kappa_1 < 3 exactly for polar angles < {np.degrees(th[1:][i]):.2f} deg; round part: <= 60 deg')
# centre line: circle of radius rho about the origin (axis a), clothoid-type transition of length ell (turning angle beta), straight piece ellp
ks=lambda s: (1/rho)*float(phi(np.array(s/ell),1.0)); beta=quad(ks,0,ell)[0]
ss=np.linspace(0,ell,4001); ang=cumulative_trapezoid([ks(q) for q in ss],ss,initial=0)
h=lambda t0: np.interp(t0,th,r)*np.sin(t0)+np.interp(t0,th,z)*np.cos(t0)          # support function of the cap about the junction centre
def gap(om):                # y-coordinate of the highest point of the end below the plane Pi = {y=0}; tangent angle with n_Pi is om at the end of the circular arc
    dirs=om-ang; Jy=-rho*np.sin(om)+np.trapezoid(np.cos(dirs),ss)+ellp*np.cos(om-beta); return Jy+h(abs(om-beta))
om=brentq(gap,beta,1.2); print(f'contact with Pi: circular arc ends at {np.degrees(om):.2f} deg before Pi, angle between end tangent and n_Pi = polar angle of the contact point = {np.degrees(om-beta):.2f} deg < 60 deg')
print('tube: min H >= 1/a - 1/(rho-a) =',1/a-1/(rho-a),'> 0.  So with this choice kappa_1 = kappa_2 = 1/Rc near the contact: (H1)-(H3) hold.')
# and a choice of cap allowed by Theorem Q that violates (H3): a flat-nosed or pointed cap, e.g. an ellipsoidal cap r=a sin t, z=e cos t:
for e in (0.5,1.0,2.0):
    t=np.linspace(1e-6,np.pi/2,20001); w=np.sqrt(a*a*np.cos(t)**2+e*e*np.sin(t)**2); km=a*e/w**3; kpp=e/(a*w); pol=np.degrees(np.arctan2(e*np.sin(t),a*np.cos(t)))
    q=np.maximum(km,kpp)/np.minimum(km,kpp); bad=pol[q>=3]; print(f'  ellipsoidal cap e/a={e}: max ratio {q.max():.2f}',('; ratio >= 3 for normals with polar angle >= %.1f deg'%bad.min()) if len(bad) else '')
