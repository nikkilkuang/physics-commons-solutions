import sys; sys.path.insert(0,'reviews/scripts_pie')
import lib_as as A, numpy as np, cmath, math
from lib_pie import *
from t07_track import newton,F,fl
# first correction coefficient in T_-: from exact f via sin(pi s) f at Im s large negative? use s on arg=+pi/4.. : for Im s>0  sin(pi s)f = e^{-i pi s}T_-/(2i)(1+exp small)
ctx.prec=4000; pie=(arb.pi()*arb(1).exp()).sqrt(); I=acb(0,1)
for R in (100,1000,10000):
    s=acb(arb(R),arb(60)); T=(acb.pi()*s).sin()*f_fun(s)*2*I*(I*acb.pi()*s).exp(); q=T/(pie*s*(2*I*s.sqrt()).exp())-1
    print("  sqrt(s)*(T_-/lead-1) at |s|~",R,":",fl(q*s.sqrt()))
A.c1=complex(fl(q*s.sqrt()))
for which in ('I','II'):
    for k0,x in ((200,0.3+0.2j),(200,0.93+0.01j)):
        g=[complex(a,b) for a in np.linspace(-0.8,0.6,9) for b in np.linspace(-1.5,1.5,9)]
        s,fp,e=A.newton_s(which,np.array(g),k0,x); ok=(e<1e-9)&(np.abs(s)<1.6); 
        seen=[]
        for z,d in zip(s[ok],fp[ok]):
            if all(abs(z-q[0])>1e-6 for q in seen): seen.append((z,d))
        ctx.prec=900
        for z,d in seen:
            z2,d2,okk=newton(F(which),C(complex(z)),C(complex(k0+x)))
            print(f" M_{which} t={k0+x}: reduced s={z:.6f} f'={d:.5f} | definition s={fl(z2):.6f} f'={fl(d2):.5f}  ds={abs(fl(z2)-z):.1e} df'={abs(fl(d2)-d):.1e}")
