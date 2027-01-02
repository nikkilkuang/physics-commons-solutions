"""start pool for semi-ghost descents from all designs that were ever converged at the full limits: semi_pool.py OUT.npz PHIMAX RHO [DONE.npz]
Reads the end designs of all deep runs (deep_*/fin, hop_*/min, gr_*/min, rc_*/min + fin, race_*/d, th_calib closings), evaluates them with deep.py at the full limits (one iteration), keeps admissible ones (violation < 3e-3) below PHIMAX,
drops those nearer than RHO (descriptor) to a better one of the same coil types and number of links, and those listed in DONE.    OUT: x, F (phi at the full limits), src"""
import os, sys, glob, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, deep, gen, gather
out, pmax, rho = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); X, S = [], []; W = '/workspace/'; os.chdir(W)
for f in sorted(glob.glob('runs/deep_*/fin_*.npz') + glob.glob('runs/rc_*/fin_*.npz') + glob.glob('runs/hop_*/min*.npz') + glob.glob('runs/hop_*/ref.npz') + glob.glob('runs/gr_*/min_*.npz') + glob.glob('runs/rc_*/min_*.npz') + glob.glob('runs/race_*/d_*.npz')
                + [W + 'runs/th_calib/' + n for n in ('twin1.npz', 'patient1.npz', 'patient2.npz', 'patient_new1.npz', 'close.npz', 'close_end.npz', 'semi_close1.npz', 'ref1.npz', 'early.npz')] + ['runs/closings/t1.npz', 'analysis/arr_seeds.npz', 'analysis/known_true.npz'] + glob.glob('runs/desc_*/*.npz')):
    try: x = np.load(f, allow_pickle=True)['x']
    except Exception as e: print('skipped', f, repr(e)[:80]); continue
    x = np.atleast_2d(x).astype(float)
    if x.shape[1] != 399: print('skipped', f, x.shape); continue
    f = os.path.relpath(f, W); X.append(x); S += ['%s:%d' % (f, i) for i in range(len(x))]
X, S = np.concatenate(X), np.array(S); ok = np.isfinite(X).all(1) & (np.abs(X[:, 396:]).max(1) < 4); X, S = X[ok], S[ok]; n = len(X); print(n, 'designs', flush=True); D = deep.Deep(); B = 128; P, V = np.full(n, 99.0), np.full(n, 9.0); t = time.time()
raw = 'runs/semi_s/closed_raw.npz'; done = os.path.exists(raw) and len(np.load(raw)['P']) == n
if done: q = np.load(raw); P, V = q['P'], q['V']
for b in range(0, 0 if done else n, B):
    q = np.arange(b, min(b + B, n)); r = np.r_[q, np.repeat(q[:1], B - len(q))]; T = D.init(X[r], np.full(B, D.lim['cc']), np.zeros(B)); T, H = D.run(T, 1); P[q] = np.nan_to_num(np.asarray(H['phi'][-1])[:len(q)], nan=99.0); V[q] = np.nan_to_num(np.asarray(H['viol'][-1])[:len(q)], nan=9.0)
    if (b // B) % 20 == 0: print('%d/%d  %.0f s' % (b + len(q), n, time.time() - t), flush=True)
np.savez(raw, P=P, V=V); k = np.where((V < 3e-3) & (P < pmax))[0]; k = k[np.argsort(P[k])]; print(len(k), 'admissible below', pmax, 'best', np.round(P[k][:3], 4)); E = np.concatenate([gen.desc(X[k][i:i + 4000]) for i in range(0, len(k), 4000)])
import linkgpu; Y = X[k]; C = np.concatenate([np.asarray(linkgpu.complexity(np.concatenate([Y[i:i + 512], np.repeat(Y[:1], max(0, 512 - len(Y[i:i + 512])), 0)])))[:len(Y[i:i + 512])] for i in range(0, len(Y), 512)]).astype(int); G = np.array(['%s|%d' % (a, c) for a, c in zip(gather.label(X[k]), C)]); keep = []              # designs of different coil types or with a different number of links stay apart
for g in sorted(set(G)): j = np.where(G == g)[0]; keep += j[gather.unique(E[j], rho, gather.PM)].tolist()
old = set(np.load(sys.argv[4])['src'].tolist()) if len(sys.argv) > 4 else set(); keep = [i for i in sorted(keep) if S[k[i]] not in old]; G = G[keep]; k = k[keep]
np.savez(out, x=X[k], F=P[k], viol=V[k], src=S[k], group=G); print(len(k), 'different designs ->', out, 'quantiles', np.round(np.quantile(P[k], [0, 0.1, 0.5, 0.9, 1]), 2))
