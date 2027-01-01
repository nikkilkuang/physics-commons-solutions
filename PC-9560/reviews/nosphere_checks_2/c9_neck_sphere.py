"""c9: supplement to c8: area of the closed minimal sphere T around the neck (m1=m2=1, height h) and comparison with the values G(lambda) of the discs, so that
g(lambda) = min(G(lambda),|T|) on this family; g(1,1) = |T| if T does not touch S.  Shooting from the axis above the neck; T is found by bisection on the way in which the profile leaves the axis below the neck."""
import numpy as np
from scipy.integrate import solve_ivp
src=open('reviews/nosphere_checks_2/c4_neck_disc.py').read(); exec(src.split("ok=True\n# (m1")[0])
def shoot(h,z1,m1=1,m2=1):
    psi=lambda r,z:1+m1/(2*np.hypot(r,z-h))+m2/(2*np.hypot(r,z+h))
    def dpsi(r,z):
        a=np.hypot(r,z-h); b=np.hypot(r,z+h); return -m1*r/(2*a**3)-m2*r/(2*b**3), -m1*(z-h)/(2*a**3)-m2*(z+h)/(2*b**3)
    def rhs(s,y):
        r,z,cr,cz,A=y; p=psi(r,z); pr,pz=dpsi(r,z); fr=1/r+4*pr/p; fz=4*pz/p; q=fr*cr+fz*cz; return [cr,cz,fr-q*cr,fz-q*cz,2*np.pi*r*p**4]
    e=1e-5; k=2*dpsi(0.0,z1)[1]/psi(0.0,z1)
    ev1=lambda s,y:y[1]; ev1.terminal=True; ev1.direction=-1            # hits S
    ev2=lambda s,y:y[2]; ev2.terminal=True; ev2.direction=1             # r has a minimum
    sol=solve_ivp(rhs,(0,6*h+1),[e,z1+k*e*e/2,1.0,k*e,0.0],method='DOP853',rtol=1e-10,atol=1e-12,events=[ev1,ev2])
    return sol
for h in (0.15,0.07,0.03,0.015):
    # classify: first r-minimum after the maximum: is z' <0 (passes below) or >0 ?
    def cls(z1):
        sol=shoot(h,z1)
        if len(sol.t_events[0]): return -1,sol,None                         # hits S
        if len(sol.t_events[1])==0: return 0,sol,None
        y=sol.y_events[1][0]; return (1 if y[3]>0 else -1),sol,y             # at the minimum of r: moving up / down
    zs=h+np.linspace(.02,.4,39); c=[cls(z)[0] for z in zs]
    found=False
    for i in range(len(zs)-1):
        if c[i]>0 and c[i+1]<0:
            a,b=zs[i],zs[i+1]
            for _ in range(36):
                m=(a+b)/2
                if cls(m)[0]>0: a=m
                else: b=m
            _,sol,mn=cls(a)
            if mn is not None and mn[0]<3e-2 and 0<mn[1]<h: print(f'h={h}: sphere T from z={a:.5f} to z={mn[1]:.5f} (r_min {mn[0]:.1e}), |T| = {mn[4]:.2f}'); found=True
    if not found: print(h,'not found',c)
