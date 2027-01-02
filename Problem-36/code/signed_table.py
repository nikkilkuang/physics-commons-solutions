"""all archived designs found without the coil-coil limit, sorted by the signed turns of the four coils around the plasma (the only numbers that a descent without this limit cannot change): number, lowest value.
writes analysis/signed_classes.json (used by coverage_table.py).      signed_table.py"""
import os, sys, json, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ[_k] = '1'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['JAX_PLATFORMS'] = 'cpu'
import numpy as np, signed_top
from concurrent.futures import ProcessPoolExecutor


LATE = ('stage_n', 'stage_q', 'stage_r', 'stage_s')                                 # runs after 7 h on 1 Jan, with leagues or founders for coils in the opposite sense


def one(f):
    try: z = np.load(f); R = json.loads(str(z['rows'])); X = z['x']
    except Exception: return []
    i = [k for k in range(min(len(R), len(X))) if R[k].get('gh') and np.isfinite(X[k]).all()]
    return [(','.join(str(v) for v in sorted(w.tolist(), reverse=True)), float(R[k]['F']), '%s:%d' % (os.path.dirname(f).replace('/workspace/', ''), R[k]['counter'])) for k, w in zip(i, signed_top.signed(X[i]))] if i else []


if __name__ == '__main__':
    fs = sorted(glob.glob('/workspace/runs/stage_*/shard_*.npz')); T = {}
    with ProcessPoolExecutor(4) as ex:
        for L in ex.map(one, fs, chunksize=4):
            for c, F, s in L:
                a = T.setdefault(c, dict(n=0, F=9.0, src='', early=0)); a['n'] += 1; a['early'] += s.split(':')[0].split('/')[-1] not in LATE
                if F < a['F']: a.update(F=round(F, 3), src=s)
    its = {}
    for d in ('stage_p', 'stage_n'):
        try: its[d] = json.load(open('/workspace/runs/%s/state.json' % d)).get('nit')
        except Exception: pass
    json.dump(dict(classes=T, its=its), open('/workspace/analysis/signed_classes.json', 'w'), indent=1); print(its); [print('%-14s n %7d  best %.3f  %s' % (c, a['n'], a['F'], a['src'])) for c, a in sorted(T.items(), key=lambda a: a[1]['F'])[:30]]
