"""(d): continue zeros around circles |t+1/2|=r and determine the length of the cycle containing f_0.
   All lowest zeros are followed at once with the non-Hermitian pencil?  No: pencil needs Re t>-1/2.
   So follow single zeros of N_I with Newton (Arb), start f_0(-1/2+r)."""
import numpy as np, cmath, math, time, sys
from mylib import *
t0=time.time(); setprec(100)
H=acb(2)**(-28)
def nN(s,t):
    v=NI_lib(s,t)
    if (complex(s)+complex(t)).real>2: v=v*norm_factor(s,t)
    return v
def mid(z): return acb(z.real.mid(),z.imag.mid())
def newton(s,t,it=14,tol=1e-12):
    s=acb(s);t=acb(t)
    for _ in range(it):
        a=nN(s+H,t);b=nN(s-H,t);m=nN(s,t);d=(a-b)/(2*H);ds=mid(m/d);x=float(abs(ds).mid())
        if x>0.4: ds=ds*(0.4/x)
        s=mid(s-ds)
        if x<tol: return complex(s),complex(d)
    return None
def turn(s,r,sgn=1,n=48):
    """one turn; predictor (secant) + Newton, step halving when the correction is large"""
    th=0.0; dth=2*math.pi/n; z=s; vel=None
    while th<2*math.pi-1e-12:
        h=min(dth,2*math.pi-th)
        while True:
            t1=-0.5+r*cmath.exp(1j*sgn*(th+h)); th2=-0.5+r*cmath.exp(1j*sgn*(th+h/2))
            pred=z if vel is None else z+vel*h
            predh=z if vel is None else z+vel*h/2
            a=newton(predh,th2); 
            b=newton(2*a[0]-z,t1) if a else None
            c=newton(pred,t1)
            if b and c and abs(b[0]-c[0])<1e-9 and abs(c[0]-pred)<0.004 and abs(a[0]-predh)<0.004: break
            h/=2
            if h<1e-9: raise RuntimeError("step %g"%th)
        vel=(b[0]-a[0])/(h/2); z=b[0]; th+=h
        dth=min(2*math.pi/n,h*1.5)
    return z
def f0(r):
    f=lambda x: float(nN(acb(x),acb(-0.5+r)).real.mid())
    a=-0.5-1/r-3.0; b=-0.5-1/r
    fa=f(a)
    for _ in range(50):
        m=0.5*(a+b);fm=f(m)
        if fa*fm<=0:b=m
        else:a=m;fa=fm
    return 0.5*(a+b)
import sys
for r in [float(x) for x in sys.argv[1:]]:
    z0=f0(r); z=z0; seq=[z0]
    for j in range(1,30):
        z=turn(z,r); seq.append(z.real)
        if abs(z-z0)<1e-6: break
    print("r=%.4f: f_0=%.5f ; after 1,2,... turns: %s ; returns after %s turns ; time %.0f"%(r,z0,np.round(seq[1:],3),j if abs(z-z0)<1e-6 else ">%d"%j,time.time()-t0),flush=True)
