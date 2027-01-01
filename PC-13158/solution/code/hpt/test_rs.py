"""gam^2 g^2 coefficient of x_sigma (O,O,V,V in the twisted sector, data/hpt/kjs/SIG.jsonl): the poles at 2w+2x_p=0 (x_p=2/17), 2w+2x_p=2 (x_p=3/17) and w=0 (x_p=1/8) are fixed by the flow of the couplings, whose coefficients were
determined from the untwisted levels (taboovv.py).  Test: the difference must be smooth;  and a fit of the same coefficients to the data of sigma alone.   usage: test_rs.py > data/tests/rs.txt"""
import sys,os,json; sys.path[0]=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
import numpy as np
from hpt.taboovv import *
T={}
for l in open(os.path.join(th.DATA,'hpt/kjs/SIG.jsonl')):
    r=json.loads(l)
    if r['ops']=='OOVV': T[r['x']]=r['E']
xs=sorted(T); P=lambda g,x:(RU/(24*24*4)+(1 if g=='row' else -1)*(RT*BT(1/16)+RW*3/64))/(6-34*x)
print('x_p      raw (row, diagonal)          terms of the flow (row, diagonal)      difference (row, diagonal)')
for x in xs: print(f"{x:.3f} "+' '.join(f"{T[x][g]:+11.5f}" for g in ('row','diag'))+'   '+' '.join(f"{known(g,'s',x)+P(g,x):+11.5f}" for g in ('row','diag'))+'   '+' '.join(f"{T[x][g]-known(g,'s',x)-P(g,x):+11.5f}" for g in ('row','diag')))
for g in ('row','diag'):      # residues at x_p=3/17: free fit
    X=[x for x in xs]; y=np.array([T[x][g]-known(g,'s',x) for x in X]); 
    for deg in (3,4,5):
        A=np.array([[1/(6-34*x)]+[((x-.145)/.035)**k for k in range(deg+1)] for x in X]); c,*_=np.linalg.lstsq(A,y,rcond=None); print(f"{g}: pole at x_p=3/17, fitted residue {c[0]:+.5f}, predicted {RU/(24*24*4)+(1 if g=='row' else -1)*(RT*BT(1/16)+RW*3/64):+.5f}  (degree {deg}, largest residual {max(abs(A@c-y)):.1e})")
