"""slow closings with every relative position of the two coils that lie closest to each other, for every family of ghost minima.  The side of each crossing was enumerated for all families (ghostramp.py, patient.py); coils that run
side by side have no crossing, and their relative position had been enumerated only for the best family (homotopy_test.py).
CUDA_VISIBLE_DEVICES=g python twin_closings.py OUT.npz NMIN NPOS SHIFT NR N1 KEEP N2 DIR[,DIR]
For each of the NMIN best different ghost minima of a family: the NPOS pairs of coils with the longest stretch of small distance; the shorter coil of the pair is moved as a whole by SHIFT (m) to one of six sides (towards the plasma and away
from it, both toroidal and both poloidal directions; 0: not moved), combined with the crossings as they are and each of them led past on the other side.  N1 iterations for all (limit closed slowly over NR), then the KEEP best of every family
go on to N2 iterations.  DIR: further directories with new ghost minima (each group of them counts as a family of its own)."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, deep, ghosthop, ghostramp as gr, gen, starts
B = int(os.environ.get('B', '128')); K = np.load('/workspace/runs/tabu_r_known.npz', allow_pickle=True)


def pairs(c, dmax=0.10):
    """(length of the stretch with distance below dmax, i, j, image) of all pairs of different coils of the file, longest first"""
    P = np.einsum('iak,qk->iqa', c, gen.F0); ds = gen.lengths(np.r_[c.ravel(), np.ones(3)][None])[0] / gen.N; out = []
    for i in range(4):
        for j in range(i + 1, 4):
            for G in range(4): d = np.sqrt(((P[i][:, None] - (P[j] * gen.T4[G])[None]) ** 2).sum(-1)).min(1); n = (d < dmax).sum() * ds[i]; out.append((float(n), i, j, G))
    return sorted(out, reverse=True)


def sides(c, i):
    """unit vectors: away from the plasma axis, toroidal, poloidal at the centre of coil i"""
    m = c[i][:, 0]; ph = np.arctan2(m[1], m[0]); a = starts._axis(ph); n = m - a; t = np.array([-np.sin(ph), np.cos(ph), 0.0]); n = n - (n @ t) * t; n /= max(np.linalg.norm(n), 1e-9); return n, t, np.cross(n, t)


if __name__ == '__main__':
    out, nmin, npos, sh, NR, N1, keep, N2 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), *(int(v) for v in sys.argv[5:9]); X, P, F = list(K['x']), list(K['phi']), list(K['fam']); nf = max(F) + 1
    if len(sys.argv) > 9:
        Y, Q, _ = ghosthop.load(sys.argv[9].split(','))
        for y, p in zip(Y, Q):
            d = [k for k in range(len(X)) if F[k] >= nf and gen.ddist(gen.desc(y[None])[0], gen.desc(X[k][None])).min() < ghosthop.DFAM]; X.append(y); P.append(p); F.append(F[d[0]] if d else max(F) + 1)
    X, P, F = np.array(X), np.array(P), np.array(F); J = []
    for k in range(F.max() + 1):
        g = [i for i in np.argsort(P) if F[i] == k]; sel = []
        for i in g:
            if all(gen.ddist(gen.desc(X[i][None])[0], gen.desc(X[q][None])).min() > 0.03 for q in sel): sel.append(i)
            if len(sel) == nmin: break
        n0 = len(J)
        for i in sel:
            c = X[i][:396].reshape(4, 3, 33); L = gen.lengths(X[i][None])[0]
            for n, a, b, G in [p for p in pairs(c) if p[0] > 0.3][:npos]:
                m = a if L[a] < L[b] else b; e = sides(c, m)
                for s, (u, sg) in enumerate([(None, 0)] + [(u, sg) for u in e for sg in (1, -1)]):
                    d = c.copy()
                    if u is not None: d[m][:, 0] += sg * sh * u
                    V, ks = gr.variants(np.r_[d.ravel(), X[i][396:]], np.random.default_rng([13, i])); V = [v for v in V if len(v[0]) < 2]; J += [(k, int(i), (a, b, G), s, str(f), y) for f, y in V]
        print('family %d: %d ghost minima (best %.3f), %d closings' % (k, len(sel), P[g[0]], len(J) - n0), flush=True)
    print(len(J), 'closings', flush=True); D = deep.Deep(); CC = D.lim['cc']; t = time.time(); n = len(J); phi = np.full(n, 99.0); vio = np.full(n, 9.0); Z = np.zeros((n, 399)); fam = np.array([j[0] for j in J])
    def go(idx, x0, its, cc, dcc):
        for b in range(0, len(idx), B):
            q = idx[b:b + B]; x = x0[q]; x = np.concatenate([x, np.repeat(x[:1], B - len(q), 0)]); S = D.init(x, np.full(B, cc), np.full(B, dcc))
            for it in range(0, its, 50): S, H = D.run(S, 50)
            Z[q] = np.asarray(S['x'])[:len(q)]; phi[q] = np.nan_to_num(np.asarray(H['phi'][-1])[:len(q)], nan=99.0); vio[q] = np.nan_to_num(np.asarray(H['viol'][-1])[:len(q)], nan=9.0)
            np.savez(out, x=Z, phi=phi, viol=vio, fam=fam, ghost=np.array([j[1] for j in J]), pair=np.array([str(j[2]) for j in J]), side=np.array([j[3] for j in J]), flips=np.array([j[4] for j in J])); print('%d/%d  %.0f s  best %.4f' % (b + len(q), len(idx), time.time() - t, np.where(vio < 3e-3, phi, 99).min()), flush=True)
    go(np.arange(n), np.array([j[5] for j in J]), N1, gr.CC0, (CC - gr.CC0) / NR); p1 = phi.copy(); sel = np.concatenate([[i for i in np.argsort(p1) if fam[i] == k][:keep] for k in range(fam.max() + 1)]).astype(int); go(sel, Z.copy(), N2 - N1, CC, 0.0)
    for k in range(fam.max() + 1):
        m = [i for i in sel if fam[i] == k and vio[i] < 3e-3]; i = min(m, key=lambda i: phi[i]) if m else None; print('family %2d  ghost %.3f  best closed %s' % (k, P[F == k].min(), '%.4f  (pair %s, side %d, crossings %s)' % (phi[i], J[i][2], J[i][3], J[i][4]) if m else 'none'))
