r"""Is the touching minimal sphere T of t5 really the least-area enclosure (hull) of S?  Shoot horizontally from every height z0 in [0,h) on the axis below p
and list all minimal spheres around p that close smoothly; compare areas, and compare with direct competitors: spheres |x-p'|=rho around p, and T itself.
Also: stability of T (first Dirichlet-free eigenvalue of the axisymmetric Jacobi operator, by the sign of a Jacobi field = derivative of the shooting family)."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]   # at most one core per script
import numpy as np, sys
sys.path.insert(0,'reviews/lower_b_checks_i')
from scipy.integrate import solve_ivp, quad
from t5_contact_search import setup, contact
def shoot(c,h,z0):
    psi,dpsi=setup(c,h)
    def rhs(s,y):
        r,z,p,A=y; f=psi(r,z); fr,fz=dpsi(r,z)
        return [np.cos(p),np.sin(p),-np.sin(p)/r+4*(-np.sin(p)*fr+np.cos(p)*fz)/f,2*np.pi*r*f**4]
    f=psi(0,z0); fz=dpsi(0,z0)[1]; e=1e-5*(h-z0); al=2*fz/f
    ax=lambda s,y:y[0]-0.5*e; ax.terminal=True; ax.direction=-1
    turn=lambda s,y:y[2]-np.pi; turn.terminal=True; turn.direction=1
    down=lambda s,y:y[2]+0.05; down.terminal=True; down.direction=-1
    far=lambda s,y:y[0]-60; far.terminal=True
    sol=solve_ivp(rhs,[0,400],[e,z0+al*e*e/2,al*e,np.pi*e*e*f**4],events=[ax,turn,down,far],method='DOP853',rtol=1e-11,atol=1e-14)
    return len(sol.t_events[1])>0, sol.y[0,-1], sol.y[3,-1]
GL=np.polynomial.legendre.leggauss(80)
def sphere_area(c,h,zc,rho):   # Euclidean sphere centre (0,zc), radius rho; composite Gauss rule graded toward the pole of the sphere closest to p
    psi,_=setup(c,h); br=np.concatenate([[0],np.pi*np.geomspace(1e-6,1,40)]); tot=0.0
    for x0,x1 in zip(br[:-1],br[1:]):
        t=0.5*(x1-x0)*GL[0]+0.5*(x0+x1); th=t if h>=zc else np.pi-t
        tot+=0.5*(x1-x0)*np.sum(GL[1]*2*np.pi*rho*rho*np.sin(th)*psi(rho*np.sin(th),zc+rho*np.cos(th))**4)
    return tot
for c in (0.0,0.6,0.9,0.95):
    h=contact(c); _,_,A0=shoot(c,h,0.0)
    zs=h*(1-np.geomspace(1,0.02,80)); zs[0]=0.0; st=[shoot(c,h,z) for z in zs]
    roots=[]
    for i in range(1,len(zs)):
        if st[i][0]!=st[i-1][0]:
            a,b=zs[i-1],zs[i]; ta=st[i-1][0]
            for _ in range(45):
                m=0.5*(a+b)
                if shoot(c,h,m)[0]==ta: a=m
                else: b=m
            roots.append((a/h,shoot(c,h,a)[2]))
    from scipy.optimize import minimize
    best=min((sphere_area(c,h,zc,rho),zc,rho) for zc in np.linspace(0.3*h,2.5*h,60) for rho in np.linspace(0.05*h,0.999*zc,60) if abs(zc-h)<0.98*rho)
    print(f'c={c}: h*={h:.5f}, |T| (touching) = {A0:.3f}; other closed minimal spheres at z0/h, area: {[(round(float(x),4),float(f'{A:.6g}')) for x,A in roots if A<50*A0 and x>1e-6]};  best Euclidean round sphere in z>0: {best[0]:.3f} >= |T|: {best[0]>=A0*(1-1e-6)}')
    # slightly larger h: T(h) detaches from S, i.e. closes for some z0>0 -> stable branch (T moves away from S as p moves away)
    h2=h*1.01; lo,hi=0.0,0.6*h2; t0=shoot(c,h2,0.0)[0]
    zz=np.linspace(0,0.6*h2,60); s2=[shoot(c,h2,z)[0] for z in zz]; k=[i for i in range(1,60) if s2[i]!=s2[i-1]]
    print(f'      h=1.01 h*: closing heights z0/h = {[round(float(zz[i]/h2),3) for i in k]}   (T(h) has moved off S)')
