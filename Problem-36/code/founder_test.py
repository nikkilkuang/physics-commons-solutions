"""quality of random founders by family without the coil-coil limit: founder_test.py DCC n FAM1 FAM2 ...  -> quantiles of F after 300 iterations, by class of plasma links"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen, starts, collections
from evo5 import Pool, make_step, le
dcc, n = float(sys.argv[1]), int(sys.argv[2]); E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24, dcc=dcc); step = make_step(E); P = Pool(E, n); XX, FF = [], []
for q, fam in enumerate(sys.argv[3:]):
    rng = np.random.default_rng([77, q]); X = []
    for i in range(n): p = starts.draw_params(rng); p['big'] = float(rng.choice([0.0, 0.5, 1.0])); c, cur = gen.random_start(rng, fam, p); X.append(np.r_[c.ravel(), cur[1:]])
    P.clear(); P.load(range(n), [(x, dict(tr=[]), 0) for x in X])
    for _ in range(30): P.dispatch(step); F = P.collect()
    Y = np.asarray(P.s['x']); F = np.where(np.isfinite(Y).all(1), F, 9e8); K = [gen.canon(y)[1] if f < 1e8 else '-' for y, f in zip(Y, F)]; cnt = collections.Counter(K); g = lambda k: np.sort(F[[a == k for a in K]])
    print('%-5s all: 2%% %.2f 10%% %.2f 50%% %.2f | %s' % ((fam,) + tuple(np.quantile(F, [0.02, 0.1, 0.5])) + ('  '.join('%s: %d (best %.2f, 10%% %.2f, median %.2f)' % (k, cnt[k], g(k)[0], np.quantile(g(k), 0.1), np.median(g(k))) for k in ('1,1,0,0', '1,0,0,0', '2,0,0,0', '2,1,0,0', '1,1,0,-1', '1,0,0,-1', '1,1,1,0') if cnt[k]),)), flush=True); XX.append(Y); FF.append(F)
np.savez('../analysis/founders_%s.npz' % time.strftime('%H%M', time.gmtime()), x=np.concatenate(XX), F=np.concatenate(FF), fam=np.repeat(sys.argv[3:], n))
