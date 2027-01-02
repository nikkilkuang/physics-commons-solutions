"""versions of given designs in which all pairs of coils have link number zero (NOT sufficient for unlinked coils, see code/splittest.py), directed version of unlink_enum.py.  For every design all crossings below 0.6 m are flipped one at a time and the change of the 36 link numbers is measured; then the
cheapest sets of flips are built that undo every link, and those start designs in which no two of the sixteen coils are linked are optimised at the true limits.
usage: unlink2.py OUT FMAX RHO NKEEP SEED FILE.npz...   (designs with F < FMAX whose coils all wind an even number of times around the machine axis - others can never be unlinked - thinned to descriptor
distance RHO within the same set of link numbers; at most NKEEP starts per design)  -> OUT/archive.npz"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo11, evo5, gen, linkgpu, fineclass
from evo5 import Pool, make_step, le
import unlink2work, evo7
tot = lambda X: np.abs(linkgpu.links(X)).sum(1) if len(X) else np.zeros(0, int)              # evo11 replaces linkgpu.complexity by a code of the arrangement, so it is not used here
CUT = {60: -16.0, 100: -18.0, 150: -19.0, 200: -19.4}


if __name__ == '__main__':
    out, fmax, rho, nk, seed = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); os.makedirs(out, exist_ok=True); X, F, S = [], [], []; t0 = time.time()
    for f in sys.argv[6:]:
        z = np.load(f); x = z['x']; g = z['F'] if 'F' in z.files else np.array([m['F'] for m in json.loads(str(z['meta']))]); k = np.isfinite(g) & (g < fmax) & np.isfinite(x).all(1); W = fineclass.windings(x[k]) if k.any() else np.zeros((0, 4, 2), int); e = (W[:, :, 1] % 2 == 0).all(1)
        i = np.where(k)[0][e]; X.append(x[i]); F.append(g[i]); S += [(os.path.relpath(f, '/workspace'), int(j)) for j in i]; print(f, 'below FMAX', k.sum(), 'even windings', e.sum(), flush=True)
    X, F = np.concatenate(X), np.concatenate(F); L = linkgpu.links(X); C = evo11.code(X); D = gen.desc(X); keep = []; by = {}
    for i in np.argsort(F):
        q = by.setdefault(int(C[i]), [])
        if q and gen.ddist(D[i], D[q]).min() < rho: continue
        q.append(i); keep.append(i)
    print('distinct designs', len(keep), 'in', len(by), 'arrangements; T =', np.unique(np.abs(L[keep]).sum(1), return_counts=True), '%.0f s' % (time.time() - t0), flush=True)
    ex = evo7.workers(6); jobs = []; nz = 0; R1 = list(ex.map(unlink2work.singles, [(X[i], 0.6, 44) for i in keep], chunksize=8)); n = [len(r[0]) for r in R1]; LS = linkgpu.links(np.concatenate([r[1] for r in R1])); off = np.r_[0, np.cumsum(n)]; zero = np.zeros(36, int)
    print('single flips', off[-1], '%.0f s' % (time.time() - t0), flush=True)
    R2 = list(ex.map(unlink2work.combos, [(X[i], R1[a][0], L[i], LS[off[a]:off[a + 1]] - L[i], zero, nk, [seed, a]) for a, i in enumerate(keep)], chunksize=8))
    for a, (V, inf) in enumerate(R2):
        if not len(V): continue
        T = tot(V); k = np.where(T == 0)[0][:nk]; nz += len(k) > 0; jobs += [(a, V[j], inf[j]) for j in k]
    print('starts', len(jobs), 'from', nz, 'designs, %.0f s' % (time.time() - t0), flush=True); E = le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, M0=5.345, K0=5.24); step = make_step(E); Ps = [Pool(E, 192) for _ in range(2)]; R = []; nx = 0; tp = time.time(); nit = 0; nl = 0
    while True:
        for P in Ps:
            free = np.where(~P.busy)[0]; k = min(len(free), len(jobs) - nx); P.load(free[:k], [(jobs[nx + q][1], dict(tr=[], job=nx + q), 0) for q in range(k)]); nx += k; P.busy.any() and P.dispatch(step)
        for P in Ps:
            if not P.flying: continue
            f = P.collect(); P.flying = False; Xn = None; late = np.where(P.busy & np.isin(P.its, (100, 200)) & (f < 1e8))[0]; lk = {}
            if len(late): Xn = np.asarray(P.s['x']); lk = dict(zip(late, tot(Xn[late])))
            for i in np.where(P.busy)[0]:
                it = int(P.its[i]); nit += evo5.CH
                if lk.get(i, 0) > 0: P.busy[i] = False; nl += 1; continue
                if it >= 300 or f[i] > 1e8 or f[i] > CUT.get(it, 99):
                    if it >= 200 and np.isfinite(f[i]) and f[i] < 1e8: Xn = np.asarray(P.s['x']) if Xn is None else Xn; R.append((P.meta[i]['job'], float(f[i]), Xn[i].copy()))
                    P.busy[i] = False
        if time.time() - tp > 60: tp = time.time(); print('%.0f s started %d finished %d linked again %d best %.3f  %.2f Mit' % (tp - t0, nx, len(R), nl, min([r[1] for r in R] or [0]), nit / 1e6), flush=True)
        if nx >= len(jobs) and not any(P.busy.any() for P in Ps): break
    F1 = np.array([r[1] for r in R]); X1 = np.array([gen.canon(r[2])[0] for r in R]); T = tot(X1); k = np.where(T == 0)[0]; k = k[np.argsort(F1[k])]; W = fineclass.windings(X1[k]); src = [keep[jobs[r[0]][0]] for r in R]
    np.savez(out + '/archive.npz', x=X1[k], meta=json.dumps([dict(F=float(F1[i]), src=out, counter=int(R[i][0]), niche='%s|0' % gen.canon(X1[i])[1], op='unlink2', fam='u', par=[[S[src[i]][0], S[src[i]][1], round(float(F[src[i]]), 3)]]) for i in k]))
    print('finished %d, unlinked %d, %.0f s, %.2f Mit' % (len(R), len(k), time.time() - t0, nit / 1e6)); D1 = gen.desc(X1[k]); seen = []
    for a, i in enumerate(k):
        if seen and gen.ddist(D1[a], D1[seen]).min() < 0.3: continue
        seen.append(a); j = src[i]; print('F %.3f %s lengths %s cur %s  from F %.2f T %d (%s flips %s)' % (F1[i], fineclass.label(W[a]), np.round(np.sort(D1[a][:, 0])[::-1], 2), np.round(np.r_[1, X1[i][396:]], 2), F[j], np.abs(L[j]).sum(), S[j][0], jobs[R[i][0]][2]))
        if len(seen) >= 30: break
