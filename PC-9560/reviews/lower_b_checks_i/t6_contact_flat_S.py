r"""Second attempt at a counterexample: S intrinsically FLAT (so (h2) holds: I = 0.875), H_S>0, R>=0, and 'bubbles' near the contact.
psi = 1 + sum_j (m_j/2)(1/|x-p_j| - 1/|x-p_j'|)  (odd images: psi=1 on S={z=0}); p_1 = end of X; further charges m_j>0 are extra necks/stars (R>=0 after filling them with dust)
sitting next to the contact point, on the axis or as uniform rings.  T is shot from q=0 horizontally as in t5 and must close above p_1 and enclose only p_1.
Reported: contact height h*, A0, max H_S sqrt(A0).  Prop. 4.4 forbids contact with small max H_S sqrt(A0)."""
import os; [os.environ.setdefault(k,'1') for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS')]   # at most one core per script
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import ellipk, ellipe
def ring(R,h):   # potential of a unit ring of radius R at height h : (1/2pi) int dphi/|x-y|, and its gradient (via elliptic integrals)
    def V(r,z):
        d2=(r+R)**2+(z-h)**2; m=4*r*R/d2; return 2/np.pi*ellipk(m)/np.sqrt(d2)
    return V
def build(charges):
    def V1(m,R,h):
        if R==0: return lambda r,z: 0.5*m*(1/np.sqrt(r*r+(z-h)**2)-1/np.sqrt(r*r+(z+h)**2))
        A,B=ring(R,h),ring(R,-h); return lambda r,z: 0.5*m*(A(r,z)-B(r,z))
    Vs=[V1(*c) for c in charges]
    psi=lambda r,z: 1+sum(v(r,z) for v in Vs)
    def dpsi(r,z,e=1e-6):
        k=1e-4*charges[0][2]
        fr=(8*(psi(r+k,z)-psi(abs(r-k),z))-(psi(r+2*k,z)-psi(abs(r-2*k),z)))/(12*k); fz=(8*(psi(r,z+k)-psi(r,z-k))-(psi(r,z+2*k)-psi(r,z-2*k)))/(12*k)
        return fr,fz
    return psi,dpsi
def shoot(charges):
    psi,dpsi=build(charges); h=charges[0][2]
    def rhs(s,y):
        r,z,p,A=y; f=psi(r,z); fr,fz=dpsi(r,z)
        return [np.cos(p),np.sin(p),-np.sin(p)/r+4*(-np.sin(p)*fr+np.cos(p)*fz)/f,2*np.pi*r*f**4]
    f=psi(1e-9,0.); fz=dpsi(1e-9,0.)[1]; e=1e-4*h; al=2*fz/f
    ax=lambda s,y:y[0]-0.5*e; ax.terminal=True; ax.direction=-1
    turn=lambda s,y:y[2]-np.pi; turn.terminal=True; turn.direction=1
    down=lambda s,y:y[2]+0.05; down.terminal=True; down.direction=-1
    far=lambda s,y:y[0]-40*h-5; far.terminal=True
    sol=solve_ivp(rhs,[0,200],[e,al*e*e/2,al*e,np.pi*e*e*f**4],events=[ax,turn,down,far],method='DOP853',rtol=1e-9,atol=1e-12,max_step=h)
    return len(sol.t_events[1])>0,sol.y[0,-1],sol.y[3,-1],psi,dpsi
def contact(mk,label):
    prev=None
    for h in np.geomspace(2.0,0.03,70):
        t=shoot(mk(h))
        if prev is not None and t[0] and not prev[1]:
            a,b=h,prev[0]
            for _ in range(30):
                mid=0.5*(a+b); 
                if shoot(mk(mid))[0]: a=mid
                else: b=mid
            t=shoot(mk(a)); r=np.linspace(1e-6,20*a,4001); Hs=np.array([4*t[4](q,0.0)[1]/t[3](q,0.0)**3 for q in r])
            print(f'{label:58s} h*={a:.4f} closing r/h={t[1]/a:.0e} A0={t[2]:9.3f}  max H_S sqrt(A0)={Hs.max()*np.sqrt(t[2]):8.3f}'); return
        prev=(h,t[0])
    print(f'{label:58s} no contact found')
contact(lambda h:[(1.0,0,h)],'single end, S flat')
for q in (0.02,0.1): contact(lambda h:[(1.0,0,h),(q,1.0*h,0.3*h)],f'+ ring bubble m={q} at rho=h, z=0.3h')
for q in (0.02,0.1): contact(lambda h:[(1.0,0,h),(q,2.0*h,0.5*h)],f'+ ring bubble m={q} at rho=2h, z=0.5h')
contact(lambda h:[(1.0,0,h),(0.5,3.0*h,1.0*h)],'+ heavy ring m=0.5 at rho=3h, z=h')
contact(lambda h:[(1.0,0,h),(0.5,0,3.5*h)],'+ second hole m=0.5 above T, z=3.5h')
