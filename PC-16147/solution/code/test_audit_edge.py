"""The audit of T2 at d/R = 6, k = 4.849e6 (convergence.py 6 T2 4.849e6 5,1,4 6,1,4 .5) finds one zero with (6,1,4) that (5,1,4) does not have in the window [4849000, 4849000.5]: 4849000.4997 - 0.4675i,
0.0003 from its side. This program computes the zeros of (5,1,4) in a narrow window around the side and prints those near this zero.     usage: test_audit_edge.py d sector k re,im m,q,n [half width]"""
import os; os.environ['OPENBLAS_NUM_THREADS']='1'
import sys, time, numpy as np
from semiop import SemiOp
from zeros import window_block
d=float(sys.argv[1]); irr=sys.argv[2]; k=float(sys.argv[3]); a,b=sys.argv[4].split(','); z0=float(a)+1j*float(b); q=tuple(int(x) for x in sys.argv[5].split(',')); h=float(sys.argv[6]) if len(sys.argv)>6 else .03; C={6:0.7,8:0.56,10:0.47}[int(d)]; t=time.time()
z=np.sort_complex(window_block(SemiOp(d,*q),irr,k-.5j*C,h,C)); w=np.argsort(abs(z-z0))[:3]
print(f"d/R={d:g} {irr} {q}: {len(z)} zeros with |Re k - {k}| < {h}, Im k > {-C} ({time.time()-t:.0f} s); the nearest ones to {z0:.4f}:"); [print(f"   {z[j].real:.5f}{z[j].imag:+.5f}i, distance {abs(z[j]-z0):.4f}, {'right' if z[j].real>k else 'left'} of {k} by {abs(z[j].real-k):.5f}") for j in w]
