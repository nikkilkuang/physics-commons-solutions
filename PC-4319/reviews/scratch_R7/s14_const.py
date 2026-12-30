import sys,time,numpy as np,math
from sem2 import *
m=float(sys.argv[1]); p=int(sys.argv[2]); nu=float(sys.argv[3])
for sp in (0.5,1.0,2.0):
    t0=time.time(); P=Par(m,sp); pr=Prob(P,p,nu=nu)
    c1=pr.constant(True,it=80); c0=pr.constant(False,it=80)
    # residual test of the factorisation: K u - lam b = f
    lu=pr.lu(True); pr.LU=lu; rng=np.random.default_rng(1); f=pr.M2@(rng.normal(size=pr.K.shape[0])*pr.scale); u,l=pr.solve(f); res=np.linalg.norm((pr.K@u-l*pr.bT-f)*pr.scale)/np.linalg.norm(f*pr.scale)
    print('m=%.0e s=%.2f p=%d nu=%.2f  constant with lambda = %.4f   without lambda = %.4e  (times m^2: %.3e)  lin.res=%.0e t=%.0fs'%(m,sp,p,nu,c1,c0,c0*m*m,res,time.time()-t0),flush=True)
