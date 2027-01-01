import sys; sys.path.insert(0,'<tmp>/ref1/authorcode')
import numpy as np, warnings, time
warnings.filterwarnings('ignore')
import scan_thin_saturn as A
from multiprocessing import Pool
def run(z):
    n,seed,eps,l0,l1=z; rng=np.random.default_rng(seed); s=list(A.sample(n,rng)); s[0]=10**rng.uniform(l0,l1,n); s[5]=10**rng.uniform(-3,9,n)
    o=A.saturns(*s,eps*np.ones(n),0*np.ones(n),rng.choice([-1,1],n)); return np.concatenate([q[1] for q in o])
if __name__=='__main__':
    with Pool(3) as p:
        for l0,l1 in ((-6,-3),(1,3),(3,5)):
            for eps in (.03,.1,.2,.3):
                r=np.concatenate(p.map(run,[(40000,7+i,eps,l0,l1) for i in range(3)])); g=r[:,11]; ok=np.isfinite(g); j=np.nanargmin(g)
                print('r+ in 1e%d..1e%d eps %.2f: n=%d nan=%d min gain %.3f at rp=%.3g a=%.5f b=%.4f x/x+-1=%.3g Omega_c=%.4f Tr=%.3g Tc=%.3g'%(l0,l1,eps,len(g),(~ok).sum(),g[j],r[j,0],r[j,1],r[j,2],r[j,3]/r[j,0]**2-1,r[j,12],r[j,13],r[j,14]))
