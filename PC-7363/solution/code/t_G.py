"""check of G(a): against a direct double-precision computation from stored messages, and e=sum n f G against the sampled edge term"""
import time
from pdlib import *
A = 2.5; f = flat(200, 10, contact=A); P = Pop(f, U=1 << 15, seed=2)
for _ in range(25): P.step(39.0)
t0 = time.time(); [P.step(39.0) for _ in range(6)]; t1 = time.time(); acc = []; ls = []
for _ in range(12): s = P.step(39.0, gs=2); acc.append(P.G); ls.append((s['le'], P.eG))
t2 = time.time(); print("us/elem without G %.2f, with gs=2 %.2f" % ((t1-t0)/6/P.U*1e6, (t2-t1)/12/P.U*1e6))
G = np.mean(acc, 0); ls = np.array(ls); print("edge term sampled %.5f(%.5f)  from G %.5f(%.5f)" % (ls[:, 0].mean(), ls[:, 0].std()/12**.5, ls[:, 1].mean(), ls[:, 1].std()/12**.5))
# direct: recover nu from H by solving F nu = H is ill-conditioned -> recompute one update in numpy from stored H
rng = np.random.default_rng(0); H = P.A.reshape(P.U, P.Ls)[:, :200].astype(float); p = 200; g = []
def newnu(U):
    out = np.empty((U, p))
    for i in range(U):
        d = rng.poisson(78.0); b = rng.choice(p, d, p=P.f/p); j = rng.integers(0, P.U, d)
        h = H[j[:, None], (np.arange(p)[None]-b[:, None]) % p]; w = np.exp(np.sum(np.log(h+1e-300), 0)); out[i] = w/w.sum()
    return out
n1 = newnu(4000); j = rng.integers(0, P.U, 4000)
C = np.array([[n1[i]@np.roll(H[j[i]], -a) for a in range(10, 101)] for i in range(4000)]); L = np.log(np.maximum(C, 1e-30)); g = L.mean(0); eg = L.std(0)/4000**.5
z = (g-G[10:101])/eg; print("direct vs kernel G(a), a=10,11,12,15,20,40,100:", [(round(G[a], 4), round(g[a-10], 4), round(eg[a-10], 4)) for a in (10, 11, 12, 15, 20, 40, 100)], "rms z", np.sqrt(np.mean(z**2)))
