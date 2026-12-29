"""List all q+df^2 cases of seeds 280..418 (even) with their excess on grid 3: is the ninth largest below 1.5 percent?"""
import sys
sys.path.insert(0, '/tmp/refH_round3/checks')
import numpy as np
import check_a1_random as c
from concurrent.futures import ProcessPoolExecutor
def job(s):
    r = c.one(s, 3); return s, r[1], r[6], r[7]/(r[5]*np.pi*c.R)
if __name__ == '__main__':
    s0, s1 = int(sys.argv[1]), int(sys.argv[2])
    with ProcessPoolExecutor(4) as ex: res = list(ex.map(job, range(s0, s1, 2)))
    for s, k, e, m in sorted(res, key=lambda z: -z[2]): print(s, k, f"excess {e:.3e}  min/max {m:.2e}", flush=True)
