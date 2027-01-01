r"""Independent test of Step 4: P_lambda(E) = |dE in X| + lambda |S \ dE| for a scalar-flat example.
X = {z>=0} with metric psi^4 delta, psi = 1 + m/2(1/|x-p|+1/|x-p'|), p=(0,0,h): R=0, S={z=0} is totally geodesic (H_S=0), the end of X is at p.
Uncovered region D = disc in S; the critical surface W leaves S so that the angle inside E is gamma, cos gamma = lambda, and closes up above p (chi=1).
Family by shooting from the axis, parameter z0.  Checks: P_{z0} = s lambda_{z0} (first variation, i.e. g' = s);
on branches with s'(lambda)<0 and Q(1)>0:  -s'(lambda) >= (l/sin)^2/Q(1) with Q(1)=2 pi - 1/2 int|A|^2, and -s' >= l^2/(2 pi (1-lambda^2))."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]   # at most one core per script
import numpy as np
from scipy.integrate import solve_ivp, simpson
from scipy.interpolate import CubicSpline
m=1.0
def mk(h):
    def psi(r,z): return 1+m/2*(1/np.sqrt(r*r+(z-h)**2)+1/np.sqrt(r*r+(z+h)**2))
    def dpsi(r,z):
        a=(r*r+(z-h)**2)**-1.5; b=(r*r+(z+h)**2)**-1.5
        return -m/2*r*(a+b), -m/2*((z-h)*a+(z+h)*b)
    return psi,dpsi
def curve(h,z0):
    psi,dpsi=mk(h)
    def rhs(s,y):
        r,z,p,A,A2=y; f=psi(r,z); fr,fz=dpsi(r,z); dn=-np.sin(p)*fr+np.cos(p)*fz; sr=np.sin(p)/r; k2=(-sr+2*dn/f)/f**2
        return [np.cos(p),np.sin(p),-sr+4*dn/f,2*np.pi*r*f**4,2*np.pi*r*f**4*2*k2**2]
    f=psi(0,z0); fz=dpsi(0,z0)[1]; e=1e-5; al=2*fz/f
    y0=[e,z0+al*e*e/2,al*e,np.pi*e*e*f**4,0.0]
    ev=lambda s,y:y[1]; ev.terminal=True; ev.direction=-1
    ax=lambda s,y:y[0]-1e-7; ax.terminal=True; ax.direction=-1
    far=lambda s,y:y[0]-20; far.terminal=True
    sol=solve_ivp(rhs,[0,60],y0,events=[ev,ax,far],method='DOP853',rtol=1e-10,atol=1e-12)
    if len(sol.t_events[0])==0: return None
    r,z,p,A,A2=sol.y[:,-1]
    xs=np.linspace(0,r,2001); s=simpson(2*np.pi*xs*psi(xs,0*xs)**4,x=xs)
    return -np.cos(p),A,A2,s,2*np.pi*r*psi(r,0)**2,r
allok=True
for h in (0.2,0.35,0.5,0.7):
    zs=np.linspace(h+0.03,h+1.5,300); D=np.array([(z0,)+c for z0 in zs if (c:=curve(h,z0)) is not None])
    z0,lam,A,A2,s,l,r=D.T; Q=2*np.pi-0.5*A2
    # relevant branch: free-boundary end lambda=0 (largest z0 with lambda=0) down to the fold where lambda is maximal
    k0=np.where(np.diff(np.sign(lam))!=0)[0]; k1=np.argmax(np.where(lam<0.9999,lam,-1)); k0=k0[k0>k1]
    if len(k0)==0: print(h,'no branch'); continue
    za,zb=z0[k1],z0[k0[0]+1]
    n=61; zz=0.5*(za+zb)-0.5*(zb-za)*np.cos(np.pi*np.arange(n)/(n-1))      # Chebyshev nodes on the branch
    E=np.array([curve(h,z) for z in zz]); lam,A,A2,s,l,r=E.T; P=A+lam*s; Q=2*np.pi-0.5*A2; sin2=1-lam**2
    x=np.cos(np.pi*np.arange(n)/(n-1)); x=-x
    c=[np.polynomial.chebyshev.Chebyshev.fit(zz,v,deg=n-1) for v in (lam,P,s)]
    zt=np.linspace(za,zb,400)[1:-1]; dl,dP,ds=[q.deriv()(zt) for q in c]
    err=np.max(np.abs(dP-c[2](zt)*dl))/np.max(np.abs(c[2](zt)*dl))
    L=np.polynomial.chebyshev.Chebyshev.fit(zz,l,deg=n-1)(zt); QQ=np.polynomial.chebyshev.Chebyshev.fit(zz,Q,deg=n-1)(zt); la=c[0](zt); S=c[2](zt)
    sp=ds/dl; ok=(dl<0)&(np.abs(dl)>1e-3*np.max(np.abs(dl)))&(la<0.999)
    q1=-sp[ok]*QQ[ok]*(1-la[ok]**2)/L[ok]**2; q2=-sp[ok]*2*np.pi*(1-la[ok]**2)/L[ok]**2; q3=-sp[ok]*(1-la[ok]**2)/S[ok]; iso=L[ok]**2/(np.pi*S[ok])
    print(f'h={h}: branch lambda in [{la[ok].min():.3f},{la[ok].max():.3f}], identity dP = s dlambda: rel. error {err:.1e}')
    print(f'   min -s\'/(x^2/Q(1)) = {q1.min():.4f} (>=1)   min -s\' 2 pi sin^2/l^2 = {q2.min():.4f} (>=1)   l^2/(pi s) in [{iso.min():.2f},{iso.max():.2f}]   min of -s\' sin^2/s - l^2/(2 pi s) = {(q3-iso/2).min():.3f} (>=0)')
    allok&=err<1e-3 and q1.min()>=1-1e-3 and q2.min()>=1-1e-3
print('ALL OK' if allok else 'SOMETHING TO CHECK')
