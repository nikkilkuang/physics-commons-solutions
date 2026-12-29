import sys, numpy as np
sys.path.insert(0, '/tmp/refE_round2/checks')
import check_a1_random as c
from concurrent.futures import ProcessPoolExecutor
def job(a):
    s, k = a; c.AMP = 1.5; return c.one(s, k)
if __name__ == '__main__':
    S = [38, 54, 62, 112, 170, 304, 306]
    with ProcessPoolExecutor(4) as ex: r = list(ex.map(job, [(s, k) for s in S for k in (3, 2)]))
    for f, g in zip(r[::2], r[1::2]):
        d = np.abs(f[-1]-g[-1]).max()/f[-1].max()
        print(f"seed {f[0]}: change on r=R {d:.3f} ({'resolved' if d < .005 else 'unresolved'}), excess {g[6]:.1e} -> {f[6]:.1e}, min/max {g[7]/(g[5]*np.pi*c.R):+.1e} -> {f[7]/(f[5]*np.pi*c.R):+.1e}")
