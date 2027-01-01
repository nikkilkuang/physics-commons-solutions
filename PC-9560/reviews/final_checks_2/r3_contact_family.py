"""Sanity test of the STATEMENT of Proposition 4.4 in an explicit family (not of its proof).
X = {z >= 0} minus p, p = (0,0,h), g = u^4 delta, u = 1 + m/|x-p| - m/|x-p*|, p* = (0,0,-h).  u is harmonic, so R_g = 0 (kappa = 0);
S = {z=0} is a flat plane (u = 1 there) with H_S = 4 d_z u = 8 m h/(rho^2+h^2)^{3/2} > 0 for the normal into X.  X has a second end at p.
The hull of S seen from the end p is the least-area surface around p in {z>=0}; it touches S when its lowest point reaches z = 0.
Axisymmetric minimal surfaces around p are computed by shooting from both axis points and matching on the plane z = h; continuation in m/h.
At the first m/h for which the lowest point is z0 = 0 the scale invariant number H_S(0)*sqrt(A_0) must be larger than
the value 3*sqrt(1e-9) = 9.5e-5 allowed in Prop 4.4 (kappa = 0, rho_0 = infinity)."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
h=1.0
def U(r,z,m):
    a=np.hypot(r,z-h); b=np.hypot(r,z+h)
    return 1+m/a-m/b,-m*r/a**3+m*r/b**3,-m*(z-h)/a**3+m*(z+h)/b**3
def shoot(z0,m,up):
    """from the axis point (0,z0) to the plane z=h; up=True: lower half, counterclockwise (th=0 at start); up=False: upper half, clockwise (tangent (1,0), surface below-right)."""
    sg=1.0 if up else -1.0                   # N = sg*(sin th,-cos th) is the normal pointing away from p
    def rhs(s,y):
        r,z,th,A=y; u,ur,uz=U(r,z,m); N=(sg*np.sin(th),-sg*np.cos(th))
        dl=4*(ur*N[0]+uz*N[1])/u             # H_delta(N) = sg*(th' + sin th/r) = -dl
        return [np.cos(th),np.sin(th),-sg*dl-np.sin(th)/r,2*np.pi*r*u**4]
    u,ur,uz=U(0,z0,m); dl=4*(-sg*uz)/u; k=-sg*dl/2; e=1e-4
    ev=lambda s,y:y[1]-h; ev.terminal=True
    s=solve_ivp(rhs,[0,40*h],[e,z0+k*e*e/2,k*e,np.pi*e*e*u**4],events=ev,rtol=1e-11,atol=1e-13)
    return s.y[:,-1]
def eqs(z0,z1,m):
    a=shoot(z0,m,True); b=shoot(z1,m,False)
    return [a[0]-b[0],np.sin(a[2]+b[2]-0.0) if False else (a[2]-(b[2]+np.pi)),a[3]+b[3]]
# at the matching plane the lower curve goes up (th~pi/2), the upper one goes down (th~-pi/2): th_low = th_up + pi
guess=[h-0.02,h+0.02]; m=0.02; last=None; tab=[]
for m in np.concatenate([np.arange(0.02,0.2,0.02),np.arange(0.2,3.0,0.02)]):
    if tab: guess=[tab[-1][1]-(m-tab[-1][0])*0.9,tab[-1][2]+(m-tab[-1][0])*0.9]
    sol,info,ier,msg=fsolve(lambda v:eqs(v[0],v[1],m)[:2],guess,full_output=True,xtol=1e-11)
    if ier!=1: print('no solution found at m/h=',m); break
    A=eqs(*sol,m)[2]; tab.append((m,sol[0],sol[1],A))
    if sol[0]<=0: break
for t in tab[::4]+[tab[-1]]: print("m/h=%.3f  lowest z0=%.5f  top z1=%.5f  area=%.5f  area/(64 pi m^2)=%.5f  H_S(0)sqrt(A)=%.4f"%(t[0],t[1],t[2],t[3],t[3]/(64*np.pi*t[0]**2),8*t[0]*np.sqrt(t[3])))
m0,z0,z1,A=tab[-1]
sol,info,ier,msg=fsolve(lambda v:eqs(1e-13,v[1],v[0])[:2],[m0,z1],full_output=True,xtol=1e-11); assert ier==1
mc,zt=sol; A=eqs(1e-13,zt,mc)[2]
print(f"threshold of contact: m/h={mc:.6f}, top z={zt:.5f}, A_0={A:.5f}, H_S(0) sqrt(A_0) = {8*mc*np.sqrt(A):.4f}  (Prop 4.4 speaks only about values < 3 sqrt(1e-9) = {3*np.sqrt(1e-9):.2e})")
assert 8*mc*np.sqrt(A)>3e-4
print("CONSISTENT with Proposition 4.4")
