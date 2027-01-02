"""second test of the completeness of the list of minima with two large and two small loops (landscape FREE=plasma): sample M = minima reached by the half-random searches (runs/sq_mix1, mix3: two new random large loops with the small loops of a known minimum; mix2: new random small loops with known large ones), list L = minima reached
by everything else (archives, closed designs, evolution, random designs, changed copies, exchange of coils).  A minimum of M counts as known if L has one within a descriptor distance of 0.05 and 0.05 in log J.  Minima that left the stream as "known" (KNOWN list) are counted from the hit counters of log.jsonl.  -> analysis/recapture2.json"""
import os, sys, glob, json
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, gather
W = '/workspace/'; X, P, S = [], [], []
for f in [W + 'runs/th_calib/semi1.npz'] + sorted(glob.glob(W + 'runs/sm_*/semi.npz')) + sorted(glob.glob(W + 'runs/sp_*/semi.npz')):
    z = np.load(f); w = z['why'] if 'why' in z.files else np.full(len(z['phi']), 3); k = (w > 0) & (z['phi'] < -21.9) & (z['viol'] < 3e-3); src = z['src'].astype(str) if 'src' in z.files else np.full(len(w), '-'); X.append(z['x'][k]); P.append(z['phi'][k]); S += [next((m for m in ('mix1', 'mix2', 'mix3') if 'sq_' + m in s), 'L') for s in src[k]]
X, P, S = np.concatenate(X), np.concatenate(P), np.array(S); lab = gather.label(X); m = np.array([a.endswith('0,0 0,0') and a.split()[1] in ('1,1', '1,0') for a in lab]); X, P, S = X[m], P[m], S[m]; D = gen.desc(X); R = []
for i in np.argsort(P):
    for r in R:
        if abs(P[i] - P[r[0]]) < 0.05 and gen.ddist(D[i], D[r[0]][None]).min() < 0.05: r.append(i); break
    else: R.append([i])
KF = np.load(W + 'runs/semi_s/cross_pairs.npz'); KD, hits = gen.desc(KF['x']), {}
for n in ('mix1', 'mix2', 'mix3'):
    f = W + 'runs/sq_%s/log.jsonl' % n
    if not os.path.exists(f): continue
    a = [json.loads(l) for l in open(f) if l.strip()]
    for q in [a[i] for i in range(len(a)) if i + 1 == len(a) or a[i + 1]['t'] < a[i]['t']]:
        for j, c in q['hits'].items(): hits.setdefault(int(j), {}).setdefault(n, 0); hits[int(j)][n] += c
T, used = [], set()
for r in R:
    c = {n: int((S[r] == n).sum()) for n in ('mix1', 'mix2', 'mix3')}
    for j, h in hits.items():                                                 # hits of the KNOWN list during the stream belong to the first (lowest) group that fits
        if j in used or abs(KF['phi'][j] - P[r[0]]) >= 0.05 or gen.ddist(KD[j], D[r[0]][None]).min() >= 0.05: continue
        used.add(j)
        for n, v in h.items(): c[n] += v
    n = int((S[r] == 'L').sum()); n = n or int(((gen.ddist(D[r[0]], D[S == 'L']) < 0.05) & (np.abs(P[S == 'L'] - P[r[0]]) < 0.05)).any()); T.append(dict(phi=round(float(P[r[0]]), 4), L=n, **c))          # a variant of a minimum of L counts as known
out = {}
for cut in (-22.5, -22.3, -22.1):
    for name, ns in (('random large loops', ('mix1', 'mix3')), ('random small loops', ('mix2',))):
        q = [t for t in T if t['phi'] < cut]; a = sum(t['L'] > 0 for t in q); b = sum(any(t[n] for n in ns) for t in q); ab = sum(t['L'] > 0 and any(t[n] for n in ns) for t in q); h = sum(t[n] for t in q for n in ns); once = sum(sum(t[n] for n in ns) == 1 for t in q)
        out['%s %.1f' % (name, cut)] = dict(list=a, sample=b, both=ab, only_sample=b - ab, hits=h, once=once, estimate=round((a + 1) * (b + 1) / (ab + 1) - 1, 1)); print(name, cut, out['%s %.1f' % (name, cut)])
json.dump(dict(cuts=out, minima=T[:80]), open(W + 'analysis/recapture2.json', 'w'), indent=1); [print(t) for t in T[:int(sys.argv[1]) if len(sys.argv) > 1 else 16]]
