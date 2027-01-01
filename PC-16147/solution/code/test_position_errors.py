"""The largest position errors of the lists: the zeros whose positions differ most between two determinations of the same list (compare_lists.py) are computed with Newton's iteration on the
FULL determinant det(1-L_k) (no spectral reduction, no expansion in k) with the production parameters (m,q,n). Printed: distance of the two listed positions, and the error of each of them.
usage: test_position_errors.py d irr a.npz b.npz m,q,n number [kmin kmax]     (kmin, kmax: range in which (m,q,n) are the production parameters)"""
import os,sys; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, scipy.linalg as sla
from scipy.spatial import cKDTree
from semiop import SemiOp
d,irr,fa,fb=float(sys.argv[1]),*sys.argv[2:5]; q=tuple(int(x) for x in sys.argv[5].split(',')); n=int(sys.argv[6]); lo,hi=(float(x) for x in (sys.argv[7:9] or (300,9990))); S=SemiOp(d,*q); qa,qb=np.load(fa),np.load(fb); C=min(float(qa['C']),float(qb['C']))
za,zb=qa['z'],qb['z']; za=za[(za.real>lo)&(za.real<hi)&(za.imag>-C+4e-3)]; D,i=cKDTree(np.c_[zb.real,zb.imag]).query(np.c_[za.real,za.imag]); w=np.argsort(-D)[:n]; E=[]
def newton(k):
    for it in range(12):
        L,dL=S.dense(k,irr,True); st=1/np.trace(sla.lu_solve(sla.lu_factor(np.eye(len(L))-L,check_finite=False),dL,check_finite=False)); k+=st
        if abs(st)<1e-11: break
    return k
print(f"d/R={d:g} {irr}, {q}, {lo:g} < k < {hi:g}: the {n} zeros with the largest differences between the two lists ({len(za)} zeros; {(D>1e-3).sum()} differ by more than 1e-3, {(D>3e-4).sum()} by more than 3e-4)")
for j in w:
    k=newton(za[j]); k2=newton(zb[i[j]]); E.append((abs(za[j]-k),abs(zb[i[j]]-k2))); print(f"   {k:.6f}: positions differ by {D[j]:.1e}; error in the first list {E[-1][0]:.1e}, in the second {E[-1][1]:.1e}{'' if abs(k-k2)<1e-8 else '; TWO DIFFERENT ZEROS, %.7f'%k2}",flush=True)
E=np.array(E); print(f"largest error in the first list {E[:,0].max():.1e}, in the second {E[:,1].max():.1e}")
