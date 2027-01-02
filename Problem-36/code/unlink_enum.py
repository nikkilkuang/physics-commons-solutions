"""versions of ghost designs with link number zero for all pairs (NOT sufficient for unlinked coils, see code/splittest.py): random flips of up to 6 crossings (and rolls of long contacts) are drawn, only start designs in which NO two of the sixteen coils are linked are kept, and these are
optimised at the true limits.   usage: unlink_enum.py OUT GMAP.npz FMAX NDRAW NKEEP SEED   (NDRAW draws and at most NKEEP optimised starts per ghost design)  -> OUT/archive.npz"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo11, evo5, gen, roll
from evo5 import Pool, make_step, le
import unlinkwork, evo7


if __name__ == '__main__':
    out, gm, fmax, nd, nk, seed = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]); os.makedirs(out, exist_ok=True); X, F = [], []
    for f in gm.split(','): z = np.load(f); X.append(z['x']); F.append(z['F'] if 'F' in z.files else np.array([m['F'] for m in json.loads(str(z['meta']))]))
    X, F = np.concatenate(X), np.concatenate(F); o = [i for i in np.argsort(F) if F[i] < fmax and np.isfinite(X[i]).all()]; XG, FG = X[o], F[o]; t0 = time.time(); print('ghost designs', len(o), flush=True)
    evo11.code(XG[:1]); ex = evo7.workers(6); jobs = []; nz = 0                      # the GPU client must exist before the environment is changed for the workers (NumPy only)
    for g, V in enumerate(ex.map(unlinkwork.draw, [(x, nd, [seed, i]) for i, x in enumerate(XG)], chunksize=4)):
        T = evo11.code(V) // evo11.MOD; k = np.where(T == 0)[0]; nz += len(k) > 0; jobs += [(g, V[i]) for i in k[:nk]]
        if g % 200 == 199: print('%.0f s: %d ghost designs, %d with unlinked versions, %d starts' % (time.time() - t0, g + 1, nz, len(jobs)), flush=True)
    print('starts', len(jobs), 'from', nz, 'ghost designs, %.0f s' % (time.time() - t0), flush=True); E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); step = make_step(E); Ps = [Pool(E, 192) for _ in range(2)]; R = []; nx = 0; tp = time.time(); nit = 0
    CUT = {60: -16.5, 100: -18.3, 150: -19.0, 200: -19.4}
    while True:
        for P in Ps:
            free = np.where(~P.busy)[0]; k = min(len(free), len(jobs) - nx); P.load(free[:k], [(jobs[nx + q][-1], dict(tr=[], job=nx + q), 0) for q in range(k)]); nx += k; P.busy.any() and P.dispatch(step)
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
    F = np.array([r[1] for r in R]); X = np.array([r[2] for r in R]); T = evo11.code(X); C = [gen.canon(x) for x in X]; k = np.where(T // evo11.MOD == 0)[0]; k = k[np.argsort(F[k])]
    np.savez(out + '/archive.npz', x=np.array([C[i][0] for i in k]), meta=json.dumps([dict(F=float(F[i]), src=out, counter=int(R[i][0]), niche='%s|%d' % (C[i][1], T[i]), op='unlink', fam='g%d' % jobs[R[i][0]][0], par=[[gm, int(o[jobs[R[i][0]][0]]), round(float(FG[jobs[R[i][0]][0]]), 3)]]) for i in k]))
    print('finished %d, unlinked %d, %.0f s, %.2f Mit' % (len(R), len(k), time.time() - t0, nit / 1e6)); D = gen.desc(np.array([C[i][0] for i in k])); seen = []
    for a, i in enumerate(k):
        if seen and gen.ddist(D[a], D[seen]).min() < 0.3: continue
        seen.append(a); print('F %.3f %s lengths %s cur %s  ghost F_g %.2f' % (F[i], C[i][1], np.round(np.sort(D[a][:, 0])[::-1], 2), np.round(np.r_[1, C[i][0][396:]], 2), FG[jobs[R[i][0]][0]]))
        if len(seen) >= 25: break
