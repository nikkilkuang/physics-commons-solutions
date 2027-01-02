import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import objective as ob
d=ob.build()
x=np.linspace(3.5,40,2000)
ob.NCF=400
a=ob.E1(x)
import mpmath as mp
ref=np.array([float(mp.e1(t)) for t in x]); print('E1 rel err (90 it, x>=3.5):', np.max(np.abs(a/ref-1)))
x2=np.linspace(1.0,3.5,500); ref2=np.array([float(mp.e1(t)) for t in x2]); print('E1 rel err (400 it, x>=1):', np.max(np.abs(ob.E1(x2)/ref2-1)))
for u in (1,0,4,-1,1.5,2.5):
    xs=np.linspace(1.2,60,300); r=np.array([float(mp.gammainc(u,t)*mp.mpf(t)**(-u)) for t in xs]); print(u, np.max(np.abs(ob.J(u,xs)/r-1)))
I=np.eye(5)
t=time.time(); r0=ob.objectives(d,'D5s',I,0*I); r1=ob.objectives(d,'D5',I,0*I); print('2 evals', time.time()-t)
print('D5*: E3 %.15f  W %.15f'%(r0['E3'][0], r0['Wilson'][0])); print('D5 : E3 %.15f  W %.15f'%(r1['E3'][0], r1['Wilson'][0]))
