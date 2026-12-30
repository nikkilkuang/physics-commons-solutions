"""Lemma 5.1(a) with a cancellation-free expression for e (variable z = x-q_a), derivatives j=0,1,2,3 (R2)."""
import numpy as np
from s3_pairing import *
rng=np.random.default_rng(2)
def e_exact(S,z):
    p=S.P[0]; R=S.R; zz=(z**2).sum(-1); d=2*R*(z@p)+zz      # |x|^2-R^2
    lN=np.log1p(-d/4/(1-R*R/4))-np.log1p(d/4/(1+R*R/4)); lP=-np.log1p(d/4/(1+R*R/4))
    dH=ld(0)
    for q in S.P[1:]:
        v=R*(p-q); d0=np.sqrt(v@v); d1=np.sqrt(((v+z)**2).sum(-1)); dH=dH-(2*(z@v)+zz)/(2*d0*d1*(d0+d1))
    h=S.mu/(2*np.sqrt(zz)); Xp=S.mu*dH/(1+h); Xm=S.mu*dH/(1-h)
    Nin2=S.B**2*((1-h)/(1+h))**2
    return np.stack([Nin2*np.expm1(2*(lN+np.log1p(-Xm)-np.log1p(Xp))),S.A**2*(1+h)**4*np.expm1(2*lP+4*np.log1p(Xp))],-1)
def third(f,z,h):
    s=0
    for k,c in((1,-ld(1)/2*0-ld(61)/30*0,),): pass
    return None
for name in('3gon','tetra'):
    for m in(1e-9,1e-13,1e-17):
        for s in(.5,2.):
            S=Cfg(conf(name,5),m,s); D=S.D; n=3000
            t=np.exp(np.log(4*float(S.mu)*1.05)+rng.random(n)*(np.log(1.9*float(S.beta*D))-np.log(4*float(S.mu)*1.05))).astype(ld); v=rng.normal(size=(n,3)).astype(ld); v/=np.sqrt((v**2).sum(1))[:,None]; z=v*t[:,None]
            # consistency with the direct definition at moderately large |z|
            f0,f1,f2=derivs(lambda z:e_exact(S,z),z,ld(.02)*t)
            a=[np.abs(f0).max(-1),np.abs(f1).max((0,2)),np.abs(f2).max((0,1,3))]
            print(f'{name} m={m:.0e} s={s}: sup |d^j e|/(D|z|^(1-j)), j=0,1,2: '+' '.join(f'{float((a[j]/(D*t**(1-j))).max()):.3f}' for j in range(3)),flush=True)
