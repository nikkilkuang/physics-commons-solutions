# control of logspace.py: l outside Lambda => the same test must fail for large eta (otherwise the test has no power)
import random, math, mpmath as mp
from collections import Counter
from logspace import run
def go(mA,mB,seed,rev):
    rng=random.Random(seed); l=(math.exp((mA+2*mB)/3),1.0,math.exp((2*mA+mB)/3)); L=l if not rev else l[::-1]
    theta={k:mp.mpf(0) for k in ('I','J','S','M','T','dx1','dx2','dy1')}; lk={k:mp.mpf(rng.uniform(-1,1)) for k in ('S','M','T','J','If','Io')}
    for k in ('dx1','dx2','dy1'): lk[k]=mp.mpf(0)
    return run(L,theta,lk,mp.mpf(60/min(abs(mA),abs(mB))),mp.mpf('0.5'),60)[0]
for nm,f in (('l3^2<l1 l2 (mA<0)',lambda r:(-10**r.uniform(-2,-0.5),10**r.uniform(-1,0))),('l1^2<l2 l3 (mB<0)',lambda r:(10**r.uniform(-1,0),-10**r.uniform(-2,-0.5))),('inside Lambda',lambda r:(10**r.uniform(-2,0),10**r.uniform(-2,0)))):
    rng=random.Random(5); c1=Counter();c2=Counter()
    for s in range(150):
        mA,mB=f(rng); c1[go(mA,mB,s,False)]+=1; c2[go(mA,mB,s,True)]+=1
    print(nm,' forward:',dict(c1),' reversed:',dict(c2))
