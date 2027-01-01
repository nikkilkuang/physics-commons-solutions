"""Closing surface of Section 3.4 (units of eps), with the smooth transition at the waist:
 r=1 for z>=-4.7;  r''=eta(z)(1+r'^2)/r for z<=-4.7, eta smooth from 0 (z=-4.7) to 1 (z=-5.3), until r=10;
 then the circular arc tangent to the curve whose centre lies at distance a1 (=its radius) from the axis; then a flat top.
Checks: H_O=-(1-eta)/(r sqrt(1+r'^2)) <= 0 before the arc; H_O<=-c where <x,n_O> <= 0.05; ratio (3.8) <= 3/4 on the arc; <x,n_O> >0 elsewhere;
rays from p=(0,0,zc) through the arc: slope, and distance from the cavity; int of q0; star-shapedness."""
import numpy as np
from scipy.integrate import solve_ivp
def eta(z):
    x=(-4.7-z)/0.6
    if x<=1e-3: return 0.0
    if x>=1-1e-3: return 1.0
    a=np.exp(-1/x); b=np.exp(-1/(1-x)); return a/(a+b)
# integrate downwards: use s=-z
f=lambda s,y:[y[1], eta(-s)*(1+y[1]**2)/y[0]]
ev=lambda s,y: y[0]-10; ev.terminal=True
sol=solve_ivp(f,[4.7,12],[1.0,0.0],rtol=1e-11,atol=1e-12,events=ev,dense_output=True,max_step=0.01)
s1=sol.t_events[0][0]; r1,d1=sol.y_events[0][0]; z1=-s1
print("reaches r=10 at z1=",z1," slope |dr/dz|=",d1,"  neck of the lower catenoid c=",r1/np.sqrt(1+d1**2))
s=np.linspace(4.7,s1,40001); r,dr=sol.sol(s); q=np.sqrt(1+dr**2); et=np.array([eta(-t) for t in s])
HO=-(1-et)/(r*q)
# P is inside (r<curve); n_O points away from O, i.e. towards the axis/downwards: n_O=(-1,-|dr/dz|)/q in (r,z)   (curve r(s), z=-s)
xn=(-r+s*dr)/q
print("max H_O before the arc:",HO.max(),";  max H_O where <x,n_O> <= 0.05:",HO[xn<=0.05].max(),"; min <x,n_O> on the exact catenoid part:",xn[et>=1].min())
S0=-1/np.sqrt(1+d1**2)                         # sine of the angle of the tangent with the horizontal at the start of the arc (goes down)
a1=r1/(1+S0); zc=z1+a1*np.sqrt(1-S0**2)        # centre (a1,zc)
print("S0=",S0," a1=",a1," zc=",zc)
tau=np.linspace(np.arcsin(S0),np.pi,200001); S=np.sin(tau); R=a1*(1+S); Z=zc-a1*np.cos(tau)
H=1/a1+S/R; no=np.array([S,-np.cos(tau)]); x=np.array([R,Z]); xp=np.array([R,Z-zc])
ratio=H*(xp**2).sum(0)/(4*(no*xp).sum(0)); print("ratio on the arc: max",ratio.max(),"  formula max diff",abs(ratio-(1+2*S)/(2*(1+S))).max())
print("min <x,n_O> on the arc and the top:",(no*x).sum(0).min(), zc+a1)
sl=(zc-Z)/R; m=sl.max(); print("steepest downward slope m=",m,": on a ray at height z<0: r=(|z|+zc)/m =",1/m,"|z| +",zc/m)
t=np.linspace(0,60,601); need=np.maximum(1.0,t/10)+0.1; print("min of r_ray - (rho_1+..) over |z|<=60:",((t+zc)/m-need)[t>=0].min())
print("int q0 dA =",np.trapezoid(H/4*2*np.pi*R*a1,tau),"(units of eps)")
