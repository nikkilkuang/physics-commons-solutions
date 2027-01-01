"""T2: convexity of script-S, (3.1), tangents, (3.2)-(3.4), necessity of J1>=Jhat, J1>=Jhat for thin rings; attempts to violate them"""
import numpy as np, mpmath as mp
from mykerr import *
rng=np.random.default_rng(2)
d=10**np.linspace(-8,8,200001); s,a,e=SS(d); T=(1+a)/(2*pi*np.sqrt(a)); Jh=pi*a*a/(4*e*e)
num=np.gradient(s,d); k=slice(10,-10); print('dS/ddelta*T-1 : max |.| = %.1e'%np.max(np.abs(num*T-1)[k])); print('1/T increasing in delta (up to rounding 1e-12 relative):',np.all(np.diff(1/T)>=-1e-12/T[1:]))
lb=pi*d*np.sqrt(2*d/(pi+2*d)); print('(3.1) min S/lower bound = %.6f, max = %.4f ; Jhat/(16 d^2/9pi): max %.6f'%((s/lb).min(),(s/lb).max(),(Jh/(16*d*d/(9*pi))).max()))
# tangent inequality for random (delta', T>=1/pi)
n=400000; dd=10**rng.uniform(-6,6,n); at=1-10**rng.uniform(-9,0,n); at=np.clip(at,1e-9,1); Tt=(1+at)/(2*pi*np.sqrt(at)); ss=SS(dd)[0]; mar=ss-(dd-pi*at/8)/Tt
print('tangent: min (S-tangent)/max(S,1e-300) = %.2e'%(mar/np.maximum(ss,1e-300)).min())
print('kappa<2 asymptote: min S-(pi d-pi^2/8) = %.3e'%(ss-(pi*dd-pi**2/8)).min())
# (3.2),(3.3) against true S*: arbitrary "configurations": pick T, S, J1>=Jhat, J2>=0, delta
bad=0; w=[]
for i in range(1500):
    dl=10**rng.uniform(-3,3); s0,a0,e0=SS(dl); jh=pi*a0*a0/(4*e0*e0); j1=jh*(1+10**rng.uniform(-6,3)); j2=0 if i%3==0 else 10**rng.uniform(-4,3)
    st=sstar(dl,j1,j2)[0]; kap=10**rng.uniform(-1,1.5); T=kap/2/pi; S=rng.uniform(0,1.2)*st; W=dl-T*S
    if kap>=2: x=((kap-np.sqrt(kap*kap-4))/2)**2; rhs=(W-pi/8*x)/T
    else: rhs=pi*(W-(1/pi-T)*S-pi/8)
    w.append((st-S-rhs)/st); bad+=st-S<rhs-1e-9*st
print('(3.2)/(3.3): violations %d of 1500, min slack/S* = %.2e'%(bad,min(w)))
# is J1>=Jhat needed?  S*(delta,J1<Jhat,0) < script-S(delta)
for dl in (.1,1,10): 
    s0,a0,e0=SS(dl); jh=pi*a0*a0/(4*e0*e0); print('delta=%g Jhat=%.4g: S*/script-S at J1/Jhat=0,.1,.5,.9,.999:'%(dl,jh),['%.5f'%(sstar(dl,f*jh,0)[0]/s0) for f in (0,.1,.5,.9,.999)],' with J2=J1:',['%.4f'%(sstar(dl,f*jh,f*jh)[0]/s0) for f in (.1,.5,.9)])
