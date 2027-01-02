"""collect designs of all search runs for deep descents: gather.py OUT.npz MODE FMAX RHO     MODE: ghost (coil-coil limit off) | true (limit on)
From every run, clan (or family) and mode the best design and up to NALT further ones that differ by more than 0.1 in the descriptor of gen.desc; then duplicates (distance below RHO) are dropped over all
runs in the order of the merit F.   RUNS=runs/<name> takes one run only.   Output: x, F, group (coil types), src ('runs/<run>:<counter>')"""
import os, sys, json, glob
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '4')
os.environ['JAX_PLATFORMS'] = 'cpu'; W = '/workspace/'; sys.path.insert(0, W + 'code')
import numpy as np, gen
import numba as nb
NALT = int(os.environ.get('NALT', '3')); PM = np.array(gen.PERMS)


@nb.njit(cache=True)
def unique(D, rho, PM):
    """greedy selection in the given order: a design is kept if its distance (max norm, best permutation of the coils) from all kept ones is at least rho"""
    n, _, q = D.shape; K = np.empty(n, np.int64); m = 0
    for i in range(n):
        new = True
        for a in range(m - 1, -1, -1):
            E = D[K[a]]
            for p in range(len(PM)):
                ok = True
                for u in range(4):
                    for v in range(q):
                        if abs(E[PM[p, u], v] - D[i, u, v]) >= rho: ok = False; break
                    if not ok: break
                if ok: new = False; break
            if not new: break
        if new: K[m] = i; m += 1
    return K[:m]


def label(X):
    """coil types: |turns around the plasma|, |turns around the machine axis| of every coil, sorted"""
    out = []; Q = gen.F0[::2]
    for x in X:
        g = np.swapaxes(x[:396].reshape(4, 3, 33) @ Q.T, 1, 2); p = np.abs(np.round(gen.linking(g, gen.AXC))).astype(int); a = np.unwrap(np.arctan2(g[:, :, 1], g[:, :, 0]), axis=1); a = np.concatenate([a, np.arctan2(g[:, :1, 1], g[:, :1, 0])], 1); a = np.unwrap(a, axis=1); q = np.abs(np.round((a[:, -1] - a[:, 0]) / (2 * np.pi))).astype(int); out.append(' '.join(sorted(('%d,%d' % v for v in zip(p, q)), reverse=True)))
    return np.array(out)


def main():
    out, mode, fmax, rho = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]); best = {}; n = 0
    for f in sorted(glob.glob(W + os.environ.get('RUNS', 'runs/*') + '/shard_*.npz')):
        run = os.path.relpath(os.path.dirname(f), W)
        try: z = np.load(f); R = json.loads(str(z['rows'])); X = z['x']
        except Exception as e: print('skipped', f, e); continue
        for r, x in zip(R, X):
            gh = bool(r.get('gh', 'ghost' in run)); n += 1
            if gh != (mode == 'ghost') or not np.isfinite(r['F']) or r['F'] > fmax: continue
            k = (run, r.get('clan', r.get('fam')) if not isinstance(r.get('fam'), str) or 'clan' in r else r.get('niche'), gh); L = best.setdefault(k, []); L.append((r['F'], r['counter'], x))
            if len(L) > 60: L.sort(key=lambda a: a[0]); del L[30:]
    print(n, 'rows,', len(best), 'groups', flush=True); A = []
    for k, L in best.items():
        L.sort(key=lambda a: a[0]); D = gen.desc(np.array([a[2] for a in L])); keep = [0]
        for i in range(1, len(L)):
            if len(keep) > NALT: break
            if gen.ddist(D[i], D[np.array(keep)]).min() > 0.1: keep.append(i)
        A += [(L[i][0], '%s:%d' % (k[0], L[i][1]), L[i][2], D[i]) for i in keep]
    A.sort(key=lambda a: a[0]); print(len(A), 'designs before the removal of duplicates', flush=True); D = np.array([a[3] for a in A]); keep = unique(D, rho, PM)
    X = np.array([A[i][2] for i in keep]); F = np.array([A[i][0] for i in keep]); g = label(X); np.savez(out, x=X, F=F, group=g, src=np.array([A[i][1] for i in keep])); import collections; c = collections.Counter(g); print(len(keep), 'designs'); [print('  %-24s %5d  best F %.2f' % (l, k, F[g == l].min())) for l, k in c.most_common(40)]


if __name__ == '__main__': main()
