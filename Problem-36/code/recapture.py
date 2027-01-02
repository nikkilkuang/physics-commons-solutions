"""how complete is the list of minima with two large loops in the landscape with the limit between small coils only?  Two samples that do not know of each other: (A) minima reached from the evolution runs, archives and closed designs of 31 Dec and 1 Jan
(runs/th_calib/semi1.npz, runs/sm_c*, sm_d*, sm_e*, sm_b*, sm_r*), (B) minima reached from random designs (runs/ss_skel* followed in runs/sm_k*).  -> analysis/recapture.json"""
import os, sys, glob, json
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, gather
W = '/workspace/'; X, P, S = [], [], []
for f in [W + 'runs/th_calib/semi1.npz'] + sorted(glob.glob(W + 'runs/sm_*/semi.npz')):
    z = np.load(f); w = z['why'] if 'why' in z.files else np.full(len(z['phi']), 3); k = (w > 0) & (z['phi'] < -21.5) & (z['viol'] < 3e-3); src = np.load(f.replace('semi.npz', 'pool.npz'))['src'].astype(str) if '/sm_k' in f else None
    X.append(z['x'][k]); P.append(z['phi'][k]); S += [('B' if 'ss_skel' in s else 'H') for s in src[k]] if src is not None else ['L' if '/sm_l' in f else 'A'] * int(k.sum())
X, P, S = np.concatenate(X), np.concatenate(P), np.array(S); m = gather.label(X) == '1,1 1,1 0,0 0,0'; X, P, S = X[m], P[m], S[m]; D = gen.desc(X); R = []
for i in np.argsort(P):
    for r in R:
        if abs(P[i] - P[r[0]]) < 0.03 and gen.ddist(D[i], D[r[0]][None]).min() < 0.06: r.append(i); break
    else: R.append([i])
out = {}
for cut in (-22.5, -22.3, -22.1):
    T = [r for r in R if P[r[0]] < cut]; a = sum((S[r] == 'A').any() for r in T); b = sum((S[r] == 'B').any() for r in T); ab = sum((S[r] == 'A').any() and (S[r] == 'B').any() for r in T); h = sum(not (S[r] == 'A').any() and not (S[r] == 'B').any() for r in T); hh = sum((S[r] == 'H').any() for r in T); ha = sum((S[r] == 'H').any() and (S[r] == 'A').any() for r in T); hits = int(sum((S[r] == 'B').sum() for r in T))
    out[str(cut)] = dict(known=len(T), A=int(a), B=int(b), both=int(ab), hops=int(hh), hops_and_A=int(ha), only_hops=int(h), hits_B=hits, estimate_AB=float(round((a + 1) * (b + 1) / (ab + 1) - 1, 1)), estimate_A_hops=float(round((a + 1) * (hh + 1) / (ha + 1) - 1, 1))); print(cut, out[str(cut)])
json.dump(out, open(W + 'analysis/recapture.json', 'w'), indent=1)
