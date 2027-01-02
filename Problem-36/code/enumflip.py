"""systematic enumeration of the arrangements of the best ghost designs: all over/under combinations of the real crossings (angle > 20 degrees) of the large coils and their images.
K1: crossings closer than 0.11 m (all subsets), K2: further crossings up to DMAX (none or one of them flipped in addition).  Every combination is optimised at the true limits.
TWIN=1 (environment): in addition the two coils of a long parallel contact (the twin) change their relative position: exchanged (180 degrees), rolled by +-60, +-120 degrees.
SUB=1 (environment): instead all combinations of up to three crossings below DMAX, each with a random twin position (sampled down to CAP jobs per ghost design).
usage: enumflip.py OUT GMAP.npz N DMAX CAP [SKIP]   -> OUT/archive.npz (x, meta), printed table per ghost design; the first line of a ghost design is the unflipped design"""
import os, sys, json, time, itertools
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo11, evo5, gen, roll
from evo5 import Pool, make_step, le
out, gm, N, dmax, cap = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]); skip = int(sys.argv[6]) if len(sys.argv) > 6 else 0; os.makedirs(out, exist_ok=True)
z = np.load(gm); o = np.argsort(z['F'])[skip:skip + N]; XG, FG = z['x'][o], z['F'][o]; rng = np.random.default_rng(1); jobs = []; info = []
for g, x in enumerate(XG):
    c = x[:396].reshape(4, 3, 33); L = gen.lengths(x[None])[0]; ks = [k for k in gen.contacts(c, dmax) if k['ang'] > 20 and max(L[k['i']], L[k['j']]) > 5.0]; ks.sort(key=lambda k: k['d'])
    k1 = [k for k in ks if k['d'] < 0.11][:8]; k2 = [k for k in ks if k['d'] >= 0.11][:14]; J = []
    for r in range(len(k1) + 1):
        for s in itertools.combinations(range(len(k1)), r):
            for q in [None] + list(range(len(k2))): J.append((s, q))
    tw = [None]
    if os.environ.get('TWIN'):
        S = [z for z in roll.stretches(c, 0.13, 0.8)]
        if S: tw += [(S[0][1], S[0][2], S[0][3], a) for a in (180, 60, -60, 120, -120)]
    J = [(s, q, t) for t in tw for s, q in J if t is None or q is None]                 # far crossings only with the twin as it is
    if os.environ.get('SUB'):
        k1, k2 = ks[:26], []; J = [s for r in range(4) for s in itertools.combinations(range(len(k1)), r)]; J = [J[i] for i in rng.permutation(len(J))[:cap]]; J = [((), None, None)] + [(s, None, tw[rng.integers(len(tw))] if rng.random() < 0.6 else None) for s in J]
    if len(J) > cap: J = [J[0]] + [J[i] for i in 1 + rng.permutation(len(J) - 1)[:cap - 1]]
    info.append((len(k1), len(k2), len(J)))
    for s, q, t in J:
        d = c.copy() if t is None else roll.roll(c, t[0], t[1], t[2], np.pi * t[3] / 180, 0.1, relative=True)
        for k in [k1[i] for i in s] + ([k2[q]] if q is not None else []): d = gen.flip(d, k, 0.18 if k['d'] < 0.11 else 0.3, share=0.5)
        jobs.append((g, s, (q, t[3] if t else 0), np.r_[d.ravel(), x[396:]]))
print('ghost designs', len(XG), 'crossings (near, far, jobs):', info, 'jobs', len(jobs), flush=True)
E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); step = make_step(E); Ps = [Pool(E, 192) for _ in range(2)]; R = []; nx = 0; t0 = time.time(); tp = t0; nit = 0; perm = rng.permutation(len(jobs)); CUT = {60: -19.0, 100: -20.5, 150: -21.2, 200: -21.4}
while True:
    for P in Ps:
        free = np.where(~P.busy)[0]; k = min(len(free), len(jobs) - nx); P.load(free[:k], [(jobs[perm[nx + q]][-1], dict(tr=[], job=int(perm[nx + q])), 0) for q in range(k)]); nx += k; P.busy.any() and P.dispatch(step)
    for P in Ps:
        if not P.flying: continue
        f = P.collect(); P.flying = False; X = None
        for i in np.where(P.busy)[0]:
            it = int(P.its[i]); nit += evo5.CH
            if it >= 300 or f[i] > 1e8 or f[i] > CUT.get(it, 99):
                if it >= 200 and np.isfinite(f[i]) and f[i] < 1e8: X = np.asarray(P.s['x']) if X is None else X; R.append((P.meta[i]['job'], float(f[i]), X[i].copy()))
                P.busy[i] = False
    if time.time() - tp > 60: tp = time.time(); print('%.0f s started %d finished %d best %.3f  %.2f Mit' % (tp - t0, nx, len(R), min([r[1] for r in R] or [0]), nit / 1e6), flush=True)
    if nx >= len(jobs) and not any(P.busy.any() for P in Ps): break
F = np.array([r[1] for r in R]); X = np.array([r[2] for r in R]); T = evo11.code(X); g = np.array([jobs[r[0]][0] for r in R]); C = [gen.canon(x) for x in X]
np.savez(out + '/archive.npz', x=np.array([c[0] for c in C]), meta=json.dumps([dict(F=float(F[i]), src=out, counter=int(R[i][0]), niche='%s|%d' % (C[i][1], T[i]), g=int(g[i]), flips=[list(jobs[R[i][0]][1]), list(jobs[R[i][0]][2])], op='enum', fam='g%d' % g[i], par=[[gm, int(o[g[i]]), round(float(FG[g[i]]), 3)]]) for i in range(len(R))]))
print('finished %d of %d, %.0f s, %.2f Mit' % (len(R), len(jobs), time.time() - t0, nit / 1e6))
for q in range(len(XG)):
    s = np.where(g == q)[0]
    if not len(s): print('ghost %2d F_g %.2f: nothing below the cuts' % (q, FG[q])); continue
    s = s[np.argsort(F[s])]; b = {}
    for i in s: b.setdefault(T[i], i)
    print('ghost %2d F_g %.2f crossings %d/%d jobs %d finished %d arrangements %d: ' % ((q, FG[q]) + info[q] + (len(s), len(b))) + ' '.join('%.2f[%d.%03d%s]' % (F[i], T[i] // evo11.MOD, T[i] % 1000, '/%d' % jobs[R[i][0]][2][1] if jobs[R[i][0]][2][1] else '') for i in list(b.values())[:7]))
