"""Position error of the production lists: random zeros of a list, polished by Newton on the FULL determinant det(1-L_k) (no spectral reduction, no expansion in k)
with the production parameters (m,q,n). Everything in the list positions that comes from the window solver shows up as a shift here.
usage: test_polish.py d irr list.npz kmin kmax m,q,n number"""
import os,sys; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import numpy as np, scipy.linalg as sla, time
from semiop import SemiOp
d,irr,f,a,b=float(sys.argv[1]),sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]); q=tuple(int(x) for x in sys.argv[6].split(',')); n=int(sys.argv[7]); S=SemiOp(d,*q); t=time.time()
z=np.load(f)['z']; z=z[(z.real>a)&(z.real<b)]; rng=np.random.default_rng(5); z=z[np.sort(rng.choice(len(z),min(n,len(z)),replace=False))]; mv=[]
for x in z:
    k=x
    for it in range(8):
        L,dL=S.dense(k,irr,True); st=1/np.trace(sla.lu_solve(sla.lu_factor(np.eye(len(L))-L,check_finite=False),dL,check_finite=False)); k+=st           # d ln det(1-L) = -tr[(1-L)^-1 L']
        if abs(st)<1e-10: break
    mv.append((abs(k-x),abs((k-x).imag),abs(st)))
mv=np.array(mv); print(f"d={d:g} {irr} {q} {a:g}<k<{b:g}: {len(z)} zeros of the list polished on the full matrix (size {len(L)}): shift median {np.median(mv[:,0]):.1e}, 95 % {np.quantile(mv[:,0],.95):.1e}, largest {mv[:,0].max():.1e} (imaginary part {mv[:,1].max():.1e}); last Newton step <= {mv[:,2].max():.0e}; {time.time()-t:.0f}s",flush=True)
