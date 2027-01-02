"""which minima of the semi-ghost landscape does the systematic scan reach?  (runs/ss_skel*, runs/sm_k*)  table of hits per minimum, share of hits in minima that were unknown before, Good-Turing estimate  -> analysis/skel_stat.json"""
import os, sys, glob, json
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen
W = '/workspace/'; X, P, S, O, K = [], [], [], [], []
for f in [W + 'runs/th_calib/semi1.npz'] + sorted(glob.glob(W + 'runs/sm_*/semi.npz')):
    z = np.load(f); w = z['why'] if 'why' in z.files else np.full(len(z['phi']), 3); k = np.where((w > 0) & (z['phi'] < -21.0) & (z['viol'] < 3e-3))[0]; X.append(z['x'][k]); P.append(z['phi'][k]); scan = '/sm_k' in f; O += [scan] * len(k); S += (z['src'][k].tolist() if 'src' in z.files else ['-'] * len(k))
X, P, O, S = np.concatenate(X), np.concatenate(P), np.array(O), np.array(S); D = gen.desc(X); R = []
for i in np.argsort(P):
    for r in R:
        if abs(P[i] - P[r[0]]) < 0.03 and gen.ddist(D[i], D[r[0]][None]).min() < 0.06: r.append(i); break
    else: R.append([i])
T = [dict(phi=round(float(P[r[0]]), 4), J=float(np.exp(P[r[0]])), scan=int(O[r].sum()), other=int((~O[r]).sum()), first=str(S[r[0]])) for r in R]; n = {}
for f in sorted(glob.glob(W + 'runs/ss_skel*/log.jsonl') + glob.glob(W + 'runs/ss_hop*/log.jsonl')):                     # the counters restart at every restart of a stream: sum of the last line of every segment
    a = [json.loads(l) for l in open(f) if l.strip()]; e = [a[i] for i in range(len(a)) if i + 1 == len(a) or a[i + 1]['t'] < a[i]['t']]; n[os.path.basename(os.path.dirname(f))] = dict(designs=sum(q['done'] for q in e), known=sum(q['died'].get('k', 0) for q in e), passed=sum(q['passed'] for q in e), seconds=sum(q['t'] for q in e))
for cut in (-22.5, -22.3, -22.0, -21.8): q = [t for t in T if t['phi'] < cut and t['scan']]; h = sum(t['scan'] for t in q); print('below %.1f: %d hits in %d minima, %d hits in minima that only the scan has found, %d minima hit once (Good-Turing: %.0f %% of the next hits would be new); minima known from other runs that the scan has not reached: %d' % (cut, h, len(q), sum(t['scan'] for t in q if not t['other']), sum(t['scan'] == 1 for t in q), 100 * sum(t['scan'] == 1 for t in q) / max(h, 1), sum(t['phi'] < cut and not t['scan'] for t in T)))
print('designs of the scan', n); json.dump(dict(designs=n, minima=T), open(W + 'analysis/skel_stat.json', 'w'), indent=1)
for t in T[:int(sys.argv[1]) if len(sys.argv) > 1 else 24]: print('%.3f  J %.2e  hits: scan %d, other runs %d   %s' % (t['phi'], t['J'], t['scan'], t['other'], t['first']))
