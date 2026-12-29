import numpy as np
from math import log,sqrt,pi
r=1.4; v=sqrt(log(r*r/(r*r-1))); print('sup of |Zbar^e-Z|/R at r=7R/5:',v,' sum with r:',r+v)
print('at 2R: z bound',2+sqrt(log(4/3)))
# minimise r + sqrt(log(r^2/(r^2-1)))
x=np.linspace(1.01,3,200001); f=x+np.sqrt(np.log(x*x/(x*x-1))); print('best radius',x[f.argmin()],f.min())
print('Lemma B.4:',2+2*log(3))
# energy identity and Cauchy-Schwarz with random b_n
g=np.random.default_rng(1)
for k in range(5):
    b=g.normal(size=30)/np.arange(1,31); n=np.arange(1,31); b*=1/np.sqrt((n*b*b).sum())   # sum n b_n^2 = R^2 = 1
    for r in (1.05,1.4,2.):
        assert (n*abs(b)*r**(-n-1.)).sum()<=1/(r*r-1)+1e-12 and (abs(b)*r**(-1.*n)).sum()<=sqrt(log(r*r/(r*r-1)))+1e-12
    R1=1.3; th=np.linspace(0,pi,20001); rho=R1*np.sin(th)+(b[:,None]*R1**(-1.*n)[:,None]*np.sin(n[:,None]*th)).sum(0)
    dr=np.sin(th)-(n[:,None]*b[:,None]*R1**(-1.*n-1)[:,None]*np.sin(n[:,None]*th)).sum(0)
    I=np.trapezoid(rho*dr*R1,th); print('flux identity',I, pi/2*(R1**2-(n*b*b*R1**(-2.*n)).sum()))
