"""basin hopping on the exact problem: small random changes of polished designs, polished again (polish2.py: SQP with the guarded bounds of check.py).  Several processes may share OUT.
usage: CUDA_VISIBLE_DEVICES=g python hop.py OUT SEED HOURS JMAX SOURCE.jsonl...     SOURCE: results.jsonl of earlier polishing runs; parents: all accepted designs with J < JMAX (also those found by other
processes in OUT/results_*.jsonl).  Every trial is a function of (SEED, number, parent), and is written with its parent; new bests are registered by check.py (record.py)."""
import os, sys, json, time, glob, fcntl
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, polish2, record, gen, repar, starts, coilbase as cb
OPS = {'noise': 0.36, 'rigid': 0.24, 'blend': 0.08, 'repar': 0.1, 'swap': 0.04, 'scale': 0.1, 'current': 0.08}


def child(rng, x, pool):
    c = x[:396].reshape(4, 3, 33).copy(); cur = np.r_[1.0, x[396:]]; L = gen.lengths(x[None])[0]; op = str(rng.choice(list(OPS), p=np.array(list(OPS.values())) / sum(OPS.values()))); par = None; info = ''
    if op in ('blend', 'swap'):
        par = pool[rng.integers(len(pool))]; y = np.array(par['x']); d, cd, e = gen.align(c, cur, y[:396].reshape(4, 3, 33), np.r_[1.0, y[396:]]); cd = cd / cd[0] if op == 'blend' else cd
        if op == 'blend': t = float(rng.choice([0.25, 0.5, 0.75, -0.3, 1.3])); c = (1 - t) * c + t * d; cur = (1 - t) * cur + t * cd; info = '%.2f' % t
        else: i = int(rng.integers(4)); c[i] = d[i]; info = str(i)
    elif op == 'noise':
        a = float(rng.choice([0.0002, 0.0005, 0.001, 0.002, 0.004])); k = int(rng.choice([3, 5, 9, 14])); s = rng.random(4) < rng.choice([0.4, 1.0]); s[rng.integers(4)] = True
        for i in np.where(s)[0]: c[i] = gen.noise(rng, c[i], a, k, 1.0)
        info = '%g/%d' % (a, k)
    elif op == 'rigid':
        a = float(rng.choice([0.0005, 0.001, 0.002, 0.005, 0.01])); r = float(rng.choice([0.001, 0.003, 0.01, 0.02]))
        for i in rng.permutation(4)[:rng.integers(1, 4)]: c[i] = gen.rigid(rng, c[i], a, r)
        info = '%g/%g' % (a, r)
    elif op == 'repar':
        for i in range(4):
            if rng.random() < 0.6: a = float(rng.choice([0.03, 0.06, 0.1, 0.15] if L[i] > 5 else [0.0, 0.1, 0.2, 0.3, 0.45])); c[i] = repar.repar(c[i], a); info += '%d:%g ' % (i, a)
    elif op == 'scale':
        s = 1 + float(rng.choice([0.002, 0.005, 0.01])) * rng.normal(size=4); m = c[:, :, :1].copy(); c = m + (c - m) * s[:, None, None]; info = '%.3f %.3f %.3f %.3f' % tuple(s)
    else: cur = cur * (1 + float(rng.choice([0.01, 0.03, 0.08])) * rng.normal(size=4)); cur = np.clip(cur / cur[0], 0.5001, 1.4999)
    return np.r_[c.ravel(), cur[1:] / cur[0] if op == 'blend' else cur[1:]], op, info, par


