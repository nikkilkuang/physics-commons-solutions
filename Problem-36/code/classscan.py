"""scan of ALL combinations of coil types in the ghost landscape (spacing limit off): N random starts per combination, racing inside each combination, the survivors are optimised for 300 iterations.
usage: CUDA_VISIBLE_DEVICES=g python classscan.py OUT N SEED [LIST.json]    -> OUT/scan.npz (x, F, combination of the start, combination at the end), OUT/table.txt      (default list: classtable.combos())"""
import os, sys, json, time
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, evo5, gen, classgen, classtable, fineclass, evo7
from evo5 import Pool, make_step, le
LIM = dict(M0=5.345, K0=5.24); PLAN = [(0, 20, 0.25), (20, 60, 0.34), (60, 100, 0.5), (100, 200, 0.5), (200, 300, 1.0)]                    # from, to iteration, share that goes on (within the combination)


def stage(Ps, step, jobs, a, b, log, t0):
    """jobs: list of x -> (F, x) after iteration b, starting the count at a"""
    n = len(jobs); F, X = np.full(n, np.inf), np.zeros((n, 399)); nx = 0; tp = time.time(); it = 0
    while True:
        for P in Ps:
            free = np.where(~P.busy)[0]; k = min(len(free), n - nx); P.load(free[:k], [(jobs[nx + q], dict(tr=[], job=nx + q, gh=True), a) for q in range(k)]); nx += k; P.busy.any() and P.dispatch(step)
        for P in Ps:
            if not P.flying: continue
            f = P.collect(); P.flying = False; it += evo5.CH * int(P.busy.sum()); done = np.where(P.busy & (P.its >= b))[0]
            if len(done):
                Xn = np.asarray(P.s['x'])
                for i in done: j = P.meta[i]['job']; F[j] = f[i] if np.isfinite(f[i]) and f[i] < 1e8 and np.isfinite(Xn[i]).all() else np.inf; X[j] = Xn[i]; P.busy[i] = False
        if time.time() - tp > 60: tp = time.time(); print('%.0f s  its %d-%d: %d of %d started, %.2f Mit' % (tp - t0, a, b, nx, n, it / 1e6), file=log, flush=True)
        if nx >= n and not any(P.busy.any() for P in Ps): return F, X, it


if __name__ == '__main__':
    out, N, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); os.makedirs(out, exist_ok=True); log = open(out + '/log.txt', 'a'); t0 = time.time(); C = json.load(open(sys.argv[4])) if len(sys.argv) > 4 else classtable.combos()
    print('start', time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), sys.argv, 'combinations', len(C), file=log, flush=True)
    EA, EB = le.Engine(ngk=256, nq=96, nphi=16, nth=36, ng=128, **LIM), le.Engine(ngk=512, nq=128, nphi=20, nth=48, ng=192, **LIM); As = [Pool(EA, 256) for _ in range(2)]; Bs = [Pool(EB, 192) for _ in range(2)]; sA, sB = make_step(EA), make_step(EB)
    ex = evo7.workers(6); nb = 32; J = [(c, nb, seed, k) for c in range(len(C)) for k in range(N // nb)]; R = list(ex.map(classgen.batch, [(C[c], n, seed, 1000 * c + k) for c, n, _, k in J], chunksize=4)); X = np.concatenate([r for r in R if len(r)]); K = np.concatenate([np.full(len(r), j[0]) for r, j in zip(R, J)]); tot = 0
    print('%.0f s: %d start designs' % (time.time() - t0, len(X)), file=log, flush=True); p = np.random.default_rng(seed).permutation(len(X)); X, K = X[p], K[p]
    for a, b, q in PLAN:
        F, X, it = stage(As if b <= 100 else Bs, sA if b <= 100 else sB, X, a, b, log, t0); tot += it; keep = []
        for c in range(len(C)): i = np.where((K == c) & np.isfinite(F))[0]; keep += list(i[np.argsort(F[i])][:int(np.ceil(q * len(i)))])
        X, K, F = X[keep], K[keep], F[keep]; print('%.0f s: iteration %d, %d designs go on, best %.3f, %.2f Mit so far' % (time.time() - t0, b, len(X), F.min(), tot / 1e6), file=log, flush=True)
    X = np.array([gen.canon(x)[0] for x in X]); L = np.array([fineclass.label(w) for w in fineclass.windings_fast(X)]); S = np.array([C[k] for k in K]); np.savez(out + '/scan.npz', x=X, F=F, start=S, end=L); T = []
    for c in C: i = np.where(S == c)[0]; j = np.where(L == c)[0]; T.append((min(F[i], default=0.0), float(np.median(np.sort(F[i])[:5])) if len(i) else 0.0, c, len(i), int((L[i] == c).sum()), min(F[j], default=0.0), len(j)))
    T.sort(); f = open(out + '/table.txt', 'w'); print('combination of the start          best F   median of best 5   finished   still in class   | best F of all designs that END in this class, number', file=f)
    for t in T: print('%-30s %8.3f %8.3f %6d %6d   | %8.3f %5d' % (t[2], t[0], t[1], t[3], t[4], t[5], t[6]), file=f)
    f.close(); print('finished %.0f s, %.2f Mit' % (time.time() - t0, tot / 1e6), file=log, flush=True)
