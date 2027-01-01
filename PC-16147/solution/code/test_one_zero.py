"""One zero of det(1 - L_k) on the FULL matrix (no spectral reduction, no expansion in k): Newton iteration from a given position, with one or more operators (m,q,n).
usage: test_one_zero.py d irr k m,q,n [m,q,n ...]          (k as a python complex number, for example 94927.4812272-0.6794397j)"""
import os,sys,time; os.environ['OPENBLAS_NUM_THREADS']='1'
import zeros
from semiop import SemiOp
d,irr,k0=float(sys.argv[1]),sys.argv[2],complex(sys.argv[3])
for a in sys.argv[4:]:
    t=time.time(); q=tuple(int(x) for x in a.split(',')); S=SemiOp(d,*q); k=zeros.newton(S,irr,k0); print(f"d/R={d:g} {irr} {q}: full matrix, zero at {k.real:.7f}{k.imag:+.7f}i, distance from the start {abs(k-k0):.1e}   ({time.time()-t:.0f} s)",flush=True)
