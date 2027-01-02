"""re-optimise the best designs with a finer engine and margins close to the exact limits: hifi.py OUT.npz N dF ARCHIVE.npz ...   (N designs per archive within dF of its best, at least 0.004 apart)"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen
from evo5 import Pool, make_step, le
HI = dict(L0=24.092, M0=5.348, K0=5.247, dcc=0.0951)
def engine(): return le.Engine(ngk=1024, nq=192, nphi=32, nth=64, ng=256, kcc=160, **HI)
if __name__ == '__main__':
    out, n, dF = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]); X, F, S = [], [], []
    for f in sys.argv[4:]:
        z = np.load(f); M = json.loads(str(z['meta'])); f0 = np.array([m['F'] for m in M]); D = gen.desc(z['x']); k = []
        for i in np.argsort(f0):
            if f0[i] > f0.min() + dF or len(k) >= n: break
            if not k or gen.ddist(D[i], D[k]).min() > 0.004: k.append(i)
        X.append(z['x'][k]); F += f0[k].tolist(); S += [(f, int(i)) for i in k]
    X = np.concatenate(X); F = np.array(F); E = engine(); step = make_step(E); B = 64; P = Pool(E, B); R = np.zeros(len(X)); J = np.zeros(len(X)); Y = X.copy(); t = time.time()
    for a in range(0, len(X), B):
        m = min(B, len(X) - a); P.clear(); P.load(range(m), [(X[a + i], dict(tr=[]), 0) for i in range(m)])
        for _ in range(24): P.dispatch(step); r = P.collect()
        R[a:a + m] = r[:m]; J[a:a + m] = np.asarray(P.s['J'])[:m]; Y[a:a + m] = np.asarray(P.s['x'])[:m]; print('%d of %d, %.0f it/s' % (a + m, len(X), (a + m) * 240 / (time.time() - t)), flush=True)
    np.savez(out, x=Y, F=R, J=J, F0=F, src=json.dumps(S)); o = np.argsort(R); print('F fine engine / F exploration of the best 20:', [(round(R[i], 3), round(F[i], 3)) for i in o[:20]]); print('difference: mean %.3f sd %.3f; rank correlation %.2f' % (np.mean(R - F), np.std(R - F), np.corrcoef(np.argsort(np.argsort(R)), np.argsort(np.argsort(F)))[0, 1]))
