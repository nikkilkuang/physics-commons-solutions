"""R5 script 17: derivative bounds j=1,2 of Lemma 5.2(b),(c) by central differences of the exact E (step h=delta*w), longdouble."""
import numpy as np
from glue import *
rng=np.random.default_rng(4); C=configs()
def sph(n): v=rng.normal(size=(n,3)); return (v/np.sqrt((v**2).sum(1))[:,None]).astype(LD)
def Ev(S,x):
    N2,U=S.metric(coord(x)); Et,E=ein3(N2,U); return np.concatenate([Et[:,None],E.reshape(-1,9)],1)
for name in ('3-gon','octa'):
    for m in (1e-9,1e-11,1e-13):
        for s in (0.5,1.0,2.0):
            S=Glue(C[name],m,s); out=[]
            # annulus
            rho=S.r1*(1+rng.random(1500).astype(LD)); x=S.q[0]+rho[:,None]*sph(1500); d=sph(1500); h=(1e-3*S.r1)
            E0,Ep,Em=Ev(S,x),Ev(S,x+h*d),Ev(S,x-h*d); D1=np.abs(Ep-Em).max(1)/(2*h); D2=np.abs(Ep-2*E0+Em).max(1)/h**2
            out+=[(D1*S.r1**2/S.D).max(),(D2*S.r1**3/S.D).max()]
            # outside, away from the cut-off annuli
            rho=(2*S.r1*1.01)*np.exp(rng.random(3000).astype(LD)*np.log(LD(0.45)/(2.02*S.r1))); x=S.q[0]+rho[:,None]*sph(3000)
            dm=np.sqrt(((x[:,None,:]-S.q[None])**2).sum(2)).min(1); k=(dm>2.02*S.r1)&(np.sqrt((x**2).sum(1))<0.49); x,dm=x[k],dm[k]; d=sph(len(x)); w=S.m+dm; h=1e-3*w
            E0,Ep,Em=Ev(S,x),Ev(S,x+h[:,None]*d),Ev(S,x-h[:,None]*d); D1=np.abs(Ep-Em).max(1)/(2*h); D2=np.abs(Ep-2*E0+Em).max(1)/h**2; den=S.m*(S.D/w**2+1/w)
            out+=[(np.abs(E0).max(1)/den).max(),(w*D1/den).max(),(w**2*D2/den).max()]
            print(name,'m=%.0e s=%.1f'%(m,s),'annulus j=1,2: %.0f %.0f   outside (|x|<1/2) j=0,1,2: %.2f %.2f %.2f'%tuple(float(v) for v in out),flush=True)
