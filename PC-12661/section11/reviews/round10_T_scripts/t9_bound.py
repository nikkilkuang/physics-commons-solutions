# independent check of the tool bound (B1a / second proof in B2): random admissible exterior data sum n b_n^2 R^{-2n} <= R^2, rho-bar=r sin+sum b_n r^-n sin(n th)
import numpy as np
rng=np.random.default_rng(1); th=np.linspace(0,np.pi,721)[1:-1]; w=0; w14=0
for k in range(4000):
    m=rng.integers(1,40); b=rng.normal(size=m)*rng.random(m)**rng.integers(0,6); n=np.arange(1,m+1); b/=np.sqrt((n*b*b).sum())   # extremal: equality, R=1
    r=1.4; v=r*np.sin(th)+(b*r**(-1.0*n))@np.sin(np.outer(n,th)); w14=max(w14,v.max())
n=np.arange(1,4000); b=1/n*(1.4**(-1.0*n))*np.sin(n*np.pi/2); b/=np.sqrt((n*b*b).sum()); v=1.4*np.sin(th)+(b*1.4**(-1.0*n))@np.sin(np.outer(n,th))
print('max over r=7R/5: random %.3f, extremal choice at theta=pi/2 %.3f, bound 1.4+sqrt(log(1.96/0.96))=%.4f  (< pi < 4)'%(w14,v.max(),1.4+np.sqrt(np.log(1.96/0.96))))
