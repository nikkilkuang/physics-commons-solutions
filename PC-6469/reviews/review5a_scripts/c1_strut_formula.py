"""Independent derivation of (4.1a): (a) Carter equation T^{ab}K_ab^r = boundary force of a tense disk, (b) effective action.
Everything re-derived here, nothing imported from the author's code."""
import sympy as sp
R,mu,Om,tau,kap,O2,De=sp.symbols('R mu Omega tau kappa Omega2 Delta',positive=True)
# global AdS5, plane theta=pi/2: ds^2=-(1+r^2)dt^2+dr^2/(1+r^2)+r^2 dpsi^2
r=sp.Symbol('r',positive=True); f=1+r**2
Gr_tt=sp.Rational(1,2)*f*sp.diff(f,r)          # Gamma^r_tt = -1/2 g^rr d_r g_tt
Gr_pp=-sp.Rational(1,2)*f*sp.diff(r**2,r)
K2=1+(1-Om**2)*R**2
ut=1/sp.sqrt(K2); up=Om/sp.sqrt(K2)
rho=mu; P=-mu/2
htt=-1/(1+R**2); hpp=1/R**2
Ttt=(rho+P)*ut**2+P*htt; Tpp=(rho+P)*up**2+P*hpp
acc=(Ttt*Gr_tt+Tpp*Gr_pp).subs(r,R)            # coordinate component of T^ab nabla_a t_b^r
# disk (2+1 dim. worldvolume) of tension tau inside the ring pulls inwards with force tau per unit proper length and proper time:
# r-component of the unit outward normal is sqrt(1+R^2)
eq_carter=acc+tau*sp.sqrt(1+R**2)
# local Kerr string: mass/length in the local rest frame, with local kappa/|K|, Omega2/|K|
rhoh=sp.sqrt(kap**2+O2**2)
muK=sp.sqrt(K2)/(2*(kap+rhoh))
# conical defect: period 2 pi exp(-L/2) -> deficit 2pi(1-e^{-L/2}) = 8 pi G tau ; Delta=e^{-L/2}-1
tauD=-De/4
sol=sp.solve(eq_carter.subs(mu,muK).subs(tau,tauD),De)[0]
Lam=sp.simplify(sp.Rational(1,2)*(kap+rhoh)*sol)
rhs=sp.diff(R*sp.sqrt(1+R**2)*sp.sqrt(K2),R)/(2*R)
print('(a) Carter equation minus (4.1a):',sp.simplify(Lam-rhs))
# (b) effective action
F=2*sp.pi*R*sp.sqrt(1+R**2)*muK/2 + tauD*sp.pi*R**2
sol2=sp.solve(sp.diff(F,R),De)[0]
print('(b) effective action minus (4.1a):',sp.simplify(sp.Rational(1,2)*(kap+rhoh)*sol2-rhs))
# disk free energy: tau * int sqrt(-h) = tau*2pi int r dr (sqrt(1+r^2)*r/sqrt(1+r^2))
print('disk volume: ',sp.integrate(2*sp.pi*r,(r,0,R)))
# Kerr string relation
m,a=sp.symbols('m a',positive=True); rp=m+sp.sqrt(m**2-a**2)
k4=sp.sqrt(m**2-a**2)/(2*m*rp); w4=a/(2*m*rp)
import random
for _ in range(3):
    mv=random.uniform(1,3); av=random.uniform(0,.99)*mv
    k=float(k4.subs({m:mv,a:av})); w=float(w4.subs({m:mv,a:av})); print('   Kerr: m - 1/(2(k+sqrt(k^2+w^2))) =',mv-1/(2*(k+(k*k+w*w)**.5)))
import numpy as np
from scipy.optimize import minimize_scalar
g=sp.lambdify((R,Om),rhs,'numpy')
for o in (1.,0.99,0.98,.97,.96,.955,.9,.7,.5,0.):
    if o==1: print('Omega1=1: inf over R (R=1e4): %.8f'%g(1e4,1.)); continue
    s=minimize_scalar(lambda x:g(np.exp(x),o),bounds=(-5,8),method='bounded',options=dict(xatol=1e-10)); print('Omega1=%.3f: Lambda_min=%.4f at R=%.3f'%(o,s.fun,np.exp(s.x)))
# is there really a minimum over R, and what happens for R->infinity at Omega1<1?
for o in (.99,.955,.9): print('Omega1=%.3f: Lambda at R=1,3,10,30,100:'%o,[round(float(g(x,o)),3) for x in (1,3,10,30,100)])
