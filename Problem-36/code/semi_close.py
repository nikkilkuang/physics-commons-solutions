"""closings that start from minima of the semi-ghost landscape: the small coils keep their full distance, only the crossings of the large coils (free until then) are closed slowly, from 0.02 m to the limit, with every combination of their sides.
CUDA_VISIBLE_DEVICES=g python semi_close.py OUT.npz SEMI.npz PHIMAX NMIN NMAX NR N1 KEEP N2
SEMI.npz: x, phi, viol, fam (semi_minima.py); PHIMAX: only minima below this value; NMIN different ones per family; NMAX combinations of sides per minimum; N1 iterations for all (limit closed over NR), the KEEP best of every family to N2.
Restart: finished batches are skipped."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, semi, gen, enum_closings as ec
B = 128

if __name__ == '__main__':
    out, sf, pmax, nmin, nmax, NR, N1, keep, N2 = sys.argv[1], sys.argv[2], float(sys.argv[3]), *(int(v) for v in sys.argv[4:10]); z = np.load(sf); X, P, V, F = z['x'], z['phi'], z['viol'], z['fam']; J = []
    for k in range(F.max() + 1):
        sel = []; n0 = len(J)
        for i in [i for i in np.argsort(P) if F[i] == k and P[i] < pmax and V[i] < 3e-3]:
            if all(gen.ddist(gen.desc(X[i][None])[0], gen.desc(X[q][None])).min() > 0.02 for q in sel): sel.append(i)
            if len(sel) == nmin: break
        for i in sel: J += [(k, int(i), str(s), y) for s, y in ec.combos(X[i], nmax, np.random.default_rng([19, i]))]
        print('family %2d: %d semi-ghost minima %s, %d closings' % (k, len(sel), np.round(P[sel][:6], 3), len(J) - n0), flush=True)
    n = len(J); fam = np.array([j[0] for j in J]); print(n, 'closings', flush=True); D = semi.Semi(); CC = D.lim['cc']; t = time.time(); phi = np.full(n, 99.0); vio = np.full(n, 9.0); its = np.zeros(n, int); Z = np.array([j[3] for j in J]); O = semi.masks(Z); O = np.where(O < 0, 0.02 - CC, 0.0)
    if os.path.exists(out): q = np.load(out); m = len(q['phi']); assert m == n; phi, vio, its = q['phi'].copy(), q['viol'].copy(), q['its'].copy(); Z = np.where(its[:, None] > 0, q['x'], Z)
    def go(idx, steps, start):
        for b in range(0, len(idx), B):
            q = idx[b:b + B]
            if (its[q] >= (N1 if start else N2)).all(): continue
            r = np.r_[q, np.repeat(q[:1], B - len(q))]; S = D.init(Z[r], O[r] if start else 0 * O[r], doff=(CC - 0.02) / NR if start else 0.0)
            for it in range(0, steps, 50): S, H = D.run(S, 50)
            Z[q] = np.asarray(S['x'])[:len(q)]; phi[q] = np.nan_to_num(np.asarray(H['phi'][-1])[:len(q)], nan=99.0); vio[q] = np.nan_to_num(np.asarray(H['viol'][-1])[:len(q)], nan=9.0); its[q] = N1 if start else N2
            np.savez(out + '.tmp.npz', x=Z, phi=phi, viol=vio, its=its, fam=fam, semi=np.array([j[1] for j in J]), flips=np.array([j[2] for j in J])); os.replace(out + '.tmp.npz', out); print('%d/%d  %.0f s  best %.4f' % (min(b + B, len(idx)), len(idx), time.time() - t, np.where(vio < 3e-3, phi, 99).min()), flush=True)
    go(np.arange(n), N1, True); sel = np.concatenate([[i for i in np.argsort(phi) if fam[i] == k and phi[i] < -20][:keep] for k in range(fam.max() + 1)]).astype(int); go(sel, N2 - N1, False)
    for k in sorted(set(fam)):
        m = sorted([i for i in sel if fam[i] == k and vio[i] < 3e-3], key=lambda i: phi[i])[:3]; print('family %2d  semi-ghost %.3f  closed %s' % (k, P[F == k].min(), ' | '.join('%.4f (minimum %d, crossings %s)' % (phi[i], J[i][1], J[i][2]) for i in m) or 'none'))
