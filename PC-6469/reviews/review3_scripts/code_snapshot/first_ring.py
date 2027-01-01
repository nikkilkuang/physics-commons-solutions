import sys,time,numpy as np
from ringsolve import *
a,nu,n=float(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]); r=er_seed(a,nu,n,n,n)
print('seed kappa %.4f Omega %.4f'%(r.kap,r.O1), 'max |residual|',np.abs(r.residual()).max(),flush=True); print('seed charges',r.charges())
ok=r.newton(maxit=12); print(ok,r.charges(),r.geometry(),'xi2 %.1e'%r.xi2()); r.save('scratch/first_%d.npz'%n)
