import sys,time,numpy as np,math
from sem2 import *
t0=time.time(); P=Par(float(sys.argv[2]) if len(sys.argv)>2 else 1e-4,float(sys.argv[3]) if len(sys.argv)>3 else 1.0); p=int(sys.argv[1]) if len(sys.argv)>1 else 6
try: pr=Prob(P,p)
except AssertionError as e: print('assert',e); raise
print('dofs',pr.K.shape,'elements',len(pr.M.el),'time',time.time()-t0)
pr.LU=pr.lu(True); f=-pr.bE; u,lam=pr.solve(f); print('linear lambda*c*/(16 pi D):',lam*pr.cst/(16*math.pi*P.D),' c*=',pr.cst,'time',time.time()-t0)
# consistency: derivative of nonlinear residual at 0 vs linear operator (plus metric dependence of pairing with E)
r0,_=pr.residual(0*u,0.); print('residual at u=0 vs bE:',abs(r0-pr.bE).max()/abs(pr.bE).max())
u,lam,mx,nd=pr.nonlinear(verbose=True); print('nonlinear:',lam*pr.cst/(16*math.pi*P.D),'time',time.time()-t0)
