"""Deep descents of many designs at once (deep.py): every slot of the batch carries one design; at fixed numbers of iterations (CHECKS) a design is stopped if it is not among the best KEEP[k] of all
designs of its group seen at the same age, or if it has converged.  Resumable: results and final coils are appended to files, the running designs are saved every five minutes.
usage: CUDA_VISIBLE_DEVICES=g python deepsearch.py OUT RANK NRANK HOURS POOL.npz      (POOL: x [n,399], group [n] labels, src [n]; rank r of n takes the designs r, r+n, ...)
files: OUT/res_<rank>.jsonl (one line per finished design), OUT/fin_<rank>_<k>.npz (final coils, in the order of the lines), OUT/run_<rank>.npz (running designs)"""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp, deep
CHECKS = [int(v) for v in os.environ.get('CHECKS', '60,120,200,300,500,800,1200,1800,2600,4000').split(',')]; KEEP = [float(v) for v in os.environ.get('KEEP', '0.8,0.7,0.6,0.5,0.5,0.5,0.5,0.5,0.5,0').split(',')]; B = int(os.environ.get('B', '128')); NIT = 10; RAMP = [float(v) for v in os.environ['RAMP'].split(',')] if os.environ.get('RAMP') else None; CUTG = [float(v) for v in os.environ['CUTG'].split(',')] if os.environ.get('CUTG') else None; CONV = float(os.environ.get('CONV', '1.5e-4'))




class Results:
    """append-only store of finished designs"""
    def __init__(self, out, tag):
        self.f, self.pre = '%s/res_%s.jsonl' % (out, tag), '%s/fin_%s_' % (out, tag); self.n = 0; self.lines, self.X = [], []
        while os.path.exists(self.pre + '%d.npz' % self.n): self.n += 1
        m = sum(len(np.load(self.pre + '%d.npz' % k)['x']) for k in range(self.n)); L = open(self.f).readlines() if os.path.exists(self.f) else []
        if len(L) > m: open(self.f, 'w').writelines(L[:m]); L = L[:m]
        self.old = [json.loads(l) for l in L]
    def add(self, row, x): self.lines.append(json.dumps(row)); self.X.append(x)
    def flush(self):
        if not self.X: return
        p = self.pre + '%d.npz' % self.n; np.savez(p + '.tmp.npz', x=np.array(self.X)); os.replace(p + '.tmp.npz', p); self.n += 1
        with open(self.f, 'a') as f: f.write('\n'.join(self.lines) + '\n')
        self.lines, self.X = [], []


class Slots:
    """the running batch; state arrays live on the GPU, bookkeeping on the host"""
    def __init__(self, D, B): self.D, self.B, self.S = D, B, None; self.info = [None] * B; self.its = np.zeros(B, int); self.put_ = jax.jit(lambda S, m, N: jax.tree.map(lambda a, b: jnp.where(m.reshape((-1,) + (1,) * (a.ndim - 1)), b, a), S, N))
    def put(self, idx, X, info, its=None):
        """start new designs in the slots idx"""
        N = np.repeat(np.asarray(X[:1]), self.B, 0) if self.S is None else np.array(self.S['x']); N[idx] = X; m = np.zeros(self.B, bool); m[idx] = True; cc, dcc = np.full(self.B, self.D.lim['cc']), np.zeros(self.B)
        if RAMP: cc[idx] = np.minimum(RAMP[0] + (0 if its is None else np.asarray(its)) * (self.D.lim['cc'] - RAMP[0]) / RAMP[1], self.D.lim['cc']); dcc[idx] = (self.D.lim['cc'] - RAMP[0]) / RAMP[1]
        I = self.D.init(jnp.asarray(N), cc, dcc); self.S = I if self.S is None else self.put_(self.S, jnp.asarray(m), I)
        for k, i in enumerate(idx): self.info[i] = info[k]; self.its[i] = 0 if its is None else its[k]
    def run(self, n):
        self.S, H = self.D.run(self.S, n); self.its += n; return {k: np.asarray(H[k]) for k in ('J', 'viol', 'acc', 'mu', 'phi')}


