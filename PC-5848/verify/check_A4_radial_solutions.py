#!/usr/bin/env python3
"""Check A4: flat spin-2 radial equation (T)_l :  psi_tt - psi_rr - (6/r) psi_r + (4/r) psi_t + (l-2)(l+3)/r^2 psi = 0.
 (a) symbolic: r^-1 (d_t+d_r)[ r^4 (d_t-d_r)(r psi) ] / r^4 form equals (T)_l  (derivation from flat Bianchi (1),(5));
 (b) Psi_{l,z} = r^(l-2) (t+r)^(-l-z) 2F1(l-1,l+z;2l+2;2r/(t+r)) solves (T)_l (60-digit arithmetic, several l and complex z);
 (c) r^(2+z) Psi_{l,z} -> 2^(-l-z) Gamma(2l+2)Gamma(3-z)/(Gamma(l+3)Gamma(l+2-z)) at the light cone,
     hence  amplitude K at r=0 = kappa_l(z) * Q,  kappa_l(z) = 2^(l+z) Gamma(l+3)Gamma(l+2-z)/(Gamma(2l+2)Gamma(3-z)),
     kappa_2(z) = 2^(2+z)(3-z)/5 = (32/5)(3-z)2^(z-3);
 (d) independent ODE integration (Taylor/ODE solver from s=r/t small to s->1) confirms kappa_l(z)."""
import sympy as sp, mpmath as mp, sys
ok=True
t,r=sp.symbols('t r',positive=True); l=sp.symbols('l'); psi=sp.Function('psi')(t,r)
D=lambda f: sp.diff(f,t)+sp.diff(f,r); De=lambda f: sp.diff(f,t)-sp.diff(f,r)
lhs=(D(r**4*De(r*psi))+(l+2)*(l-1)*r**3*psi)/r**5
T=sp.diff(psi,t,2)-sp.diff(psi,r,2)-6/r*sp.diff(psi,r)+4/r*sp.diff(psi,t)+(l-2)*(l+3)/r**2*psi
res=sp.simplify(sp.expand(lhs-T)); ok&=(res==0); print("(a) residual:",res)
mp.mp.dps=60
def Psi(l,z,t,r): return r**(l-2)*(t+r)**(-l-z)*mp.hyp2f1(l-1,l+z,2*l+2,2*r/(t+r))
def kappa(l,z): return mp.mpf(2)**(l+z)*mp.gamma(l+3)*mp.gamma(l+2-z)/(mp.gamma(2*l+2)*mp.gamma(3-z))
t0,r0=mp.mpf(17)/5,mp.mpf(13)/7
for (l_,z) in [(2,mp.mpf(1)),(2,mp.mpf('1.5')),(2,mp.mpf(2)),(2,mp.mpf('2.7')),(3,mp.mpf('1.3')),(4,mp.mpf(1)),(5,mp.mpc('1.4','0.8')),(7,mp.mpc('2.2','-3'))]:
    f=lambda a,b: Psi(l_,z,a,b)
    d=lambda n: mp.diff(f,(t0,r0),n)
    e=d((2,0))-d((0,2))-6/r0*d((0,1))+4/r0*d((1,0))+(l_-2)*(l_+3)/r0**2*f(t0,r0)
    lim=Psi(l_,z,1+mp.mpf(10)**(-40),mp.mpf(1))           # r=1, t->1+
    val=1/kappa(l_,z)
    # (d) ODE in s=r/t for psi=t^(-2-z) s^(l-2) G(s): integrate G with mp.odefun from small s
    good=abs(e)<mp.mpf(10)**-20*abs(d((2,0))) and abs(lim/val-1)<mp.mpf(10)**-8
    ok&=bool(good); print("(b,c) l=%d z=%s: ODE residual %s, light-cone value %s, 1/kappa %s %s"%(l_,mp.nstr(z,4),mp.nstr(abs(e),2),mp.nstr(lim,12),mp.nstr(val,12),"OK" if good else "FAIL"))
print("kappa_2(z) closed form:",[mp.nstr(kappa(2,mp.mpf(z))-mp.mpf(2)**(2+z)*(3-z)/5,3) for z in (1,1.5,2,2.5)])
# (d) independent double precision ODE solve
import numpy as np
from scipy.integrate import solve_ivp
def kappa_ode(l,z,s1=0.999):
    # psi = t^(-2-z) w(s):  psi_t = -t^(-3-z)[(2+z)w + s w'],  psi_tt = t^(-4-z)[ (2+z)(3+z) w + 2(3+z) s w' + s^2 w'' ]
    # (s^2-1) w'' + [2(3+z)s - 6/s - 4] w' + [(2+z)(3+z) - 4(2+z)/s + (l-2)(l+3)/s^2] w = 0
    def rhs(s,y):
        w,wp=y; return [wp, -((2*(3+z)*s-6/s-4)*wp+((2+z)*(3+z)-4*(2+z)/s+(l-2)*(l+3)/s**2)*w)/(s*s-1)]
    s0=1e-3
    # Frobenius start: w = s^(l-2)(1+c1 s): coefficient from indicial recursion
    c1=-( -4*(l-2) -4*(2+z) )/( -((l-1)*(l-2)) -6*(l-1) + (l-2)*(l+3) )
    y0=[s0**(l-2)*(1+c1*s0),(l-2)*s0**(l-3)*(1+c1*s0)+s0**(l-2)*c1] if l>2 else [1+c1*s0,c1]
    sol=solve_ivp(rhs,[s0,s1],y0,method='DOP853',rtol=1e-11,atol=1e-14)
    return sol.y[0,-1]
for (l_,z) in [(2,1.0),(2,1.5),(3,1.3),(4,1.0)]:
    a=kappa_ode(l_,z); b=float(Psi(l_,mp.mpf(z),mp.mpf(1),mp.mpf('0.999')))
    good=abs(a/b-1)<2e-4; ok&=good; print("(d) l=%d z=%.2f: ODE integration to s=0.999: %.8f, hypergeometric %.8f %s"%(l_,z,a,b,"OK" if good else "FAIL"))
print("ALL OK" if ok else "FAIL"); sys.exit(0 if ok else 1)
