"""s <= (5/2)(cosh(2r/sqrt5)-1) for trace-zero logs with ||x||=r: sampled with cancellation-free
formula (2(cosh x -1) = 4 sinh^2(x/2)), plus the termwise proof check 2 sum xhat^(2k) <= (5/2)(4/5)^k."""
import numpy as np, json
rng=np.random.default_rng(3); worst=0.0; worst_term=0.0
for _ in range(200000):
    x=rng.normal(size=5); x-=x.mean(); x/=np.linalg.norm(x)
    if rng.random()<0.2: k=rng.integers(1,5); x=np.array([-(5-k)]*k+[k]*(5-k),float); x-=x.mean(); x/=np.linalg.norm(x)
    r=rng.uniform(1e-3,2.0)
    lhs=(4*np.sinh(r*x/2)**2).sum(); rhs=5*np.sinh(r/np.sqrt(5))**2
    worst=max(worst,lhs/rhs)
    for kk in range(1,12): worst_term=max(worst_term,2*(x**(2*kk)).sum()/(2.5*0.8**kk))
print(json.dumps(dict(max_ratio=worst,max_termwise_ratio=worst_term)))