if __name__ == '__main__':
    out, seed, hours, jmax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); os.makedirs(out, exist_ok=True); mine = '%s/results_%d.jsonl' % (out, seed); P = polish2.Polisher(); tend = time.time() + 3600 * hours; seen, pool, pos, used = set(), [], {}, {}
    ops = {}; n = sum(1 for _ in open(mine)) if os.path.exists(mine) else 0; print('start', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), sys.argv, 'trial', n, flush=True)
    def refresh():
        for f in sys.argv[5:] + glob.glob(out + '/results_*.jsonl'):
            if not os.path.exists(f): continue
            with open(f) as g:
                g.seek(pos.get(f, 0))
                while True:
                    l = g.readline()
                    if not l.endswith('\n'): break
                    pos[f] = g.tell(); r = json.loads(l); k = tuple(map(str, r['key']))
                    if r.get('ok') and np.isfinite(r['J']) and r['J'] < jmax and k not in seen and gen.canon(np.array(r['x']))[1] == '1,1,0,0': seen.add(k); pool.append(dict(J=r['J'], x=r['x'], key=list(k), how='%s %s' % (r.get('op', ''), r.get('info', '')), parent=r.get('parent')))
        pool.sort(key=lambda r: r['J']); keep = []                         # one representative of designs that are the same (J equal to 3e-5)
        for r in pool:
            if keep and r['J'] < keep[-1]['J'] * (1 + 3e-5): continue
            keep.append(r)
        pool[:] = keep[:60]
    while time.time() < tend and not os.path.exists(out + '/STOP'):
        refresh(); rng = np.random.default_rng([seed, n]); Jb = pool[0]['J']; w = np.array([np.exp(-(r['J'] / Jb - 1) / 0.0015) / (1 + used.get(tuple(r['key']), 0) / 15) for r in pool]); p = pool[rng.choice(len(pool), p=w / w.sum())]; used[tuple(p['key'])] = used.get(tuple(p['key']), 0) + 1; t = time.time(); r = dict(key=['hop%d' % seed, n], parent=p['key'], JP=p['J'], npool=len(pool))
        try:
            x, op, info, q = child(rng, np.array(p['x']), pool); r.update(op=op, info=info, par2=q['key'] if q else None); x, J, vio, mult, ex, h = P.run(x, verbose=0, maxit=22, tmax=60); nit = len(h); st = 'cut'; ok = False; gap = lambda: np.log(J / Jb) + 2 * float(np.max(vio)) if np.isfinite(J) else 9.0; r['J22'] = float(J) if np.isfinite(J) else 9.0
            if gap() < 0.08:
                x, J, vio, mult, ex, h = P.run(x, verbose=0, maxit=40, tmax=60, tol=3e-7); nit += len(h); st = 'cut2'; r['J60'] = float(J) if np.isfinite(J) else 9.0
                if gap() < 0.012 or (gap() < 0.03 and np.log(h[len(h) // 2][1] / h[-1][1]) > 0.3 * gap()): x, J, vio, mult, ex, h = P.run(x, verbose=0, maxit=160, tmax=120, tol=3e-7); nit += len(h); st = 'full'; x, J, ok = P.restore(x, verbose=0)
        except Exception as e: st, J, ok, nit = 'error ' + repr(e)[:80], np.inf, False, 0
        r.update(J=float(J) if np.isfinite(J) else 9.0, ok=bool(ok), state=st, nit=nit, t=round(time.time() - t, 1), F=float(np.log(J)) if np.isfinite(J) and J > 0 else 9.0, conv=True); r['x'] = np.asarray(x).tolist() if ok else None
        with open(mine, 'a') as g: g.write(json.dumps(r) + '\n')
        o = ops.setdefault(r.get('op', '?'), [0, 0, 0]); o[0] += 1; o[1] += r['state'] == 'full'; o[2] += ok and J < p['J'] * (1 - 3e-5); msg = ''
        if ok: refresh()
        if not os.path.exists(out + '/HOLD'):                              # HOLD: the documents are being brought up to date, the submission must not change meanwhile
            with open(out + '/lock', 'w') as lk:
                fcntl.flock(lk, fcntl.LOCK_EX); b, q = record.best_so_far(), pool[0]
                if 1.01 * q['J'] < b['Q'] * (1 - 5e-5):
                    f = '%s/coils_%s_%s.json' % (out, os.path.basename(q['key'][0]), q['key'][1]); y = np.array(q['x']); cb.save_coils(f, y[:396].reshape(4, 3, 33), np.r_[1.0, y[396:]]); msg = record.register(f, '%s:%s' % tuple(q['key']), 'code/hop.py %s' % ' '.join(sys.argv[1:]), 'basin hopping on the exact problem, trial %s:%s (%s) from parent %s' % (q['key'][0], q['key'][1], q['how'].strip(), ':'.join(map(str, q['parent'] or ['-']))))
        if msg or n % 10 == 0: print(time.strftime('%H:%M:%S', time.gmtime()), n, 'pool %d best %.5e' % (len(pool), pool[0]['J']), 'last J %.5e %s %s %.0fs' % (r['J'], op, st, r['t']), ops, msg, flush=True)
        n += 1
