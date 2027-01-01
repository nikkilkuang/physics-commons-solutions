r"""Attempted counterexamples to Prop. 4.4: scalar-flat metrics psi^4 delta on {z>=0}, S = {z=0}, end of X at p=(0,0,h),
psi = 1 + 1/(2|x-p|) + c/(2|x-p'|), 0<=c<1 (c=1: S totally geodesic; H_S = 4 psi^{-3} d_z psi > 0 for c<1).
For each c find h*(c) for which a minimal sphere T that closes up around p TOUCHES S at q=0 (shoot from q horizontally;
for h<h* the curve turns over before the axis, for h>h* it runs away; at h* it closes on the axis above p).
Report the scale-invariant number  max H_S * sqrt(A0)  and the isoperimetric defect of S,
I = max over discs D={rho<rho0}, |D| <= 2.1 A0, of 3.5 pi |D| / l(dD)^2   ((h2) asks I <= 1; a flat disc has I = 0.875)."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]   # at most one core per script
import numpy as np
from scipy.integrate import solve_ivp, cumulative_simpson
def setup(c,h):
    def psi(r,z): return 1+0.5/np.sqrt(r*r+(z-h)**2)+0.5*c/np.sqrt(r*r+(z+h)**2)
    def dpsi(r,z):
        a=0.5*(r*r+(z-h)**2)**-1.5; b=0.5*c*(r*r+(z+h)**2)**-1.5
        return -r*(a+b), -((z-h)*a+(z+h)*b)
    return psi,dpsi
def shoot(c,h):
    psi,dpsi=setup(c,h)
    def rhs(s,y):
        r,z,p,A=y; f=psi(r,z); fr,fz=dpsi(r,z)
        return [np.cos(p),np.sin(p),-np.sin(p)/r+4*(-np.sin(p)*fr+np.cos(p)*fz)/f,2*np.pi*r*f**4]
    f=psi(0,0.); fz=dpsi(0,0.)[1]; e=1e-6*h; al=2*fz/f
    ax=lambda s,y:y[0]-1e-5*h; ax.terminal=True; ax.direction=-1
    turn=lambda s,y:y[2]-np.pi; turn.terminal=True; turn.direction=1
    down=lambda s,y:y[2]+0.05; down.terminal=True; down.direction=-1
    far=lambda s,y:y[0]-60; far.terminal=True
    sol=solve_ivp(rhs,[0,400],[e,al*e*e/2,al*e,np.pi*e*e*f**4],events=[ax,turn,down,far],method='DOP853',rtol=1e-12,atol=1e-15)
    r,z,p,A=sol.y[:,-1]
    return (len(sol.t_events[1])>0),r,p,A
def contact(c):
    prev=None
    for h in np.geomspace(2.0,2e-3,260):
        t,r,p,A=shoot(c,h)
        if prev is not None and t and not prev[1]:
            a,b=h,prev[0]            # turned at a, not at b
            for _ in range(48):
                mid=0.5*(a+b); tt=shoot(c,mid)
                if tt[0]: a=mid
                else: b=mid
            return a
        prev=(h,t)
    return None
if __name__=='__main__':
    print('    c      h*        A0      closing r/h   maxH_S*sqrt(A0)   isop. defect I   rho0/h of worst disc   l^2/(pi |D|) there')
    for c in (-1.0,-0.5,0.0,0.2,0.4,0.6,0.8,0.9,0.95,0.99):
        h=contact(c)
        if h is None: print(f'{c:6.3f}  no closed T touching S found'); continue
        t,rc,p,A0=shoot(c,h); psi,dpsi=setup(c,h)
        r=np.concatenate([np.linspace(0,20*h,200001),np.linspace(20*h,60,200001)[1:]]); f=psi(r,0*r); H=4*dpsi(r,0*r)[1]/f**3
        D=np.concatenate([[0],np.cumsum(np.diff(r)*0.5*2*np.pi*(r[1:]*f[1:]**4+r[:-1]*f[:-1]**4))]); l=2*np.pi*r*f**2
        k=(D>0)&(D<=2.1*A0)&(r>1e-3*h); I=3.5*np.pi*D[k]/l[k]**2; j=np.argmax(I)
        print(f'{c:6.3f} {h:9.6f} {A0:10.3f} {rc/h:11.1e} {H.max()*np.sqrt(A0):16.4f} {I[j]:16.3f} {r[k][j]/h:16.2f} {l[k][j]**2/np.pi/D[k][j]:20.3f}')
