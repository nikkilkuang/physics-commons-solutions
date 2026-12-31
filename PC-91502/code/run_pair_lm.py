# Same discretization and same damped least-squares iteration as run_pair23.py, but for a Wu-Yang pair (C<0): residual relative to the forcing.
# usage: d r R lam N eps...
import sys, os, numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from match_solver import Problem
d=int(sys.argv[1]); radii=[float(sys.argv[2]),float(sys.argv[3])]; lam=float(sys.argv[4]); N=int(sys.argv[5])
for eps in [float(t) for t in sys.argv[6:]]:
    P=Problem(d,radii,lam,eps,N,pin=((0,1),),free_lam=False); P.lm(it=80)
    ref=eps**2 if d==3 else eps/abs(np.log(eps))
    print('d=%d WY pair r=(%.4f,%.4f) lam %.5f eps=%-8g N=%d rms start %.2e end %.3e end/ref %.4g steps %d'%(d,*radii,lam,eps,N,P.hist[0],P.hist[-1],P.hist[-1]/ref,len(P.hist)-1),flush=True)
