# Numerical sanity test of the claim: for fixed (lambda, A, C) with C<=0 at most two radii are compatible.
# Method: for each lambda and each sampled radius s0 with C(s0)<0, count ALL s in (0,S] with the same (A,C), using sign changes + refinement.
import numpy as np, sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__))); from pairs_scan import AC
d=int(sys.argv[1]); seed=int(sys.argv[2]); rng=np.random.default_rng(seed); S=60.0
s=np.linspace(0.02,S,400001); mx=0; hist={}; bad=0
for _ in range(40):
    lam=np.exp(rng.uniform(np.log(0.02),np.log(30))); a,c=AC(d,s,lam)
    # pairs (s_i,s_j) of the curve self-intersections with c<0: hash A and C on a grid of cells and look for >=3 far apart branches in one tiny cell
    ok=np.isfinite(a)&np.isfinite(c)&(c<0); A,Cc,ss=a[ok],np.log(-c[ok]),s[ok]
    ka=np.round(A/4e-3).astype(np.int64); kc=np.round(Cc/4e-3).astype(np.int64); key=ka*1000003+kc; o=np.argsort(key,kind='stable'); key,q=key[o],ss[o]
    cut=np.flatnonzero(np.diff(key))+1
    for g in np.split(q,cut):
        g=np.sort(g); n=1+np.sum(np.diff(g)>0.3); hist[n]=hist.get(n,0)+1
        if n>=3: bad+=1
print('d=%d seed=%d cells by number of separated radii:'%(d,seed),hist,' cells with >=3:',bad)
