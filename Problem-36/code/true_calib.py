"""calibration of the coarse filter at the true limits: children of closed designs -> prelm (ghost=False) -> deep.py at the full limits without any cuts:  true_calib.py OUT.npz SEED NCHILD N1 N2"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); os.environ['TRUE'] = '1'; os.environ.setdefault('POOLP', '0.0')
import numpy as np, ghosthop, deep, time, collections, prelm
out, seed, m, n1, n2 = sys.argv[1], *map(int, sys.argv[2:6]); H = ghosthop.Hop(seed, 0, ['runs/th_seed'], 'runs/deep_e/pool.npz'); print('%d parents, %d families, lowest %s' % (len(H.X), len(H.F), np.round(sorted(H.P)[:6], 3)), flush=True)
t = time.time(); C = [H.make(i) for i in range(m)]; X = np.array([c[0] for c in C]); K = [c[1].split()[2] for c in C]; ok = np.isfinite(X).all(1); print('%.0f ms per child' % (1e3 * (time.time() - t) / m), flush=True); P = prelm.PreLM(256); P.run(X[:256], False, (n1, n2)); t = time.time()
R = [P.run(X[i:i + 256], False, (n1, n2)) for i in range(0, m, 256)]; print('%.1f ms per design' % (1e3 * (time.time() - t) / m), flush=True); Y = np.concatenate([r[0] for r in R]); F = np.concatenate([r[1] for r in R]); F[~ok] = 99; A = collections.defaultdict(list); [A[s].append(f) for s, f in zip(K, F)]
for s in A: print('%-6s %4d  F quartiles %s best %.2f' % (s, len(A[s]), np.round(np.percentile(A[s], [25, 50, 75]), 1), min(A[s])))
o = np.argsort(F); print('F percentiles', np.round(np.percentile(F, [0, 5, 10, 20, 30, 50, 70, 90]), 2)); pick = np.r_[o[:m // 4:m // 256], o[m // 4:m // 2:m // 128], o[m // 2:int(m * 0.9):m // 64]][:128]; D = deep.Deep(); S = D.init(Y[pick], 0.095, 0.0); T = [F[pick]]; t = time.time()
for k in range(20): S, Q = D.run(S, 50); T.append(np.asarray(Q['phi'][-1])); print(50 * (k + 1), np.round(np.percentile(T[-1], [0, 10, 25, 50, 75]), 2), '%.0f s' % (time.time() - t), flush=True)
np.savez(out, T=np.array(T), x=np.asarray(S['x']), x0=Y[pick], kind=np.array([K[i] for i in pick]), F=F, K=np.array(K), src=np.array([C[i][1] for i in pick]))
