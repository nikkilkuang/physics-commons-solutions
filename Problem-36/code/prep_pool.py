"""re-parametrise coils that are too fast for check.py (race7.prep) in a pool of designs, in parallel: prep_pool.py IN.npz OUT.npz NPROC [NMAX]   (sorted by F; x, group, src are kept)"""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '1'
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, '/workspace/code')
import numpy as np, multiprocessing as mp
def one(x): import race7; y, c = race7.prep(x); return y, bool(c)
if __name__ == '__main__':
    z = np.load(sys.argv[1], allow_pickle=True); o = np.argsort(z['F'], kind='stable'); o = o[:int(sys.argv[4])] if len(sys.argv) > 4 else o
    with mp.get_context('spawn').Pool(int(sys.argv[3])) as P: R = P.map(one, list(z['x'][o]), chunksize=50)
    np.savez(sys.argv[2] + '.tmp.npz', x=np.array([r[0] for r in R]), group=z['group'][o], src=z['src'][o], F=z['F'][o]); os.replace(sys.argv[2] + '.tmp.npz', sys.argv[2]); print(len(R), 'designs,', sum(r[1] for r in R), 're-parametrised')
