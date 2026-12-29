"""Where, and how fast in the grid size, does the discrete rho_bar become negative?  (README, random test.)
Uses the authors' generator (private copy).  For 'resolved' q+df^2 cases of the saved runs: smallest nodal value on grids k = 2,3,4,
its location, and the ratio to max rho_bar."""
import sys, numpy as np
sys.path.insert(0, '/tmp/refE_round2/checks')
import check_a1_random as c
from concurrent.futures import ProcessPoolExecutor
def job(a):
    s, k, amp = a; c.AMP = amp; o = c.one(s, k, True); u = o.u
    m = np.where(o.used)[0]; i = m[np.argmin(u[m])]; w = np.argwhere(o.nid == i)
    loc = (float(np.exp(o.x[w[0][0]])/c.R), float(o.t[w[0][1]])) if len(w) else (np.nan, np.nan)
    b = u[o.nid[-1]][::k]
    return s, k, u[m].min(), u[m].max(), loc, float((u[m] < -1e-3*u[m].max()).mean()), b
if __name__ == '__main__':
    amp = float(sys.argv[1]); seeds = [int(x) for x in sys.argv[2].split(',')]; ks = [int(x) for x in sys.argv[3].split(',')]
    with ProcessPoolExecutor(4) as ex: r = {(q[0], q[1]): q for q in ex.map(job, [(s, k, amp) for k in ks[::-1] for s in seeds])}
    for s in seeds:
        line = []
        for k in ks:
            q = r[(s, k)]; line.append(f"k={k}: min/max {q[2]/q[3]:+.2e} at r/R={q[4][0]:.3f} th={q[4][1]:.3f} frac(u<-1e-3 max) {q[5]:.1e}")
        ch = np.abs(r[(s, ks[-1])][6]-r[(s, ks[-2])][6]).max()/r[(s, ks[-1])][6].max() if len(ks) > 1 else np.nan
        print(f"seed {s:3d}: "+" | ".join(line)+f" | change on r=R (last two) {ch:.1e}", flush=True)
