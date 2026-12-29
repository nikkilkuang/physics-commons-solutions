"""Run the authors' generator (private copy) for a list of seeds with 4 workers and store the raw tuples; 'sum' prints the same summary as check_a1_random.py."""
import sys, pickle, glob, numpy as np
sys.path.insert(0, '/tmp/refE_round2/checks')
import check_a1_random as c
from concurrent.futures import ProcessPoolExecutor
def job(a):
    s, k, amp = a; c.AMP = amp; return c.one(s, k)
if __name__ == '__main__':
    if sys.argv[1] == 'run':
        amp = float(sys.argv[2]); seeds = list(range(int(sys.argv[3]), int(sys.argv[4]), 2))
        with ProcessPoolExecutor(4) as ex: r = list(ex.map(job, [(s, k, amp) for s in seeds for k in (3, 2)]))
        pickle.dump(r, open(f"/tmp/refE_round2/raw05/a{amp}_{seeds[0]:03d}_{seeds[-1]:03d}.pkl", 'wb')); print(len(r)//2, 'surfaces stored', seeds[0], seeds[-1])
    else:
        r = []
        for fn in sorted(glob.glob(sys.argv[2])): r += pickle.load(open(fn, 'rb'))
        for kind in ('rough', 'q+df^2'):
            q = [(f, g, np.abs(f[-1]-g[-1]).max()/f[-1].max()) for f, g in zip(r[::2], r[1::2]) if f[1] == kind]
            if not q: continue
            good = [f for f, g, d in q if d < .005]; bad = [(f, g, d) for f, g, d in q if d >= .005]
            a = np.array([f[2:-1] for f, g, d in q], float); b = np.array([f[2:-1] for f in good], float)
            print(f"{kind}: {len(q)} surfaces, seeds {min(f[0] for f,g,d in q)}-{max(f[0] for f,g,d in q)}; resolved {len(good)}, unresolved {len(bad)}")
            print(f"   resolved: max/(pi R) {b[:,3].max():.4f}, excess {b[:,4].max():.1e} ({(b[:,4]>1e-3).sum()} above 1e-3), smallest nodal value {b[:,5].min():.1e}; number of resolved cases with min/max < -1e-3: {(b[:,5] < -1e-3*b[:,3]*np.pi*c.R).sum()}, worst min/max {(b[:,5]/(b[:,3]*np.pi*c.R)).min():+.1e}")
            print("   unresolved, worst excess: " + "; ".join(f"{f[0]}: {d:.3f}, {g[6]:.1e} -> {f[6]:.1e}" for f, g, d in sorted(bad, key=lambda z: -z[0][6])[:8]))
            print(f"   all: |zbar^e|/R {a[:,6].max():.4f}; flux/R {a[:,7].max():.4f}; balance {a[:,8].max():.1e}; unresolved with min/max < -1e-3: {sum(f[7] < -1e-3*f[5]*np.pi*c.R for f,g,d in bad)}, worst min/max {min([f[7]/(f[5]*np.pi*c.R) for f,g,d in bad], default=0):+.1e}")
