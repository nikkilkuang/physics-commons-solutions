"""polishing with version 2 (guard maxima of check.py as variables), resumable:
usage: polish_batch2.py OUTDIR N maxit tmax SOURCE ...     SOURCE: archive.npz (x, meta with F) | file.json (coils.json or list of {x,F,src,counter}) | results.jsonl of an earlier batch
Every design gets maxit iterations (or tmax seconds); a design of OUTDIR/results.jsonl that is not converged is continued from its last point.  New bests are registered by check.py."""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '4')
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, polish2, record, gen, coilbase as cb


def load(src, n):
    if src.endswith('.npz'):
        z = np.load(src); M = json.loads(str(z['meta'])) if 'meta' in z else [dict(F=float(f), src=src, counter=i) for i, f in enumerate(z['F'])]; D = gen.desc(z['x']); k = []
        for i in np.argsort([m['F'] for m in M]):
            if len(k) >= n: break
            if not k or gen.ddist(D[i], D[k]).min() > 0.004: k.append(i)
        return [dict(x=z['x'][i], F=M[i]['F'], src=M[i].get('src', src), counter=M[i].get('counter', int(i))) for i in k]
    if src.endswith('.jsonl'): R = [json.loads(l) for l in open(src)]; R.sort(key=lambda r: r['J']); return [dict(x=np.array(r['x']), F=float(np.log(r['J'])), src=r['key'][0], counter=r['key'][1]) for r in R[:n]]
    o = json.load(open(src))
    if isinstance(o, dict): return [dict(x=np.r_[np.array(o['coils']).ravel(), np.array(o['currents'])[1:]], F=0.0, src=src, counter=0)]
    return [dict(x=np.array(a['x']), F=a['F'], src=a.get('src', src), counter=a.get('counter', i)) for i, a in enumerate(o[:n])]


if __name__ == '__main__':
    out, N, maxit, tmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]); os.makedirs(out, exist_ok=True); P = polish2.Polisher(); rf = out + '/results.jsonl'; done = {}
    if os.path.exists(rf):
        for l in open(rf): r = json.loads(l); done[tuple(r['key'])] = r
    ents = [e for s in sys.argv[5:] for e in load(s, N)]; ents.sort(key=lambda e: e['F'])
    al = os.environ.get('REPAR')                                          # REPAR=0.3: first give the coils whose curve survives the refit (error < 2 mm) an even parametrisation (code/repar.py)
    if al:
        import repar
        for e in ents: e['x'], e['rp'] = repar.even(np.array(e['x']), float(al)); e['src'] = 'repar%s:%s' % (al, e['src'])
    for e in ents:
        key = (e['src'], e['counter']); r0 = done.get(key)
        if r0 and r0.get('conv'): continue
        t = time.time(); x = np.array(r0['x']) if r0 else np.array(e['x'])
        try: x, J, vio, mult, ex, h = P.run(x, verbose=0, maxit=maxit, tmax=tmax); Jr = J; x, J, ok = P.restore(x, verbose=0)
        except Exception as err: print('failed', key, repr(err)[:200], flush=True); continue
        nit = len(h) + (r0['nit'] if r0 else 0); drop = np.log(h[max(0, len(h) - 6)][1] / h[-1][1]); conv = bool(len(h) < maxit and time.time() - t < tmax or abs(drop) < 2e-5)
        r = dict(key=key, F=e['F'], J=float(J), ok=bool(ok), nit=nit, conv=conv, Jhist=[v[1] for v in h[::5]], mult={k: float(v) for k, v in mult.items()}, x=np.asarray(x).tolist(), t=time.time() - t)
        with open(rf, 'a') as g: g.write(json.dumps(r) + '\n')
        done[key] = r; b = record.best_so_far(); msg = ''
        if ok and (b is None or 1.01 * J < b['Q'] * (1 - 1e-4)):
            p = '%s/coils_%s_%d.json' % (out, os.path.basename(e['src']), e['counter']); cb.save_coils(p, x[:396].reshape(4, 3, 33), np.r_[1.0, x[396:]])
            msg = record.register(p, '%s:%d' % (e['src'], e['counter']), ' '.join(sys.argv), 'exact SQP polishing, version 2 (guard maxima as variables), %d iterations' % nit)
        print(time.strftime('%H:%M:%S', time.gmtime()), key, 'F %.3f -> J %.5e ok %s nit %d conv %s last5 %.1e %.0fs' % (e['F'], J, ok, nit, conv, drop, time.time() - t), {k: round(float(v), 2) for k, v in mult.items()}, msg, flush=True)
