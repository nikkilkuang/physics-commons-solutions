import sys,time,numpy as np,math
from sem2 import *
m=float(sys.argv[1]); p=int(sys.argv[2])
for sp in (0.5,0.8,1.0,1.25,2.0):
    t0=time.time(); P=Par(m,sp); pr=Prob(P,p); u,lam,mx,nd=pr.nonlinear(it=12,tol=1e-10)
    v=lam*pr.cst/(16*math.pi*P.D); nu=pr.nu
    sup=max((np.abs(np.einsum('i,ic->c',pr.dat[0][8][0,0]*0,np.zeros((pr.dat[0][8].shape[2],5)))).max(),0))
    print('m=%.0e s=%.2f p=%d r1/D=%.3f textcut=%s  c*lam/(16piD)=%+.6f  s-s^-2=%+.6f  diff=%+.2e  diff*D/m^.5=%+.3f  c*=%.6f max|u|=%.2e  |u|_{L2,nu}/eps_m=%.3f step=%.0e t=%.0fs'%(m,sp,p,P.r1/P.D,abs(P.r1-m**.5)<1e-15,v,sp-sp**-2,v-(sp-sp**-2),(v-(sp-sp**-2))*P.D/m**.5,pr.cst,mx,math.sqrt(u@(pr.M1@u))/(P.D*P.r1**1.1),nd,time.time()-t0),flush=True)
