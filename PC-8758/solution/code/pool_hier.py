#!/usr/bin/env python3
"""independent check of mk_eig.py: population dynamics (Monte Carlo pool) of E' = min_{i=1..K}(E_i1+E_i2). Starts from a distribution far from the fixed one and follows skewness and kurtosis:
 deviation(n) ~ e^n with e = 2^(-omega/z). Also theta = log2(width ratio). usage: pool_hier.py K N start(u|e|n) gens seed"""
import sys,numpy as np,time
K=int(sys.argv[1]); N=int(float(sys.argv[2])); st=sys.argv[3]; G=int(sys.argv[4]); rng=np.random.default_rng(int(sys.argv[5])); t0=time.time()
p={'u':lambda:rng.random(N),'e':lambda:rng.exponential(size=N),'n':lambda:-rng.exponential(size=N)}[st]().astype(np.float32)
def mom(x): x=x.astype(np.float64); m=x.mean(); y=x-m; v=(y*y).mean(); return m,v**.5,(y**3).mean()/v**1.5,(y**4).mean()/v**2-3
def step(p):
    o=np.empty(N,np.float32); B=1<<20
    for a in range(0,N,B):
        n=min(B,N-a); m=None
        for i in range(K): s=p[rng.integers(0,N,n,dtype=np.int32)]+p[rng.integers(0,N,n,dtype=np.int32)]; m=s if m is None else np.minimum(m,s)
        o[a:a+n]=m
    return o
w0=mom(p)[1]
for g in range(1,G+1):
    p=step(p); m,w,s,k=mom(p); print(f'{g} width_ratio {w/w0:.5f} skew {s:+.5f} kurt {k:+.5f}',flush=True); p=((p-np.float32(m))/np.float32(w)).astype(np.float32); w0=1.0
print(f'# K={K} N={N} start {st} time {time.time()-t0:.0f} s')
