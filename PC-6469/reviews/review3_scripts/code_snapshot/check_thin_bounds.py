#!/usr/bin/env python3
"""Checks of the analytic thin-ring inequalities in solution.md, Sec. 4."""
import sympy as sp, numpy as np
from gg_entropy import seed1_b0, sstar
ok=True
def test(name,c):
    global ok; ok&=bool(c); print(('PASS ' if c else 'FAIL ')+name)
u=sp.symbols('u',positive=True)
# h/(3 sqrt(1+R^2)) = 1+u-(1/3)sqrt(u(1+3u)(2+3u)/(1+u)), u=R^2.  >= 0.92 and <= 1
c=sp.Rational(92,100); s=1-c
P=sp.expand(9*(1+u)*(1+u-c)**2-u*(1+3*u)*(2+3*u)); A,B,C=[P.coeff(u,k) for k in (2,1,0)]
test('h >= 2.76 sqrt(1+R^2): quadratic %s with negative discriminant'%P,P.coeff(u,3)==0 and A>0 and B**2-4*A*C<0)
test('h <= 3 sqrt(1+R^2): difference is 2u',sp.expand(u*(1+3*u)*(2+3*u)-9*u**2*(1+u))==2*u)
test('J1>=Jhat(delta) for eps<=1/3: 2+17u/9+17u^2/9 > 0',sp.simplify((1+3*u)*(2+3*u)-sp.Rational(64,9)*u*(1+u)-(2+sp.Rational(17,9)*u+sp.Rational(17,9)*u**2))==0)
# closed-form bound on (S_ring/S_GG)^2, chi=0
b1,b2=16/(9*float(c)**3),16/(3*float(c)**2); print('   bound: ratio^2 <= %.4f eps/(1+R^2) + %.4f eps^2 R^2/(1+R^2); at eps=1/3: max %.4f'%(b1,b2,max(b1/3,b2/9)))
chi=np.linspace(0,1,100001); fac=((1+np.sqrt(1-chi**2))/2)**2
# |J2|/delta0 = 2 mu chi sqrt(2+3R^2)/h <= 2 mu chi sqrt3/2.76 , mu<=eps/2
sup=max((fac/(1-e*np.sqrt(3)/2.76*chi)**3).max() for e in (1/3,)); print('   S^2-spin factor sup over chi at eps=1/3: %.4f -> ratio^2 <= %.4f'%(sup,sup*max(b1/3,b2/9)))
test('ratio^2<1 for eps<=1/3 and all chi',sup*max(b1/3,b2/9)<1)
# direct evaluation on a grid: exact leading-order formulas against the exact S*_Kerr
R=np.logspace(-3,3,121)[:,None,None]; eps=np.array([1e-3,1e-2,.03,.1,.2,1/3])[None,:,None]; ch=np.array([0,.3,.55,.8,1.])[None,None,:]
mu=eps*R/np.sqrt(1+R*R)/2; M=3*np.pi*mu*R*(1+R*R)**1.5*np.ones_like(ch); J1=np.pi*mu*R*R*np.sqrt((1+3*R*R)*(2+3*R*R))*np.ones_like(ch)
J2=2*np.pi*R*mu**2*ch*np.sqrt(2+3*R*R); S=4*np.pi**2*mu**2*R*np.sqrt(2+3*R*R)*(1+np.sqrt(1-ch**2))
# M-J1 without cancellation: M^2-J1^2 = pi^2 mu^2 R^2 (9+25R^2... ) -> use the exact polynomial
v=R*R; num=9*(1+v)**3-v*(1+3*v)*(2+3*v); d1=np.pi*mu*R*num/(3*(1+v)**1.5+R*np.sqrt((1+3*v)*(2+3*v)))
E=J1+J2+(d1-J2); st=np.stack([sstar(E[:,i,k],J1[:,i,k],J2[:,i,k]) for i in range(6) for k in range(5)],-1).reshape(121,6,5)
rat=S/st
for i,e in enumerate(eps.ravel()): 
    j=np.unravel_index(np.nanargmax(rat[:,i]),rat[:,i].shape); print('   eps=%.4f: max S_ring/S* = %.4f at R=%.3g chi=%.2f'%(e,rat[:,i][j],R.ravel()[j[0]],ch.ravel()[j[1]]))
test('grid: S_ring<S* everywhere',np.nanmax(rat)<1 and np.isfinite(rat).all())
# amplification factor of relative errors in delta (Sec. 4.3)
Rv=np.logspace(-4,4,4001); O=np.sqrt((1+Rv**2)*(1+3*Rv**2)/(Rv**2*(2+3*Rv**2))); K=np.sqrt((1+Rv**2)/(2+3*Rv**2)); D=Rv*np.sqrt(1+Rv**2)
Om1=((1+2*Rv**2)/(Rv**2*(2+3*Rv**2)))/(O+1)          # Omega-1 without cancellation
lu=(1-Om1*Rv**2)/K; lz=np.sqrt(np.maximum(lu**2-1,0)); ut=1/K; zt=O*Rv**2/(D*K); a1,a2=lu*ut,lz*zt/2
test('delta = 2 pi mu D (l_u u^t - l_z z^t/2)',np.allclose(2*D*(a1-a2),Rv*(9*(1+Rv**2)**3-Rv**2*(1+3*Rv**2)*(2+3*Rv**2))/(3*(1+Rv**2)**1.5+Rv*np.sqrt((1+3*Rv**2)*(2+3*Rv**2))),rtol=1e-6))
print('   amplification factor (|rho part|+|P part|)/delta: min %.4f max %.4f'%(((a1+a2)/(a1-a2)).min(),((a1+a2)/(a1-a2)).max()))
print('ALL PASSED' if ok else 'SOME CHECK FAILED')
