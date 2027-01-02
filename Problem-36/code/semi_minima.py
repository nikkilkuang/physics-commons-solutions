"""value of every known family in the semi-ghost landscape (semi.py: limit on between small coils only): lower bound for its closings.
CUDA_VISIBLE_DEVICES=g python semi_minima.py OUT.npz NMAX N1 KEEP N2 DIR[,DIR]
NMAX different ghost minima per family (0: all), each with the shorter of the closest pair of small coils where it is and moved by 0.08 m to one of six sides; N1 iterations (limit closed slowly over 150), then the KEEP best of every family to N2"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, semi, ghosthop, ghostramp as gr, gen, twin_closings as tc
B = 128; K = np.load('/workspace/runs/tabu_r_known.npz', allow_pickle=True)


def small_pair(c, t):
    """closest pair of small coils: (length of the stretch below 0.1 m, i, j, image)"""
    P = [p for p in tc.pairs(c) if t[p[1]] == 0 and t[p[2]] == 0]; return P[0] if P else None


if __name__ == '__main__':
    out, nmax, N1, keep, N2 = sys.argv[1], *(int(v) for v in sys.argv[2:6]); X, P, F = list(K['x']), list(K['phi']), list(K['fam']); nf = max(F) + 1
    if len(sys.argv) > 6:
        Y, Q, _ = ghosthop.load(sys.argv[6].split(','))
        for y, p in zip(Y, Q): d = [k for k in range(len(X)) if F[k] >= nf and gen.ddist(gen.desc(y[None])[0], gen.desc(X[k][None])).min() < ghosthop.DFAM]; X.append(y); P.append(p); F.append(F[d[0]] if d else max(F) + 1)
    X, P, F = np.array(X), np.array(P), np.array(F); T = semi.types(X).reshape(len(X), 4, -1).sum(2); J = []
    for k in range(F.max() + 1):
        sel = []
        for i in [i for i in np.argsort(P) if F[i] == k]:
            if all(gen.ddist(gen.desc(X[i][None])[0], gen.desc(X[q][None])).min() > 0.03 for q in sel): sel.append(i)
            if nmax and len(sel) == nmax: break
        for i in sel:
            c = X[i][:396].reshape(4, 3, 33); p = small_pair(c, T[i]); J.append((k, int(i), 0, X[i]))
            if p is None or p[0] < 0.1: continue
            m = p[1] if gen.lengths(X[i][None])[0][p[1]] < gen.lengths(X[i][None])[0][p[2]] else p[2]
            for s, (u, sg) in enumerate([(u, sg) for u in tc.sides(c, m) for sg in (1, -1)]): d = c.copy(); d[m][:, 0] += sg * 0.08 * u; J.append((k, int(i), s + 1, np.r_[d.ravel(), X[i][396:]]))
    n = len(J); fam = np.array([j[0] for j in J]); X0 = np.array([j[3] for j in J]); O = semi.masks(X0); print(n, 'descents', flush=True); D = semi.Semi(); CC = D.lim['cc']; phi = np.full(n, 99.0); vio = np.full(n, 9.0); Z = X0.copy(); t = time.time()
    def go(idx, its, cc, dcc):
        for b in range(0, len(idx), B):
            q = idx[b:b + B]; r = np.r_[q, np.repeat(q[:1], B - len(q))]; S = D.init(Z[r], O[r], np.full(B, cc), np.full(B, dcc))
            for it in range(0, its, 50): S, H = D.run(S, 50)
            Z[q] = np.asarray(S['x'])[:len(q)]; phi[q] = np.nan_to_num(np.asarray(H['phi'][-1])[:len(q)], nan=99.0); vio[q] = np.nan_to_num(np.asarray(H['viol'][-1])[:len(q)], nan=9.0); np.savez(out, x=Z, x0=X0, phi=phi, viol=vio, fam=fam, ghost=np.array([j[1] for j in J]), side=np.array([j[2] for j in J])); print('%d/%d  %.0f s' % (min(b + B, len(idx)), len(idx), time.time() - t), flush=True)
    go(np.arange(n), N1, gr.CC0, (CC - gr.CC0) / 150); sel = np.concatenate([[i for i in np.argsort(phi) if fam[i] == k][:keep] for k in range(fam.max() + 1)]).astype(int); go(sel, N2 - N1, CC, 0.0)
    for k in range(fam.max() + 1):
        m = [i for i in range(n) if fam[i] == k and vio[i] < 3e-3]; i = min(m, key=lambda i: phi[i]); print('family %2d  ghost %.3f  small coils apart %.3f (J %.2e; minimum %d, side %d)  next %s' % (k, P[F == k].min(), phi[i], np.exp(phi[i]), J[i][1], J[i][2], np.round(np.sort(phi[m])[1:5], 3)))
