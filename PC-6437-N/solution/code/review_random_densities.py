# adversarial test of (7.2): radial densities spread over many scales. t=log(1/r), u_tt = h(t) u, h = (1/2) r^2 |S|^2,
# u(0)=1, u_t(T)=0 (S=0 for r<exp(-T)).  Lam1 = 4pi int h u dt,  E = 4pi int h u log(1+sqrt(2h) e^t) dt,  min u = u(T)
import numpy as np
from scipy.linalg import solve_banded
rng=np.random.default_rng(1)
def solve(h,dt):
    n=len(h)                    # unknown u_1..u_n at t_i=i dt, u_0=1, Neumann at the end
    main=-2-h*dt*dt; main[-1]=-1-0.5*h[-1]*dt*dt
    up=np.ones(n); lo=np.ones(n); ab=np.zeros((3,n)); ab[0,1:]=up[1:]; ab[1]=main; ab[2,:-1]=lo[:-1]
    b=np.zeros(n); b[0]=-1
    return solve_banded((1,1),ab,b)
worst={}
for trial in range(3000):
    T=10**rng.uniform(1,4); n=20000; dt=T/n; t=dt*np.arange(1,n+1)
    K=rng.integers(1,6); h=np.zeros(n)
    for _ in range(K):
        c=rng.uniform(0,T); w=max(3*dt,T*10**rng.uniform(-3,0)); amp=10**rng.uniform(-9,0.5)
        h+=amp*(np.abs(t-c)<w)
    h[-3:]=0
    u=solve(h,dt); wt=np.full(n,dt); wt[-1]=dt/2
    lam=np.sum(h*u*wt)                      # Lam1/4pi
    if lam<=0: continue
    lg=np.where(h>0,np.logaddexp(0,0.5*np.log(np.maximum(2*h,1e-300))+t),0)
    e=np.sum(h*u*lg*wt)                     # E/4pi
    gap=u[-1]-(1-e)
    b=int(np.floor(np.log10(lam)))
    w=worst.setdefault(b,[0,0,0]); 
    w[2]+=1
    if gap<w[0]: w[0]=gap; w[1]=gap/(lam*np.log(1/min(lam,0.5)))
print('decade of Lam1/4pi : worst value of  min u - (1-E/4pi)  | divided by lam*log(1/lam) | trials')
for b in sorted(worst): print(b, worst[b])
