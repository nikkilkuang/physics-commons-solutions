# floating point (raw vector field, raw orbit): how small do the margins of (I),(A) really become?  An upper bound for every provable margin.
# F-margin = min(F_W,F_g)/(8p^2) minus the gluing cost for 0.3<=|u|/k<=0.6, F_g/(8p^2) for |u|/k<0.3 ; G-margin the same with 4G/k.   usage: min_margin.py [starts]
import sys, random, numpy as np
from raw import *
from orbit_raw import Orb
from check_outer import L1par
from scipy.optimize import minimize
def D_of(kap):
    a,b=mpf('1e-9'),1-mpf('1e-9'); c=1-mpf(kap)**3
    for _ in range(90):
        m=(a+b)/2
        if L1par(m)[0]<c: a=m
        else: b=m
    return (a+b)/2
def margins(o,P,s,t,chi):
    b=mpc(o.uB(s)/(o.k*o.P)); fw,gw,fg,gg,rx,db,rho=innerF(P,mpf(s),b,mpf(t),mpf(chi)); uh=P.p**3*b+t*exp(1j*mpf(chi)); a=abs(uh)
    if a<mpf('.3'): return float(fg),float(gg),float(a)
    m=mpf('1.5149')*abs(arg(1-P.p**3*b/uh))*abs(rx)*P.k; return float(min(fw,fg)-m/(8*P.p**2)),float(min(gw,gg)-4*m/P.k),float(a)
random.seed(8); n=int(sys.argv[1]) if len(sys.argv)>1 else 4; best=[(9,),(9,)]
for kap in (.003,.3,.6,.85,.97):
    GL=L1par(D_of(kap))[2]; pc=findroot(lambda p:1/(4*p*p)-4*p-GL,(mpf('.21'),mpf('.25'))); p=float(pc)*(1-1e-4); o=Orb(kap,p); P=Par(kap,p); out=[]
    for w in (0,1):
        def obj(v):
            s,t,chi=v
            if not(1e-3<=s<=1.5697 and 1e-3<=t<=.63): return 5
            m=margins(o,P,s,t,chi); return m[w] if m[2]<=.6 else 5
        r=min((minimize(obj,[random.uniform(.05,1.5),random.uniform(.05,.55),random.uniform(0,6.28)],method='Nelder-Mead',options={'maxfev':160,'xatol':1e-4,'fatol':1e-6}) for _ in range(n)),key=lambda r:r.fun)
        out.append((r.fun,)+tuple(r.x)); best[w]=min(best[w],(r.fun,kap,p)+tuple(r.x))
    print("kappa %.3f p %.5f (critical %.5f): F-margin %.4f at s=%.3f t=%.3f chi=%.3f ; G-margin %.4f at s=%.3f t=%.3f chi=%.3f"%((kap,p,float(pc))+out[0]+out[1]),flush=True)
print("smallest found: F %.4f at kappa=%.3f, G %.4f at kappa=%.3f"%(best[0][0],best[0][1],best[1][0],best[1][1]))
