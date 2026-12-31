import json, subprocess, sys, numpy as np
P = 'scratch/review_v1/B/solution/code/certify_curve.py'; D = 'scratch/review_v1/B/solution/data/centers.json'; W = 'scratch/review_v1/B/work/mut/'
def go(path, *a):
    r = subprocess.run([sys.executable, P, path, '4', *map(str, a)], capture_output=True, text=True); return r.returncode, (r.stdout.strip().splitlines() or [''])[-1][:150], (r.stderr.strip().splitlines() or [''])[-1][:150]
print('partial run 5..9:', go(D, 5, 9))
d = json.load(open(D)); d['nodes'].pop(); d['N'].pop(); json.dump(d, open(W+'x1.json', 'w')); print('last node removed:', go(W+'x1.json', 340, 347))
d = json.load(open(D)); d['nodes'].pop(0); d['N'].pop(0); json.dump(d, open(W+'x2.json', 'w')); print('first node removed:', go(W+'x2.json', 0, 3))
d = json.load(open(D)); d['nodes'][-1]['omega'] = float(np.pi/2).hex(); json.dump(d, open(W+'x3.json', 'w')); print('last omega = double(pi/2):', go(W+'x3.json', 345, 348))
d = json.load(open(D)); d['nodes'][100]['tau'] = 'nan'; json.dump(d, open(W+'x4.json', 'w')); print('tau = nan at node 100:', go(W+'x4.json', 99, 101))
d = json.load(open(D)); d['nodes'][0]['s'] = float(float.fromhex(d['nodes'][0]['s'])+1e-3).hex(); json.dump(d, open(W+'x5.json', 'w')); print('node 0: s + 1e-3 (junction):', go(W+'x5.json', 0, 1))
from dde_solver import branch, interp, c
oms = [1.5707, 1.57, 1.55, 1.5, 1.3, 1.1, 1.0, 0.95, 0.9, 0.885]
for o, (a, da, r, y, X) in zip(oms, branch(oms)):
    L = 2*np.pi/o; g = np.linspace(0, 1, 2001); P_ = interp(g); t = np.concatenate([g+j for j in range(len(X)-1)]); x = np.concatenate([P_@X[j+1] for j in range(len(X)-1)]); m = t <= L+1e-9; t, x = t[m], x[m]; i = np.nonzero((x[1:-1] > 0) != (x[2:] > 0))[0]+1; z = [q for q in t[i] if 1e-3 < q < L-1e-3]
    print('omega %.4f alpha %.12f: zeros in (0, L): %s, t_+ = %.5f, t_- = %.5f (both > 1), x > 0 first: %s, omega tau\'-tau = %.5f' % (o, a, len(z), z[0], L-z[0], x[50] > 0, o*(a-o*da)/a**2-o/a))
a = branch([0.885])[0]; print('a_* from time integration minus 3.007631340421102865:', a[0]-3.007631340421102865, ' x(-1)+a_* minus 0.049406492409124:', a[3][0]+a[0]-0.049406492409124)
