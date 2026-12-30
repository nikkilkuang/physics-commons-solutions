import sys,time,numpy as np,math
from sem2 import *
m=float(sys.argv[1]); p=int(sys.argv[2]); nu=float(sys.argv[3])
for sp in (0.5,1.0,2.0):
    t0=time.time(); P=Par(m,sp); pr=Prob(P,p,nu=nu); c1=pr.constant(True,it=60); c0=pr.constant(False,it=60)
    print('m=%.0e s=%.2f p=%d nu=%.2f with lambda %.4f; without lambda %.4e, times m^2(1+2s^-3): %.4f t=%.0fs'%(m,sp,p,nu,c1,c0,c0*m*m*(1+2*sp**-3),time.time()-t0),flush=True)
