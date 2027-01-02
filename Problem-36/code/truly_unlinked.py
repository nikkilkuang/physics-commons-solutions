"""best designs whose sixteen coils can really be pulled apart (code/splittest.py), per combination of coil types: truly_unlinked.py FMAX NPER OUT.npz FILES...
all designs with zero link number of every pair are thinned to descriptor distance 0.15 per class, the best NPER of each class are tested: 'separable' = the reduction takes out all coils (constructive proof),
'linked' = nullity of the Fox matrix below 16 (proof of the contrary), '?' = neither"""
import os, sys, json, glob
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, multiprocessing as mp


def job(x):
    import splittest as s
    r = s.test(x, 96, 3)
    return ('separable', 16) if not r else (lambda n: ('linked' if n < 16 else '?', n))(max(s.nullity(s.sixteen(x, 96), k) for k in range(2)) if len(r) < 17 else 0)


if __name__ == '__main__':
    import linkgpu, fineclass, gen
    fmax, nper = float(sys.argv[1]), int(sys.argv[2]); X, F, S = [], [], []
    for p in sys.argv[4:]:
        for f in sorted(glob.glob(p)):
            try: z = np.load(f); x = z['x']; m = json.loads(str(z['meta'] if 'meta' in z.files else z['rows'])) if 'F' not in z.files else None; g = np.asarray(z['F']) if m is None else np.array([a['F'] for a in m]); gh = np.array([bool(a.get('gh')) for a in m]) if m else np.zeros(len(g), bool)
            except Exception as e: print('skip', f, repr(e)[:60]); continue
            if x.ndim != 2 or x.shape[1] != 399: continue
            k = np.isfinite(g) & (g < fmax) & np.isfinite(x).all(1) & ~gh
            if k.any(): T = np.abs(linkgpu.links(x[k])).sum(1) == 0; i = np.where(k)[0][T]; X.append(x[i]); F.append(g[i]); S += [(f.replace('/workspace/', ''), int(j)) for j in i]
    X, F = np.concatenate(X), np.concatenate(F); L = np.array([fineclass.label(w) for w in fineclass.windings_fast(X)]); D = gen.desc(X); print('designs with zero link numbers', len(X), flush=True); pick = []
    for l in sorted(set(L), key=lambda l: F[L == l].min()):
        q = []
        for i in np.where(L == l)[0][np.argsort(F[L == l])]:
            if q and gen.ddist(D[i], D[q]).min() < 0.15: continue
            q.append(i)
            if len(q) >= nper: break
        pick += q
    print('tested', len(pick), flush=True)
    with mp.get_context('spawn').Pool(8) as ex: R = ex.map(job, [X[i] for i in pick], chunksize=2)
    st = np.array([r[0] for r in R]); np.savez(sys.argv[3], x=X[pick], F=F[pick], status=st, nullity=np.array([r[1] for r in R]), src=np.array([json.dumps(S[i]) for i in pick])); P = np.array(pick)
    for l in sorted(set(L), key=lambda l: F[L == l].min()):
        k = [a for a, i in enumerate(pick) if L[i] == l]; s = [a for a in k if st[a] == 'separable']; print('%-26s best with zero link numbers %.3f | tested %d: separable %d, linked %d, unclear %d | best separable %s' % (l, F[L == l].min(), len(k), len(s), sum(st[a] == 'linked' for a in k), sum(st[a] == '?' for a in k), '%.3f lengths %s %s' % (F[pick[s[0]]], np.round(np.sort(D[pick[s[0]]][:, 0])[::-1], 2), S[pick[s[0]]]) if s else 'none'))