def main():
    out, rank, nrank, hours, pool = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]; os.makedirs(out, exist_ok=True); z = np.load(pool); X, G, src = z['x'], z['group'], z['src']; t0 = time.time(); tend = t0 + 3600 * hours
    R = Results(out, str(rank)); seen = {}; done = set()
    for r in R.old:
        done.add(r['id'])
        for k, v in enumerate(r['at']): seen.setdefault((r['group'], k), []).append(v)
    D = deep.Deep(lim=json.loads(os.environ.get('LIM', '{}'))); S = Slots(D, B); todo = [i for i in range(rank, len(X), nrank) if i not in done]; ck = '%s/run_%d.npz' % (out, rank); saved = time.time(); tot = 0
    if os.path.exists(ck):
        q = np.load(ck, allow_pickle=True); m = [k for k in range(len(q['id'])) if q['id'][k] in set(todo)]; ids = q['id'][m]; todo = [i for i in todo if i not in set(ids.tolist())]
        if m: S.put(np.arange(len(m)), q['x'][m], [dict(id=int(i), at=json.loads(str(a)), last=None) for i, a in zip(ids, q['at'][m])], q['its'][m])
    while True:
        free = [k for k in range(B) if S.info[k] is None]
        if free and todo:
            new = todo[:len(free)]; todo = todo[len(new):]; S.put(np.array(free[:len(new)]), X[new], [dict(id=int(i), at=[], last=None) for i in new])
        if all(v is None for v in S.info): break
        H = S.run(NIT); act = [k for k in range(B) if S.info[k] is not None]; tot += NIT * len(act); v = H['phi'][-1]; x = None
        for k in act:
            I, n = S.info[k], int(S.its[k])
            if n not in CHECKS: continue
            c = CHECKS.index(n); g = str(G[I['id']]); L = seen.setdefault((g, c), []); val = float(v[k]) if np.isfinite(v[k]) else 99.0; L.append(val); gain = I['at'][-1] - val if I['at'] else 9.0; I['at'].append(round(val, 6)); why = None
            if KEEP[c] <= 0 or c == len(CHECKS) - 1: why = 'end'
            elif CUTG and val > CUTG[c]: why = 'cut'
            elif val > -15 and c: why = 'bad'
            elif len(L) >= 12 and val > np.quantile(L, KEEP[c]): why = 'rank'
            elif c >= 3 and gain < CONV: why = 'converged'
            if why:
                if x is None: x = np.asarray(S.S['x'])
                R.add(dict(id=I['id'], src=str(src[I['id']]), group=g, its=n, J=float(H['J'][-1, k]), viol=float(H['viol'][-1, k]), phi=round(val, 7), why=why, gain=round(gain, 6), at=I['at'], t=round(time.time())), x[k]); S.info[k] = None
        if time.time() - saved > 300 or (not todo and all(v is None for v in S.info)) or os.path.exists(out + '/STOP') or time.time() > tend:
            R.flush(); a = [k for k in range(B) if S.info[k] is not None]; np.savez(ck + '.tmp.npz', x=np.asarray(S.S['x'])[a], id=np.array([S.info[k]['id'] for k in a], int), its=S.its[a], at=np.array([json.dumps(S.info[k]['at']) for k in a])); os.replace(ck + '.tmp.npz', ck); saved = time.time()
            A = [json.loads(l) for l in open(R.f)] if os.path.exists(R.f) else []; A.sort(key=lambda r: r['phi']); print(time.strftime('%H:%M:%S', time.gmtime()), 'finished %d, running %d, waiting %d, %.2f Mit, %.0f it/s |' % (len(A), len(a), len(todo), tot / 1e6, tot / (time.time() - t0)), ' '.join('#%d %.4e(%d)' % (r['id'], r['J'], r['its']) for r in A[:8]), flush=True)
            if os.path.exists(out + '/STOP') or time.time() > tend: break


if __name__ == '__main__': main()
