# Prop. 5 (1): toy version with alpha-dependent exponents and a nonlinear gap map b on the 9-dim. slice (alpha'=0, b(0)=0, Db(0) invertible)
# check: b^{-1}oF_eta maps a small closed ball into itself for large eta; the fixed point solves b(alpha)=F_eta(alpha) and tends to alpha'
import numpy as np
from scipy.optimize import fsolve
rng=np.random.default_rng(5)
M=np.eye(9)+0.3*rng.normal(size=(9,9)); 
T=0.4*rng.normal(size=(9,9,9))
b=lambda a: M@a+np.einsum('ijk,j,k->i',T,a,a)
NI=rng.normal(size=9); N2=rng.normal(size=9)
l=(None,3.,1.,4.)
def F(a,eta):
    lI=(l[2]/l[3])*(1+0.5*NI@a); lI2=(l[1]/l[2])*(1+0.5*N2@a)
    x1=np.exp(-eta/l[1]);x2=np.exp(-eta/l[2]);y1=np.exp(-eta/(2*l[2]));z1=np.exp(-eta/(2*l[1]))
    DI=lambda x:(1+0.3*NI[0]*a[0])*x**lI; DI2=lambda x:(1+0.2*N2[1]*a[1])*x**lI2
    #      S2I'   I'I             IS1     S1M  MI   IS2     S1I'  I'M'     M'S2
    return np.array([x1,-x2-DI2(x1),DI(x2),0.,-y1,DI(y1),z1,-DI2(z1),0.])
def binv(v,a0):
    s,info,ok,msg=fsolve(lambda a:b(a)-v,a0,full_output=True); return s if ok==1 else np.full(9,np.nan)
rad=0.05
for eta in (10,20,40,80,160):
    sup=0; inside=True
    for k in range(400):
        u=rng.normal(size=9); u*=rad*(rng.random()**(1/9) if k%2 else 1)/np.linalg.norm(u)
        v=F(u,eta); im=binv(v,np.zeros(9)); sup=max(sup,np.linalg.norm(v)); inside&=bool(np.linalg.norm(im)<=rad)
    a=np.zeros(9)
    for k in range(200): a=binv(F(a,eta),a)
    print('eta',eta,'sup|F_eta| on the ball %.2e'%sup,'maps the ball into itself:',inside,'| fixed point |alpha_eta|=%.2e'%np.linalg.norm(a),' residual %.1e'%np.linalg.norm(b(a)-F(a,eta)))
