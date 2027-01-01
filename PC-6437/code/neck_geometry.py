"""Neck profile of Section 3.1, in units of eps: rho1 = mollification (radius 1, kernel with supremum <= 1) of max(1,|z|/10).
Checks: rho1 = 1 for |z| <= 9; rho1 = |z|/10 for |z| >= 11; 1 <= rho1 <= 1.2 and rho1'' <= 0.1 for 9 <= |z| <= 11;
rho1*rho1'' < 1 + rho1'^2, i.e. the mean curvature rho''/(1+rho'^2)^(3/2) - 1/(rho sqrt(1+rho'^2)) with respect to the normal towards the axis is < 0.
Also the exact identity behind (3.8). (The closing surface of Section 3.4 is in neck_profile.py.)"""
import numpy as np, sympy as sp
from scipy.integrate import quad
bump=lambda x: np.exp(-1/(1-x*x)) if abs(x)<1 else 0.0
c=quad(bump,-1,1)[0]; print("supremum of the kernel:",bump(0)/c)
base=lambda x: max(1.0,abs(x)/10)
def rho(x): return quad(lambda y: base(x-y)*bump(y)/c,-1,1,limit=200,points=[np.clip(x-10,-1,1)])[0]
def drho(x): return quad(lambda y: (0.1 if x-y>10 else 0)*bump(y)/c,-1,1,limit=200,points=[np.clip(x-10,-1,1)])[0]
ddrho=lambda x: 0.1*bump(x-10)/c
print("rho1(9)-1 =",rho(9.0)-1,"  rho1(11)-1.1 =",rho(11.0)-1.1,"  rho1(12)-1.2 =",rho(12.0)-1.2)
xs=np.linspace(9,11,201); R=np.array([rho(x) for x in xs]); D2=np.array([ddrho(x) for x in xs]); D1=np.array([drho(x) for x in xs])
print("range of rho1 on [9,11]:",R.min(),R.max(),"  max rho1'' =",D2.max(),"  max rho1*rho1''/(1+rho1'^2) =",(R*D2/(1+D1**2)).max()," (<1 needed)")
b,a1=sp.symbols('beta a1',positive=True)
r=a1*(1+b); H=1/a1+b/r; d2=r**2+a1**2*(1-b**2); sup=r*b+a1*(1-b**2)
print("ratio (3.8) - (1+2 beta)/(2(1+beta)) =",sp.simplify(H*d2/(4*sup)-(1+2*b)/(2*(1+b))))
