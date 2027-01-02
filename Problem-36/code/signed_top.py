"""best archived designs of the classes in which at least one coil links the plasma in the opposite sense (turns around the plasma with sign, e.g. 1,0,0,-1): signed_top.py OUT.npz N_PER_CLASS
OUT.npz: x, phi (= F of the archive), src, cls, gh (found without the coil-coil limit)"""
import os, sys, json, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ[_k] = '1'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np, fineclass, gen
from concurrent.futures import ProcessPoolExecutor


def signed(X):
    """turns around the plasma with sign, the majority of the current counted positive; sorted"""
    W = fineclass.windings_fast(X)[:, :, 0]; cur = np.c_[np.ones(len(X)), X[:, 396:]]; s = np.sign((W * cur).sum(1)); return W * np.where(s < 0, -1, 1)[:, None]


def one(f):
    try: z = np.load(f); R = json.loads(str(z['rows'])); X = z['x']
    except Exception: return []
    n = min(len(R), len(X)); X = X[:n]; ok = np.isfinite(X).all(1) if n else np.zeros(0, bool)
    if not ok.any(): return []
    i = np.where(ok)[0]; W = signed(X[i]); out = []
    for k, w in zip(i, W):
        if w.min() >= 0: continue
        r = R[k]; out.append((','.join(str(v) for v in sorted(w.tolist(), reverse=True)), float(r['F']), bool(r.get('gh')), '%s:%d' % (os.path.dirname(f).replace('/workspace/', ''), r['counter']), X[k]))
    return out


if __name__ == '__main__':
    fs = [f for f in sorted(glob.glob('/workspace/runs/*/shard_*.npz') + glob.glob('/workspace/runs/*/*/shard_*.npz')) if '/hot_a/' not in f]; T = {}
    with ProcessPoolExecutor(4) as ex:
        for L in ex.map(one, fs, chunksize=8):
            for c, F, g, s, x in L: T.setdefault((c, g), []).append((F, s, x))
    X, P, S, C, G = [], [], [], [], []
    for (c, g), L in sorted(T.items()):
        L.sort(key=lambda a: a[0]); D = []; n = 0
        for F, s, x in L:
            d = gen.desc(x[None])[0]
            if D and gen.ddist(d, np.array(D)).min() < 0.1: continue
            D.append(d); X.append(x); P.append(F); S.append(s); C.append(c); G.append(g); n += 1
            if n == int(sys.argv[2]): break
        print(c, 'ghost' if g else 'true', len(L), 'designs, kept', n, 'best', round(L[0][0], 3))
    np.savez(sys.argv[1], x=np.array(X), phi=np.array(P), src=np.array(S), cls=np.array(C), gh=np.array(G)); print(len(X))
