"""Dominant spectrum and zeros from the block solver against dense diagonalization. usage: test_shrink.py irr m,q,n k1,k2,.. half"""
import os,sys; os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, time, importlib.util
import zeros as zn
from semiop import SemiOp
import scipy.linalg as sla
# dominant spectrum of the dense matrix versus reduced block; zeros versus the dense window solver
irr=sys.argv[1]; m,q,n=map(int,sys.argv[2].split(',')); ks=[float(x) for x in sys.argv[3].split(',')]; half=float(sys.argv[4])
S=SemiOp(6.0,m,q,n); lb=S.lmean
for k in ks:
    k0=k-0.35j; mumin=0.75*np.exp(-lb*1.05*0.35); info={}
    t=time.time(); mu,A=zn.reduced_block(S,irr,k0,mumin,info=info); z1=zn.solve_reduced(mu,A,k0,half,0.7,lb); t1=time.time()-t
    t=time.time(); M=S.dense(k0,irr); ev=np.linalg.eigvals(M); ev=ev[np.abs(ev)>mumin]; t2=time.time()-t
    z2=zn.window(S,irr,k0,half,0.7)
    mm=mu[np.abs(mu)>mumin]; d=max(np.min(np.abs(mm-e)) for e in ev) if len(ev) else 0
    dz=max([np.min(np.abs(z1-z)) for z in z2]) if len(z2) and len(z1) else np.nan
    print(irr,(m,q,n),k,'eig dense/block',len(ev),len(mm),'max diff %.1e'%d,'zeros dense/block',len(z2),len(z1),'max diff %.1e'%dz,'tries',info['tries'],'r',info['r'],'t %.1f %.1f'%(t1,t2),flush=True)
