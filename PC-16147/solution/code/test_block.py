"""Zeros from the block solver with windows of half-width 0.25 and 0.75 (and, optionally, with ARPACK) must agree. usage: test_block.py irr k m,q,n [a]"""
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys, numpy as np, time
from semiop import SemiOp
from zeros import window_sparse, window_block
irr=sys.argv[1]; k=float(sys.argv[2]); m,q,n=[int(x) for x in sys.argv[3].split(',')]; C=0.7
S=SemiOp(6.0,m,q,n); res={}
for half in (0.25,0.75):
    w=[]; t=time.time(); cs=k+np.arange(-1.5+half,1.5,2*half)
    for c in cs: w.append(window_block(S,irr,c-0.35j,half,C))
    res[half]=np.sort_complex(np.concatenate(w)); print(irr,k,(m,q,n),"block half=%.2f: %d zeros, %.1fs per window"%(half,len(res[half]),(time.time()-t)/len(cs)),flush=True)
if len(sys.argv)>4:
    t=time.time(); z=np.sort_complex(np.concatenate([window_sparse(S,irr,c-0.35j,0.25,C) for c in k+np.arange(-1.25,1.5,0.5)])); print("  arpack: %d zeros %.1fs per window"%(len(z),(time.time()-t)/6)); res['a']=z
b=res[0.25]
for key,z in res.items():
    d=np.array([np.abs(b-x).min() for x in z]); print("  ",key,"max/median distance to half=0.25 list %.1e %.1e"%(d.max(),np.median(d)))
