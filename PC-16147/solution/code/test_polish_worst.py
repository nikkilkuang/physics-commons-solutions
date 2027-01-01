"""Test: polishes (without storing it) the pole with the largest k^2*|observed - predicted| of an unpolished list near k = 1000.  usage: test_polish_worst.py d,sector,r ..   (r: first block size)"""
import sys, os, time
import numpy as np
from exact import Exact
LB={6:4.2,8:6.2,10:8.2}; D="../data/k1000/"
for a in sys.argv[1:]:
    d,irr,rp=a.split(','); d=int(d); q=np.load(D+f'first_d{d}_{irr}_1000.npz'); r=q['exact']-q['semiclassical']-q['predicted']; i=np.argmax(abs(r)); z=q['exact'][i]; k=1010; t=time.time()
    X=Exact(float(d),irr,int(np.ceil(k+4.5*k**(1/3)+4)),int(np.ceil(k/d+3.0*k**(1/3)+3))); p=X.polish(z,LB[d],r=int(rp),s=4,stall=1e-7)[0]
    print(f"{d} {irr} {z:.7f}: moved by {abs(p-z):.1e}; k^2*|observed - predicted| {z.real**2*abs(r[i]):.2f} -> {z.real**2*abs(r[i]+p-z):.2f}; {time.time()-t:.0f} s",flush=True); del X
