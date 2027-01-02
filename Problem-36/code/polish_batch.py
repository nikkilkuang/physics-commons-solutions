"""polish the best N entries of one or more archives, save every result, register new bests with check.py
usage: polish_batch.py OUTDIR N maxit archive.json [archive.json ...]"""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '4')      # 16 cores only: never let BLAS take all visible cores
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax.numpy as jnp
import polish, record, coilbase as cb, geom_exact as ge
out, N, maxit = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); os.makedirs(out, exist_ok=True)
P = polish.Polisher(); done = {}
rf = out + '/results.jsonl'
if os.path.exists(rf):
    for l in open(rf): r = json.loads(l); done[tuple(r['key'])] = r
ents = []
for f in sys.argv[4:]:
    for a in json.load(open(f))[:N]: ents.append((a['F'], f, a))
ents.sort(key=lambda t: t[0])
for F, f, a in ents:
    key = (a['src'], a['counter'])
    if key in done: continue
    t = time.time()
    try:
        x, J, vio, mult, ex, h = P.run(np.array(a['x']), verbose=0, maxit=maxit)
        x, J, ok = P.restore(x, verbose=0)
    except Exception as e:
        print('failed', key, repr(e)[:200]); continue
    r = dict(key=key, F=F, Jstart=a['J'], J=J, ok=ok, nit=len(h), Jhist=[v[1] for v in h[::5]], mult={k: float(v) for k, v in mult.items()}, x=x.tolist(), t=time.time() - t)
    with open(rf, 'a') as g: g.write(json.dumps(r) + '\n')
    b = record.best_so_far(); msg = ''
    if ok and (b is None or 1.01 * J < b['Q'] * (1 - 2e-4)):
        p = '%s/coils_%s_%d.json' % (out, os.path.basename(a['src']), a['counter'])
        cb.save_coils(p, x[:396].reshape(4, 3, 33), np.concatenate([[1.0], x[396:]]))
        msg = record.register(p, '%s:%d' % (a['src'], a['counter']), ' '.join(sys.argv), 'exact SQP polishing of archive member (op %s, parents %s)' % (a['fam'], a.get('par')))
    print(time.strftime('%H:%M:%S', time.gmtime()), key, 'F %.3f -> J %.5e ok %s nit %d %.0fs' % (F, J, ok, len(h), time.time() - t), {k: round(float(v), 2) for k, v in mult.items()}, msg, flush=True)
