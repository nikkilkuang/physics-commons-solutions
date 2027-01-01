"""c4: attempt to build a counterexample to Theorem 4.1(ii): how fast can an outer-minimizing T that touches S at one point leave the collar?
Worst case in the class: S flat, collar metric dd^2 + f(d)^2 (dR^2 + R^2 dtheta^2), f'' = (Lam/2) f, f(0)=1, f'(0)=h/2:
sectional curvatures -Lam/2 (radial), so Ric(d_d,d_d) = -Lam, H_d = 2f'/f as large as the curvature bound permits, H_S = h (h = 2 r^2 in units r^3).
T must have H_T >= 0 (outer-minimizing), so the fastest escape is the rotational MINIMAL surface through (0,delta) with horizontal tangent plane.
We integrate the exact minimal surface ODE and record the radius R_exit where T reaches the height 1/sqrt(Lam), and the area of T inside the collar.
Theorem 4.1(ii) needs: area -> infinity when delta -> 0 AND h -> 0 for fixed Lam.
"""
import numpy as np, sys
from scipy.integrate import solve_ivp
ok=True
def run(Lam,delta,h):
    k=np.sqrt(Lam/2); f=lambda d: np.cosh(k*d)+h/(2*k)*np.sinh(k*d); fp=lambda d: k*np.sinh(k*d)+h/2*np.cosh(k*d)
    top=1/np.sqrt(Lam)
    # unknowns along arc length s: R, d, angle th (tangent = cos th * unit(d_R)/f + sin th d_d), area
    def rhs(s,y):
        R,d,th,A=y; F,Fp=f(d),fp(d); c,sn=np.cos(th),np.sin(th)
        # geodesic curvature of the profile in f^2 dR^2 + dd^2 plus rotation term = 0  (minimal surface)
        kap = Fp/F*c + (Fp/F*c - (sn/(F*R) if R>1e-9 else 0.0))       # th' from H=0 ; derivation in the docstring below
        if R<=1e-9: kap=Fp/F                                       # regular axis: th' = th/R -> 2 th' = 2F'/F
        return [c/F,sn,kap,2*np.pi*F*R]
    ev=lambda s,y: y[1]-top
    ev.terminal=True
    # start with the regular expansion d = delta + (H_d/4) R^2
    R0=1e-3/np.sqrt(Lam); H0=2*fp(delta)/f(delta)
    y0=[R0,delta+H0*R0**2/4,H0*R0/2,np.pi*R0**2]
    sol=solve_ivp(rhs,[0,1e4/np.sqrt(Lam)],y0,events=ev,rtol=1e-9,atol=1e-15,max_step=0.2/np.sqrt(Lam))
    assert sol.t_events[0].size, 'did not exit'
    y=sol.y_events[0][0]; return y[0],y[3]
# --- independent check of the ODE: H of the surface computed from formula (M) of c1 for the graph d = u(R)
def H_from_M(Lam,h,u,u1,u2,R):
    k=np.sqrt(Lam/2); F=np.cosh(k*u)+h/(2*k)*np.sinh(k*u); Fp=k*np.sinh(k*u)+h/2*np.cosh(k*u)
    lap=(u2+u1/R)/F**2; W2=1+u1**2/F**2; Hd=2*Fp/F; Av=Fp*F*(u1/F**2)**2; Hs=(u2)*(u1/F**2)**2   # F indep. of R: Gamma^R_RR = 0
    return -lap+Hd+(Av+Hs)/W2
def rhs_graph(Lam,h,R,y):
    u,u1=y; lo,hi=-1e6,1e6
    a0=H_from_M(Lam,h,u,u1,0.0,R); a1=H_from_M(Lam,h,u,u1,1.0,R); return [u1,-a0/(a1-a0)]
Lam,delta,h=1.0,1e-3,0.0; k=np.sqrt(Lam/2); R0=1e-3; H0=2*k*np.tanh(k*delta)
evg=lambda R,y:y[0]-0.5
evg.terminal=True
s=solve_ivp(lambda R,y: rhs_graph(Lam,h,R,y),[R0,20],[delta+H0*R0**2/4,H0*R0/2],events=evg,rtol=1e-10,atol=1e-14)
Rg=s.t_events[0][0]
def Rat(level):
    f=lambda d: np.cosh(k*d); fp=lambda d: k*np.sinh(k*d)
    def rhs(s_,y):
        R,d,th,A=y; c,sn=np.cos(th),np.sin(th); return [c/f(d),sn,2*fp(d)/f(d)*c-sn/(f(d)*R),0]
    e=lambda s_,y:y[1]-level; e.terminal=True
    q=solve_ivp(rhs,[0,100],[R0,delta+H0*R0**2/4,H0*R0/2,0],events=e,rtol=1e-11,atol=1e-16); return q.y_events[0][0][0]
Ra=Rat(0.5); print(f'consistency of the two ODE formulations: R(d=0.5) = {Ra:.9f} (arc length) vs {Rg:.9f} (graph, formula (M))'); ok&=abs(Ra-Rg)<1e-6
print('\n A. Lam fixed = 1, H_S = 0, contact gap delta -> 0'); print('   delta      R_exit      area in collar    area/(pi log^2(1/delta))')
prev=0
for e in (1,2,4,6,8,10,12):
    R,A=run(1.0,10.0**-e,0.0); print(f'   1e-{e:<3d}  {R:9.3f}  {A:14.3f}      {A/(np.pi*(np.log(10)*e)**2):.3f}'); ok&=(A>prev); prev=A
print('\n B. delta = 0 (true contact), H_S = 2 r^2, Lam = 1'); print('   r          R_exit      area in collar    area/(4 pi log^2(1/r))'); prev=0
for e in (1,2,3,4,5,6):
    r=10.0**-e; R,A=run(1.0,0.0,2*r*r); print(f'   1e-{e:<3d}  {R:9.3f}  {A:14.3f}      {A/(4*np.pi*(np.log(10)*e)**2):.3f}'); ok&=(A>prev); prev=A
print('\n C. r = 1e-4 fixed, Lam -> infinity: area*Lam is (almost) scale invariant'); 
for Lam in (1,1e2,1e4,1e6):
    R,A=run(Lam,0.0,2e-8); print(f'   Lam={Lam:9.0f}  R_exit={R:9.5f}  area={A:12.6f}  area*Lam={A*Lam:9.2f}')
print('\nReading: for fixed Lam the escaping surface has area ~ (4 pi/Lam) log^2(1/r) -> infinity, so |T cap (inside of Gamma)| <= C_eps is violated for small r.')
print('Only Lam = Lam(r) >= c log^2(1/r)/C_eps would let T escape with bounded area: exactly the regime that the theorem does not claim.')
print('ALL PASS' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
