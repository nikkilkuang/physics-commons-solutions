"""replay of one trial of code/hop.py:   replay_hop.py pack [KEY]            writes repro/last_trial.json (parent, second parent, seed, number, result) and repro/hop_lineage.txt for the submitted (or given) design
                                         replay_hop.py run OUTDIR             repeats the trial of repro/last_trial.json on the GPU and writes OUTDIR/coils.json"""
import os, sys, json, glob, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '4')
W = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; sys.path.insert(0, W + 'code')
import numpy as np


def rows():
    R = {}
    for f in sorted(glob.glob(W + 'runs/pol_*/results.jsonl')) + sorted(glob.glob(W + 'runs/hop_*/results_*.jsonl')):
        for l in open(f):
            r = json.loads(l); k = tuple(map(str, r['key'])); r['file'] = os.path.relpath(f, W)
            if r.get('ok') and (k not in R or r['J'] < R[k]['J']): R[k] = r
    return R


if __name__ == '__main__':
    if sys.argv[1] == 'pack':
        R = rows(); C = [json.loads(l) for l in open(W + 'candidates.jsonl')]; b = min((c for c in C if c['valid']), key=lambda c: c['Q']); k = tuple((sys.argv[2] if len(sys.argv) > 2 else b['seed']).rsplit(':', 1)); r = R[k]; par = R[tuple(map(str, r['parent']))]; q = R.get(tuple(map(str, r['par2']))) if r.get('par2') else None
        json.dump(dict(key=r['key'], parent=r['parent'], xp=par['x'], par2=r.get('par2'), x2=q['x'] if q else None, npool=r.get('npool', 60), op=r['op'], info=r['info'], J=r['J'], x=r['x'], nit=r['nit'], file=r['file']), open(W + 'repro/last_trial.json', 'w')); L = []; n = 0
        while True:
            L.append('%-28s J %.6e   %s' % (':'.join(k), r['J'], ('%s %s, parent %s%s' % (r['op'], r['info'], ':'.join(map(str, r['parent'])), ', second parent ' + ':'.join(map(str, r['par2'])) if r.get('par2') else '')) if 'parent' in r else 'polished in %s' % r['file']))
            if 'parent' not in r: break
            k = tuple(map(str, r['parent'])); r = R[k]
        open(W + 'repro/hop_lineage.txt', 'w').write('basin hopping on the exact problem: chain of parents, newest first (all rows with coefficients in runs/hop_*/results_*.jsonl and runs/pol_*/results.jsonl)\n' + '\n'.join(L) + '\n'); print('\n'.join(L[:4] + (['...'] if len(L) > 8 else []) + L[-4:])); print('steps', len(L) - 1); json.dump(dict(origin=k), open(W + 'repro/hop_origin.json', 'w'))
    else:
        import hop, polish2, coilbase as cb
        a = json.load(open(W + 'repro/last_trial.json')); seed, n = int(a['key'][0][3:]), int(a['key'][1])

        class Pool(list):
            def __len__(self): return a['npool']
            def __getitem__(self, i): return dict(x=a['x2'], key=a['par2'])
        rng = np.random.default_rng([seed, n]); rng.random(); x, op, info, _ = hop.child(rng, np.array(a['xp']), Pool()); assert op == a['op'] and info == a['info'], (op, info, a['op'], a['info'])
        P = polish2.Polisher(); nit = 0
        for m, t, tol in ((22, 600, 1e-6), (40, 600, 3e-7), (160, 1200, 3e-7)): x, J, vio, mult, ex, h = P.run(x, verbose=0, maxit=m, tmax=t, tol=tol); nit += len(h); print('J %.6e after %d iterations' % (J, nit), flush=True)
        x, J, ok = P.restore(x, verbose=0); print('replayed trial %s:%d (%s %s): J %.10e, logged J %.10e, largest difference of the coefficients %.1e m' % (a['key'][0], n, op, info, J, a['J'], np.abs(x - np.array(a['x']))[:396].max())); cb.save_coils(sys.argv[2] + '/coils.json', x[:396].reshape(4, 3, 33), np.r_[1.0, x[396:]])
