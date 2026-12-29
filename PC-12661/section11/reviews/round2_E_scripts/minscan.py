"""For the q+df^2 cases of check_a1_random.py: resolved or not (same criterion), min/max of the discrete rho_bar on grids 2 and 3, location."""
import sys, numpy as np
sys.path.insert(0, '/tmp/refE_round2/checks'); sys.path.insert(0, '/tmp/refE_round2/tools')
import minloc
from concurrent.futures import ProcessPoolExecutor
if __name__ == '__main__':
    amp = float(sys.argv[1]); seeds = list(range(int(sys.argv[2]), int(sys.argv[3]), 2))
    with ProcessPoolExecutor(4) as ex: r = {(q[0], q[1]): q for q in ex.map(minloc.job, [(s, k, amp) for s in seeds for k in (3, 2)])}
    nres = 0
    for s in seeds:
        f, c = r[(s, 3)], r[(s, 2)]; d = np.abs(f[6]-c[6]).max()/f[6].max(); res = d < .005; nres += res
        if min(f[2]/f[3], c[2]/c[3]) < -1e-3:
            print(f"seed {s:3d} {'resolved  ' if res else 'unresolved'} change {d:.1e}: min {c[2]:+.2e} -> {f[2]:+.2e};  min/max {c[2]/c[3]:+.1e} -> {f[2]/f[3]:+.1e};  at r/R {f[4][0]:.3f}, th {f[4][1]:.3f};  fraction of nodes below -1e-3 max {c[5]:.1e} -> {f[5]:.1e}")
    print(f"amp {amp}, seeds {seeds[0]}-{seeds[-1]} (even): resolved {nres} of {len(seeds)}")
