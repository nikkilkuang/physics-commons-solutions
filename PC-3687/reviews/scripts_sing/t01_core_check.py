"""cross-check the evaluators: series (2.1) vs 2F1 form vs direct quadrature of the defining integrals (mpmath)"""
import random, time
from core import *
import mpmath as mp
random.seed(5)
ctx.prec=600
t0=time.time()
worst=0
for i in range(25):
    s=acb(random.uniform(-12,25),random.uniform(-6,6)); t=acb(random.uniform(-3,3),random.uniform(-3,3))
    a=N1_series(s,t); b=N1(s,t)
    d=abs(a-b)/abs(b); worst=max(worst,float(d.mid())+float(d.rad()))
print("max rel diff series(2.1) vs 2F1 closed form:",worst,"time",time.time()-t0)
mp.mp.dps=30
def Jq(s,t): return mp.quad(lambda z: z**(-s)*(1-z)**(-t)/((1+z)*(2-z)),[0,0.1,0.5,0.9,1])
def fq(s): return mp.quad(lambda z: z**(-s)*(1-z)**(-mp.mpf(7)/2)*mp.exp(-z/(1-z)),[0,0.05,0.2,0.5,0.8,0.95,1])
for (s,t) in [(mp.mpc(0.2,0.7),mp.mpc(-0.6,0.3)),(mp.mpc(-3.3,1.0),mp.mpc(0.4,-0.9))]:
    V=mp.gamma(1-s)*mp.gamma(1-t)/mp.gamma(1-s-t)
    MI=V-Jq(s,t)/4
    b=M1(acb(float(s.real),float(s.imag)),acb(float(t.real),float(t.imag)))
    print("M_I quad",mp.nstr(MI,15)," closed",c(b))
    MII=(s+0.5)*(t+0.5)*MI+(fq(s)+fq(t)-fq(-0.5))/100
    b=M2(acb(float(s.real),float(s.imag)),acb(float(t.real),float(t.imag)))
    print("M_II quad",mp.nstr(MII,15)," closed",c(b))
    # N2 consistent with M2
    x=N2(acb(float(s.real),float(s.imag)),acb(float(t.real),float(t.imag)))*(1-acb(float(s.real),float(s.imag))).gamma()*(1-acb(float(t.real),float(t.imag))).gamma()
    print("   N_II*Gamma*Gamma",c(x))
