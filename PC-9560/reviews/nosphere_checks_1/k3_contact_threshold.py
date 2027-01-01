"""How small can sup H_S * sqrt(A_0) be when the hull touches S?  Two-centre family u = 1+m/(2|x-p|)+a m/(2|x+p|) on z>=0 (R=0, H_S>=0, H_S=0 for a=1).
p is the end ("infinity" of X), so the hull of S is the least-area surface around p in {z>=0}.  Contact starts when the closed minimal sphere round p touches z=0.
Printed: h/m, the largest a with contact (threshold), H_S(0) sqrt(A_0), and the isoperimetric constant of S,
   iso = min over centred discs of l^2/|D|  ((h2) asks for iso >= 3.5 pi = 10.996 when l <= 1 in units where |S| ~ 4 pi, i.e. on all scales comparable with sqrt(A_0)).
"""
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq
m=1.0
def fields(a,h):
    def u(r,z): return 1+m/(2*np.hypot(r,z-h))+a*m/(2*np.hypot(r,z+h))
    def du(r,z):
        d1=np.hypot(r,z-h); d2=np.hypot(r,z+h)
        return (-m/2*r/d1**3-a*m/2*r/d2**3, -m/2*(z-h)/d1**3-a*m/2*(z+h)/d2**3)
    return u,du
def shoot_up(a,h,zb):
    """start at the bottom point (0,zb), zb<h, go outwards and up around p; return the angle defect when the axis is reached or the closest approach"""
    u,du=fields(a,h)
    def rhs(t,y):
        r,z,th,A=y; c,s=np.cos(th),np.sin(th); U=u(r,z); ur,uz=du(r,z)
        dn=(-s*ur+c*uz)/U; k2=s/r if r>1e-9 else 2*dn
        return [c,s,4*dn-k2,2*np.pi*max(r,0)*U**4]
    e=1e-6; U=u(0,zb); k=2*du(0,zb)[1]/U
    ev=lambda t,y: np.cos(y[2]) ; ev.terminal=False
    top=lambda t,y: y[2]-np.pi; top.terminal=True; top.direction=1
    ax=lambda t,y: y[0]-1e-5; ax.terminal=True; ax.direction=-1
    # stop also at the closest approach to the axis on the way back (r' changes sign from - to +, i.e. cos(theta) up through 0 or theta=pi)
    near=lambda t,y: np.cos(y[2]) if y[0]<0.05 and t>0.2 else -1.0
    near.terminal=True; near.direction=1
    sol=solve_ivp(rhs,(0,40),[e,zb+k*e*e/2,k*e,np.pi*e*e*U**4],events=[top,ax,near],rtol=1e-10,atol=1e-12,max_step=0.05)
    if len(sol.t_events[1]): return ('axis',sol.y_events[1][0])
    if len(sol.t_events[0]): return ('flat',sol.y_events[0][0])
    if len(sol.t_events[2]): return ('near',sol.y_events[2][0])
    return ('none',sol.y[:,-1])
def closes(a,h,zb):
    """sign function: +1 if the curve becomes horizontal (theta=pi) before the axis, -1 if it hits the axis first"""
    k,y=shoot_up(a,h,zb)
    if k=='flat': return y[0]          # radius at which theta=pi: >0
    return -1.0                        # repelled from the axis with theta<pi ('none') or hits it: other side of the threshold
def threshold(h):
    # find a such that the minimal sphere through the origin (zb=0) closes smoothly
    f=lambda a: closes(a,h,0.0)
    aa=np.linspace(0,1,41); v=[f(a) for a in aa]
    out=[]
    for i in range(40):
        if np.isfinite(v[i]) and np.isfinite(v[i+1]) and v[i]*v[i+1]<0:
            lo,hi=aa[i],aa[i+1]
            for _ in range(45):
                mid=(lo+hi)/2; w=f(mid)
                if w*v[i]>0: lo=mid
                else: hi=mid
            out.append(lo if v[i]>0 else hi)
    return out
def iso(a,h):
    u,_=fields(a,h); best=1e9
    for r in np.geomspace(0.01,30,400):
        D=quad(lambda x:2*np.pi*x*u(x,0)**4,0,r,limit=200,epsrel=1e-9)[0]; l=2*np.pi*r*u(r,0)**2
        best=min(best,l*l/D)
    return best
print('  h/m      a*       A_0/m^2   H_S(0) sqrt(A_0)  sup H_S sqrt(A_0)   iso(S)   (3.5 pi = 10.996)')
for h in (0.5,0.45,0.4,0.35,0.3,0.25,0.2,0.15):
    for a in threshold(h):
        k,y=shoot_up(a,h,0.0); A=y[3]
        assert y[0]<0.05, (h,a,k,y)          # the curve really closes up at the axis
        u,du=fields(a,h); H=lambda r:4*du(r,0.)[1]/u(r,0.)**3
        rr=np.linspace(0,5,2000); sH=max(H(r) for r in rr)
        print('%6.3f %9.5f %10.4f %14.5f %18.5f %12.4f'%(h,a,A,H(0)*np.sqrt(A),sH*np.sqrt(A),iso(a,h)))
