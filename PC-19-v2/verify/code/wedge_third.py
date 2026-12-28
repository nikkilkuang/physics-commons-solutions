"""R3: third branch of wedge states with two tips of different depth per wedge (M = 4, near depth -4.33).
There the residual depends only weakly on the mean depth of the tips, and Newton's method with one prescribed quantity converges slowly.  So BOTH depths are prescribed (K free, one equation too many), and the branch is the place where the residual is minimal.
For every difference d the mean depth is taken from the second branch (../data/wedge_unequal/branch2.json), shifted by 2 pi/sqrt(15) = 1.6223, and changed by -0.08, 0, +0.08.
usage (LEV=2 in the environment and as argument: the finer grid of wedge_fast.py):
       wedge_third.py chain START.pkl LEV DIR d1 d2 ...   states with the predicted mean depth, every one started from the one before, saved as DIR/s_<d>_+0.00.pkl; 10 to 50 s each
       wedge_third.py offsets LEV DIR d1 d2 ...           the same with both tips moved by -0.08 and by +0.08, started from the states of "chain"; 30 to 90 s each
       wedge_third.py collect DIR                         writes ../data/wedge_unequal/branch3.json from the states in DIR
       wedge_third.py table                               prints branch3.json with the values predicted by scaling
STOP=2 MAXIT=80 in the environment: no relative stopping rule, at most 80 steps (used for the stored data; with the default rule the iteration stops too early here).
START.pkl: ../data/wedge_unequal/equal_-4.300_lev2.pkl (equal tips, from "wedge_fast.py equal"); begin with d = 0.2."""
import os, sys, pickle, time, json, numpy as np
here = os.path.dirname(os.path.abspath(__file__)); DD = os.path.join(here, '..', 'data', 'wedge_unequal'); shift = 2*np.pi/np.sqrt(15); ratio = -np.exp(-1.5*shift)
av = sys.argv
if __name__ == '__main__' and av[1] == 'collect':
    import glob; R = {}
    for f in glob.glob(os.path.join(av[2], 's_*.pkl')):
        q = pickle.load(open(f, 'rb')); R.setdefault(q['d'], []).append(q)
    json.dump([dict(d=d, T1=q0['T1'], T2=q0['T2'], Z2E=q0['Z2E'], rows=sorted((q['e'], q['K']-1, q['res']) for q in R[d])) for d in sorted(R) for q0 in [q for q in R[d] if q['e'] == 0.] if len(R[d]) == 3], open(os.path.join(DD, 'branch3.json'), 'w'), indent=0); sys.exit()
if __name__ == '__main__' and av[1] == 'table':
    B2 = {round(q['T2']-q['T1'], 3): q for q in json.load(open(os.path.join(DD, 'branch2.json')))}
    print('third branch; K-1 and residual r at mean depth -0.08, 0, +0.08 from the predicted one; e: place of the minimum of r (parabola through r^2); K-1 there; value predicted by scaling')
    for r in json.load(open(os.path.join(DD, 'branch3.json'))):
        w = np.array(sorted(r['rows'])); lo = np.polyfit(w[:, 0], w[:, 2]**2, 2); e = -lo[1]/(2*lo[0]); k = np.polyval(np.polyfit(w[:, 0], w[:, 1], 2), e); p = ratio*(B2[round(r['d'], 3)]['K']-1)
        print('  d %.2f  K-1 %s   r %s   e %+.3f  depths %.3f %.3f  K-1 = %.6f  predicted %.6f (ratio %.3f)  LCF defect %.1e%s' % (r['d'], ' '.join('%+.6f' % q for q in w[:, 1]), ' '.join('%.2e' % q for q in w[:, 2]), e, r['T1']+e, r['T2']+e, k, p, k/p, r['Z2E'], '' if w[1, 2] < min(w[0, 2], w[2, 2]) else '  NOT USED: r is not smallest in the middle'))
    sys.exit()
sys.argv = ['x']
from wedge_fast import Fast
STOP, MAXIT = float(os.environ.get('STOP', 0.9)), int(os.environ.get('MAXIT', 60))   # an iteration ends when a step lowers the residual by less than the factor STOP
sys.argv = av
def solve(F0, c0, t1, t2, K, lev):
    G = Fast(K, t1, t2, lev=lev); c = G.refit(lambda S, C: F0.at(c0, S, C)); c, H, ok = G.newton(c, [(G.tip(1), t1), (G.tip(2), t2)], maxit=MAXIT, tol=1e-7, stop=STOP); return G, c, H[-1], ok, len(H)-1
def load(p): s = pickle.load(open(p, 'rb')); F = Fast(**s['spec']); F.setK(s['K'], True); return F, s['c']
def depths(d): q = min(json.load(open(os.path.join(DD, 'branch2.json'))), key=lambda q: abs(q['T2']-q['T1']-d)); return q['T1']-shift, q['T2']-shift
if __name__ == '__main__' and av[1] in ('chain', 'offsets'):
    # chain START.pkl LEV DIR d1 d2 ...: states at shift 0, each started from the one before;  offsets LEV DIR d1 d2 ...: the same with both tips moved by -0.08 and +0.08
    t0 = time.time(); ch = av[1] == 'chain'; lev, D = (int(av[3]), av[4]) if ch else (int(av[2]), av[3]); prev = load(av[2]) if ch else None
    for d in map(float, av[5 if ch else 4:]):
        a, b = depths(d)
        for e in ((0.,) if ch else (-0.08, 0.08)):
            G0, c0 = prev if ch else load(os.path.join(D, 's_%.2f_%+.2f.pkl' % (d, 0.))); G, y, r, ok, it = solve(G0, c0, a+e, b+e, G0.K, lev); z = G.info(y)['Z2E']; prev = (G, y)
            print('d %.2f offset %+.2f T1 %.4f T2 %.4f K-1 %+.6f res %.3e LCF defect %.2e it %d %.0fs' % (d, e, a+e, b+e, G.K-1, r, z, it, time.time()-t0), flush=True)
            pickle.dump(dict(spec=G.spec, K=G.K, c=y, d=d, e=e, T1=a+e, T2=b+e, res=r, Z2E=z), open(os.path.join(D, 's_%.2f_%+.2f.pkl' % (d, e)), 'wb'))
    sys.exit()
