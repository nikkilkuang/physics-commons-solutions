import numpy as np, warnings; warnings.filterwarnings('ignore')
from check_helical import equilibrium,F
import time
rng=np.random.default_rng(1); t=time.time(); out=[]
while time.time()-t<22:
    n=np.array([(1,1),(1,2),(1,3),(2,3),(1,-1),(1,-2),(1,5)][rng.integers(7)],float); R=10**rng.uniform(-1.5,1.5,2)
    O=equilibrium(R,n,rng.choice([-1,1],2)*(1+rng.uniform(-.8,1.5,2)/np.minimum(R,1.)))
    if O is None or not np.isfinite(F(1.,O,R,n)): continue
    out.append((np.abs(O).min(),np.abs(O).max(),*n,*R,*O))
o=np.array(sorted(out)); print(len(o),'min max|O|',o[:,1].min()); print('share with min|O|<1:',(o[:,0]<1).mean()); np.set_printoptions(precision=4,suppress=True,linewidth=150); print(o[:12])
