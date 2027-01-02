"""intensive restoration: every ghost funnel (coil-coil limit switched off) is taken back to the true limits many times, after random changes of the relative position of its coils
(rolls of long contacts, flips of crossings, noise).  usage: restore2.py OUT SEED FGMAX NVAR MAP.npz[,MAP2.npz]   (MAP: output of ghostmap.py: xg/Fg relaxed designs, xc/Fc exported ghost designs)
-> OUT/archive.npz (best distinct true designs, meta: cluster), OUT/export_00001.npz (the best KEEP distinct designs of every cluster, founders for evo8 'ghost')"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen, linkgpu, roll
from evo5 import Pool, make_step, le
out, seed, fmax, nv = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]); KEEP = int(os.environ.get('KEEP', 12)); os.makedirs(out, exist_ok=True); X, F = [], []
for f in sys.argv[5].split(','):
    z = np.load(f)
    if 'xg' in z: X += [z['xg'], z['xc']]; F += [z['Fg'], z['Fc']]
    else: X.append(z['x']); F.append(z['F'] if 'F' in z else np.array([m['F'] for m in json.loads(str(z['meta']))]))                    # any file of designs (code/elite.py)
X, F = np.concatenate(X), np.concatenate(F); D = gen.desc(X); left = np.argsort(F).tolist(); C = []
while left and F[left[0]] < fmax: i = left[0]; d = gen.ddist(D[i], D[left]); left = [j for j, v in zip(left, d) if v >= 0.2]; C.append(i)
rng = np.random.default_rng(seed); jobs = []
def variant(x, kind):
    c = x[:396].reshape(4, 3, 33).copy(); cur = x[396:].copy()
    if kind in ('roll', 'roll2', 'rollflip'):
        for _ in range(2 if kind == 'roll2' else 1): e = roll.random_roll(rng, c); c = c if e is None else e
    if kind in ('flip', 'rollflip'):
        for _ in range(int(rng.integers(1, 4))):
            ks = gen.contacts(c, 0.12); ks = [k for k in ks if k['ang'] > 15] or ks
            if ks: c = gen.flip(c, ks[rng.integers(len(ks))], float(rng.choice([0.1, 0.18, 0.3])), share=float(rng.choice([0.0, 0.5, 1.0])))
    if kind == 'noise': a = float(rng.choice([0.01, 0.02, 0.04, 0.07])); c = np.array([gen.noise(rng, ci, a, 9, 1.0) for ci in c])
    if kind == 'rigid': i = rng.integers(4); c[i] = gen.rigid(rng, c[i], float(rng.choice([0.03, 0.08])), float(rng.choice([0.05, 0.15])))
    return np.r_[c.ravel(), cur]
KINDS = ['roll', 'roll2', 'rollflip', 'flip', 'noise', 'rigid']; P_ = [0.3, 0.2, 0.15, 0.1, 0.15, 0.1]
for r in range(nv):
    for q, i in enumerate(C): kind = 'plain' if r == 0 else str(rng.choice(KINDS, p=P_)); jobs.append((q, kind, variant(X[i], kind) if r else X[i]))
E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); step = make_step(E); Ps = [Pool(E, 192) for _ in range(2)]; R = []; nx = 0; t0 = time.time()
while True:
    for P in Ps:
        free = np.where(~P.busy)[0]; k = min(len(free), len(jobs) - nx); P.load(free[:k], [(jobs[nx + q][-1], dict(tr=[], job=nx + q), 0) for q in range(k)]); nx += k; P.busy.any() and P.dispatch(step)
    for P in Ps:
        if not P.flying: continue
        f = P.collect(); P.flying = False; XX = None
        for i in np.where(P.busy)[0]:
            if P.its[i] >= 300 or f[i] > 1e8 or (P.its[i] == 100 and f[i] > F[C[jobs[P.meta[i]['job']][0]]] + 4.0):
                if P.its[i] >= 300 and np.isfinite(f[i]): XX = np.asarray(P.s['x']) if XX is None else XX; R.append((P.meta[i]['job'], float(f[i]), XX[i].copy()))
                P.busy[i] = False
    if nx >= len(jobs) and not any(P.busy.any() for P in Ps): break
FR = np.array([r[1] for r in R]); q = np.array([jobs[r[0]][0] for r in R]); kd = np.array([jobs[r[0]][1] for r in R]); XR = np.array([r[2] for r in R]); DR = gen.desc(XR); fg = F[C][q]; print('clusters %d, jobs %d, finished %d, %.0f s' % (len(C), len(jobs), len(R), time.time() - t0)); keep = []
for k in range(len(C)):
    s = np.where(q == k)[0]; s = s[np.argsort(FR[s])]; u = []
    for j in s:
        if not u or gen.ddist(DR[j], DR[u]).min() > 0.05 or FR[j] < FR[u].min() - 0.3: u.append(j)
        if len(u) >= KEEP: break
    keep += u
    if len(s): print('ghost %2d F_g %.2f lengths %s  n %3d  best restored %s  median %.2f  kinds %s' % (k, F[C[k]], np.round(np.sort(D[C[k]][:, 0])[::-1], 2), len(s), np.round(FR[u][:5], 2), np.median(FR[s]), kd[u][:5].tolist()))
for k in ['plain'] + KINDS: s = kd == k; print('  %-8s n %4d finished %.2f of started; price: 2%% %.2f 10%% %.2f 50%% %.2f' % ((k, s.sum(), s.sum() / max(1, sum(j[1] == k for j in jobs))) + tuple(np.quantile((FR - fg)[s], [0.02, 0.1, 0.5]))))
T = linkgpu.complexity(XR[keep]); G = [gen.canon(x) for x in XR[keep]]; meta = [dict(F=float(FR[j]), J=0.0, op='restore', fam=str(kd[j]), par=[[sys.argv[5], int(C[q[j]]), round(float(fg[j]), 3)]], src=out, counter=int(R[j][0]), niche='%s|%d' % (G[n][1], T[n]), cluster=int(q[j]), clan=int(q[j]), rung=0) for n, j in enumerate(keep)]
for nme in ('archive.npz', 'export_00001.npz'): np.savez(out + '/' + nme, x=np.array([g[0] for g in G]), meta=json.dumps(meta))
