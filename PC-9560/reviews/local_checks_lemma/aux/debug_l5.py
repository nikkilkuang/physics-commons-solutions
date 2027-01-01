import sys,time; sys.path.insert(0,'reviews/local_checks_lemma')
import numpy as np
from l5_adversarial import Mesh,field,search
H=[(3,6,2,3),(10,9,3,2)]; m=Mesh(16,22,H); d1=m.row==0
for T in (1.5,4.0,7.0):
    t=time.time(); r=search('dbg',m,d1,3,103,T); print('T',T,'best',r[2],'type of final evaluation',type(r[3]).__name__,'surfaces',r[4],'restarts',r[5],'time %.1f'%(time.time()-t),flush=True)
rng=np.random.default_rng(5); c={'definite':0,'indefinite':0,'None':0}
for _ in range(400):
    x=np.stack([rng.normal(0,1.2,3),rng.random(3),rng.random(3),rng.random(3)],1).ravel(); v=m.R(field(m,x,3),d1,rng.uniform(.4,.99)); c['None' if v is None else ('indefinite' if v==-1e3 else 'definite')]+=1
print('random starting points:',c)
