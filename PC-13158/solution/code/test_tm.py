import os
for _k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'): os.environ.setdefault(_k,'1')
import numpy as np, sys, time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from tmlib import *; from ref import *
xi,W=0.7,3.3
print('--- torus partition function: brute force vs Tr T^M (full T)')
for L,M in ((4,3),(4,4),(6,3)):
    T,keys=full_T(L,xi,W); z1=np.trace(np.linalg.matrix_power(T,M)); z2=brute_torus(L,M,xi,W); print(L,M,len(keys),z1,z2,'rel.diff',abs(z1/z2-1), 'asym',abs(T-T.T).max())
print('--- reduced sectors vs projected full T')
for L in (4,6,8):
    T,keys=full_T(L,xi,W)
    for K in (0,1):
        for P in (1,-1):
            Pm=sector_proj(keys,L,K,P); e,U=np.linalg.eigh(Pm); B=U[:,e>0.5]; ef=np.linalg.eigvalsh(B.T@T@B)
            t=TM(L,K,P); 
            if t.dim==0: print(L,K,P,'dim0',B.shape[1]); continue
            M=np.array([t.apply(xi,W,np.eye(t.dim)[i]).copy() for i in range(t.dim)]); er=np.linalg.eigvalsh((M+M.T)/2)
            print(L,K,P,'dim',t.dim,B.shape[1],'max|dlam|',abs(er-ef).max() if len(er)==len(ef) else 'DIM MISMATCH','asym',abs(M-M.T).max())
