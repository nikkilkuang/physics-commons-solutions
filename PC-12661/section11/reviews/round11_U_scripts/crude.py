# worst case of the crude bound: E <= 16 pi m + 5A+5Ar+c1*4R+errR+errE with the inequalities as equalities (monotone => maximal solution)
import numpy as np
rng=np.random.default_rng(5)
worst=0
for _ in range(200000):
    m,c1,ca,cE=np.exp(rng.uniform(-3,3,4))         # data / absolute constants
    R=np.exp(rng.uniform(1,15)); lam=np.exp(rng.uniform(0,4)); KRT=np.exp(rng.uniform(0,40)) # C(R,T,M)
    h=rng.uniform(0,.05)
    ja=max(ca*lam**2*R,np.sqrt(40*ca)*lam)*np.exp(rng.uniform(0,3))
    e1=1/(40*cE*KRT)*rng.uniform(0,1)
    a0=ca*(lam/ja)**2*ja*R; a1=ca*(lam/ja)**2       # Aax<=a0+a1 E
    p=cE*e1*KRT
    # E <= K + L E
    K=16*np.pi*m+5*a0+5*h*(1+a0)+4*R*c1+h+p*(1+a0)
    L=5*a1+5*h*(1+a1)+p*(1+a1)
    assert L<.5
    worst=max(worst,(K/(1-L))/(2*(16*np.pi*m+4*c1*R+6.0)))
print('max of E_max / [2(16 pi m+4 c1 R+6)] =',worst)
