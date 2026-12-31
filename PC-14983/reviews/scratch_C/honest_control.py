# control: l outside Lambda (exactly one of the four inequalities violated by a clear margin) -> which property fails for large eta?
import random, math, mpmath as mp
from multiprocessing import Pool
from honest import *
KEYS=['E','E2','E3','w','w_conv','w2',"w'","w'_conv","w2'"]
def job(a):
    seed,which=a; rng=random.Random(seed)
    for _ in range(200000):
        l=[math.exp(rng.uniform(-1,1)) for _ in range(3)]
        q=[l[0]/l[1],l[2]/l[1],l[2]**2/(l[0]*l[1]),l[0]**2/(l[1]*l[2])]
        if q[which]<0.8 and all(q[k]>1.25 for k in range(4) if k!=which): break
    else: return which,None,None
    theta={v:0 for v in INL}; K=rnd_K(rng,3); fails=set()
    eta=200.0
    mp.mp.dps=6000
    m=Model(l,theta,K,mp.mpf(eta),mp.mpf('0.5')); r=check(m,turns=2)
    return which,l,tuple(k for k in KEYS if not r.get(k,False))
if __name__=='__main__':
    with Pool(60) as p: R=p.map(job,[(s,w) for w in range(4) for s in range(15)],chunksize=1)
    from collections import Counter
    names=['l1>l2','l3>l2','l3^2>l1l2','l1^2>l2l3']
    for w in range(4): print('violated:',names[w],Counter((r[2] if r[1] else 'no sample (incompatible)') for r in R if r[0]==w))
