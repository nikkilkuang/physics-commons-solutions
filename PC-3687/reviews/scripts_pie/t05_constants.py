"""Constants of Step 4a,4b and actual size of p at finite T."""
import sys; sys.path.insert(0,'reviews/scripts_pie')
from lib_pie import *
import math, numpy as np
from scipy.optimize import minimize_scalar
k=3*0.01/(math.pi*0.25); rt=math.sqrt(math.pi*math.e)
print("3delta/(pi eps) sqrt(pi e) cosh(pi/4) =",k*rt*math.cosh(math.pi/4))
print("3delta/(pi eps) sqrt(pi e) cosh(pi/2) 2^{-1/8} =",k*rt*math.cosh(math.pi/2)*2**(-1/8), " vs 3/8")
# sup of 2^{Re s}/|s+1/2| on |s+1/2|>=3/8, Re s<=1/2
xs=np.linspace(-3,0.5,700001); d=np.maximum(0.375,np.abs(xs+0.5)); v=2**xs/d; print("sup 2^{Re s}/|s+1/2| =",v.max()," at Re s=",xs[v.argmax()])
print("0.148*2.45 =",0.148*2.45)
ctx.prec=400
def p(s,t):
    S=C(s);T=C(t)
    K=f_fun(S)+f_fun(T)-fmhalf()
    return (3*DEL/(acb.pi()*EPS))*acb(2)**S*(acb.pi()*T).sin()*K/((S+fmpq(1,2))*(T+fmpq(1,2)))
print("\n finite T: sup over t in [T,T+1]+i[-1/4,1/4] of |s+1/2| 2^{-Re s}|p| on |s+1/2|=3/8 ; and sup|p| on that circle and on Re s=1/2; 4b: sup over |Im t|<=1/2 of |(s+1/2)p|")
for T in (1,2,3,5,8,12,20,50,100,200,500,2000,10000,100000):
    m1=m2=m3=0
    ctx.prec=400 if T<500 else (1500 if T<20000 else 4000)
    S=[complex(-0.5+0.375*math.cos(a),0.375*math.sin(a)) for a in np.linspace(0,2*math.pi,25)]
    fs=[f_fun(z) for z in S]; fh=f_fun(complex(0.5,0))
    for x in np.linspace(0,1,13):
        for it in (0,0.125,0.25):
            t=C(complex(T+x,it)); ft=f_fun(t); sn=(acb.pi()*t).sin()
            for z,fz in zip(S,fs):
                q=float((abs((3*DEL/(acb.pi()*EPS))*sn*(fz+ft-fmhalf())/(t+fmpq(1,2)))).mid())
                m1=max(m1,q); m2=max(m2,q*2**z.real/0.375)
        for it in (0.25,0.5):
            t=C(complex(T+x,it)); ft=f_fun(t); sn=(acb.pi()*t).sin()
            for z,fz in zip(S,fs):
                q=float((abs((3*DEL/(acb.pi()*EPS))*sn*(fz+ft-fmhalf())/(t+fmpq(1,2)))).mid())
                m3=max(m3,q*2**z.real)
    print(f" T={T:7d}: {m1:.4f}  sup|p|={m2:.4f}   4b: {m3:.4f}")
