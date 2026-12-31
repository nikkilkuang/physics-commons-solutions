import random, math, sys, mpmath as mp
from multiprocessing import Pool
from honest import *
KEYS=['E','E2','E3','w','w_conv','w2',"w'","w'_conv","w2'"]
def sample_l(rng,mode):
    while True:
        l2=1.0;l1=math.exp(rng.uniform(0,1.5));l3=math.exp(rng.uniform(0,1.5))
        m=(l1-1,l3-1,l3*l3/l1-1,l1*l1/l3-1)
        if min(m)<=0: continue
        if mode=='bulk' and min(m)>0.15: return (l1,l2,l3),min(m)
        if mode=='edge' and 0.02<min(m)<0.06: return (l1,l2,l3),min(m)
def job(a):
    seed,mode=a
    rng=random.Random(seed)
    l,mg=sample_l(rng,mode)
    C=rng.choice([2,5,10]); 
    th=0.02*mg
    theta={v:rng.uniform(-th,th) for v in INL}
    kap=rng.choice([0.3,0.5,0.7]) if mode=='bulk' else 0.5
    K=rnd_K(rng,C)
    # increase eta until all properties hold, then verify that they keep holding for larger eta
    first=None; ok_after=True; hist=[]
    eta=4.0
    lim=(400 if mode=='bulk' else 2500)
    while eta<lim:
        mp.mp.dps=int(60+ 2.2*eta*  (12 if mode=='bulk' else 6) /math.log(10)+50)
        m=Model(l,theta,{k:v for k,v in K.items()},mp.mpf(eta),mp.mpf(kap))
        try: r=check(m,turns=2)
        except Exception as e: r={'err':str(e)}
        ok=all(r.get(k,False) for k in KEYS)
        hist.append((round(eta,1),ok))
        if ok and first is None: first=eta
        if first is not None and not ok: ok_after=False
        eta*=1.6
    return seed,l,mg,C,kap,first,ok_after,hist[-1]
if __name__=='__main__':
    mode=sys.argv[1]; n=int(sys.argv[2])
    with Pool(90) as p: R=p.map(job,[(s,mode) for s in range(n)],chunksize=1)
    bad=[r for r in R if r[5] is None or not r[6]]
    print(mode,'samples',n,' all of (S0),(S2),(S3) hold for all tested eta>=eta_first in',n-len(bad),'cases; exceptions',len(bad))
    for r in bad[:8]: print('  EXC',r)
    f=sorted((r[5]*r[2]/ (math.log(r[3])+1)) for r in R if r[5]); print('  eta_first*margin/(1+ln C): median %.2f max %.2f'%(f[len(f)//2],f[-1]))
