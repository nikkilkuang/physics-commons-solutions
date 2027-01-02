"""ghost designs (optimised without a coil-coil spacing limit) -> designs that respect the true limits: every ghost design is perturbed at random many times, which draws the
sense of all near crossings (the braid topology) anew, and is optimised with the true limits.
usage: CUDA_VISIBLE_DEVICES=g python restore.py OUT SEED NFUNNELS NCHILD GHOST.npz[:xkey:Fkey] ...   -> OUT/archive.npz (format of evo6: x, meta) and a table"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen, linkgpu
from evo5 import Pool, make_step, le
out, seed, nf, nc = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); os.makedirs(out, exist_ok=True); XG, FG, SG = [], [], []
for a in sys.argv[5:]:
    p = a.split(':'); z = np.load(p[0])
    if len(p) == 3: x, f = z[p[1]], z[p[2]]
    else: M = json.loads(str(z['meta'])); x, f = z['x'], np.array([m['F'] for m in M])
    XG.append(x); FG.append(f); SG += [(p[0], i) for i in range(len(x))]
XG, FG = np.concatenate(XG), np.concatenate(FG); D = gen.desc(XG); keep = []
for i in np.argsort(FG):
    if not keep or gen.ddist(D[i], D[keep]).min() > 0.25: keep.append(i)
    if len(keep) >= nf: break
rng = np.random.default_rng(seed); jobs = []
for r in range(nc):                                                          # round robin, so that a stopped run is still balanced
    for q, i in enumerate(keep):
        x = XG[i]; amp = float(rng.choice([0.0, 0.01, 0.02, 0.04, 0.07])) if r else 0.0; c = x[:396].reshape(4, 3, 33); c = np.array([gen.noise(rng, ci, amp, 9, 1.0) for ci in c]) if amp else c; jobs.append((q, amp, np.r_[c.ravel(), x[396:]]))
true = dict(M0=5.345, K0=5.24); E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, **true); step = make_step(E); B = 192; Ps = [Pool(E, B) for _ in range(2)]; R = []; t0 = tl = time.time(); nx = 0
def fill(P):
    global nx
    free = np.where(~P.busy)[0]; k = min(len(free), len(jobs) - nx); P.load(free[:k], [(jobs[nx + a][2], dict(tr=[], job=nx + a), 0) for a in range(k)]); nx += k
while True:
    for P in Ps: fill(P); P.busy.any() and P.dispatch(step)
    for P in Ps:
        if not P.flying: continue
        F = P.collect(); P.flying = False; its = P.its; X = None
        for i in np.where(P.busy)[0]:
            if (its[i] == 100 and F[i] > FG[keep[jobs[P.meta[i]['job']][0]]] + 4.0) or F[i] > 1e8: P.busy[i] = False
            elif its[i] >= 300:
                if X is None: X = np.asarray(P.s['x'])
                R.append((jobs[P.meta[i]['job']][0], jobs[P.meta[i]['job']][1], float(F[i]), X[i].copy())); P.busy[i] = False
    done = nx >= len(jobs) and not any(P.busy.any() for P in Ps)
    if time.time() - tl > 120 or done:
        tl = time.time(); XR = np.array([r[3] for r in R]); T = linkgpu.complexity(XR); C = [gen.canon(x) for x in XR]; FR = np.array([r[2] for r in R]); o = np.argsort(FR)
        meta = [dict(F=R[i][2], J=0.0, op='restore', fam='restore', par=[[SG[keep[R[i][0]]][0], int(SG[keep[R[i][0]]][1]), round(float(FG[keep[R[i][0]]]), 3)]], src=out, counter=int(i), niche='%s|%d' % (C[i][1], T[i])) for i in o]
        np.savez(out + '/tmp.npz', x=np.array([C[i][0] for i in o]), meta=json.dumps(meta)); os.replace(out + '/tmp.npz', out + '/archive.npz'); print(time.strftime('%H:%M:%S', time.gmtime()), 'started', nx, 'of', len(jobs), 'finished', len(R), 'best', np.round(FR[o[:6]], 3), flush=True)
    if done: break
print('%.0f s' % (time.time() - t0)); q = np.array([r[0] for r in R]); am = np.array([r[1] for r in R])
for k, i in enumerate(keep):
    f = np.sort(FR[q == k]); s = np.where(q == k)[0]
    if len(f): print('ghost %2d F %.2f lengths %s  restored n %4d best %s  median %.2f  T of best %s amp of best %s' % (k, FG[i], np.round(np.sort(D[i][:, 0])[::-1], 2), len(f), np.round(f[:4], 2), np.median(f), T[s[np.argsort(FR[s])[:4]]].tolist(), am[s[np.argsort(FR[s])[:4]]].tolist()))
print('by amplitude (best 5% level of F - F ghost):', {float(a): round(float(np.quantile(FR[am == a] - FG[np.array(keep)[q[am == a]]], 0.05)), 2) for a in np.unique(am)})
