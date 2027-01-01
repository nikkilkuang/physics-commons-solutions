"""difference of two files data.npz (Y, z, A, weight) in the L2 norm of S^3 (coefficients with respect to orthonormal functions).  usage: compare.py new.npz delivered.npz"""
import sys,numpy as np
a,b=np.load(sys.argv[1]),np.load(sys.argv[2]); assert sorted(a.files)==sorted(b.files) and int(a['n'])==int(b['n'])
for nm in ('Y','z','A','s'):
    k=[f for f in a.files if f[0]==nm and f[1:].isdigit()]; d=np.sqrt(sum(((a[f]-b[f])**2).sum() for f in k)); s=np.sqrt(sum((b[f]**2).sum() for f in k)); print('%s: difference %.1e, norm %.3f'%(nm,d,s))
