"""patient closings of new ghost minima (novelty search, code/novelty2.sh): like patient.py, for ghost minima that are not in the list of known families.
CUDA_VISIBLE_DEVICES=g python patient_new.py OUT.npz DIR[,DIR] NR NIT PHIMAX NVAR
Ghost minima of the directories below PHIMAX are grouped (descriptor distance 0.15, as the families); for every group the best ghost minima are closed with up to NVAR combinations of sides of their crossings: the coil-coil limit
rises slowly over NR iterations, then the descent goes on to NIT iterations, without any threshold.  OUT.npz: x, phi, viol, group, name, flips, history"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, deep, ghosthop, ghostramp as gr, gen
B = int(os.environ.get('B', '128'))
if __name__ == '__main__':
    out, dirs, NR, NIT, pmax, nv = sys.argv[1], sys.argv[2].split(','), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6]); X, P, I = ghosthop.load(dirs); X, P, I = np.array(X), np.array(P), np.array(I); o = [i for i in np.argsort(P) if P[i] < pmax]; D_ = gen.desc(X); grp = []; J = []
    for i in o:
        for g in grp:
            if gen.ddist(D_[i], D_[g]).min() < ghosthop.DFAM: g.append(i); break
        else: grp.append([i])
    for k, g in enumerate(grp):
        L = []
        for i in g[:4]:
            V, ks = gr.variants(X[i], np.random.default_rng([11, int(i)]), dflip=0.03); L += [(k, str(I[i]), s, y) for s, y in V]
        L.sort(key=lambda a: len(a[2])); J += L[:nv]; print('group %d: %d ghost minima, best %.3f (%s), class %s, %d closings' % (k, len(g), P[g[0]], I[g[0]], gr.label(X[g[0]]), len(L[:nv])), flush=True)
    D = deep.Deep(); CC = D.lim['cc']; t = time.time(); res = []
    for b in range(0, len(J), B):
        L = J[b:b + B]; x = np.array([a[3] for a in L] + [L[0][3]] * (B - len(L))); S = D.init(x, np.full(B, gr.CC0), np.full(B, (CC - gr.CC0) / NR)); h = []
        for it in range(0, NIT, 50): S, Q = D.run(S, 50); h.append(np.asarray(Q['phi'][-1]))
        res.append(dict(x=np.asarray(S['x'])[:len(L)], phi=h[-1][:len(L)], viol=np.asarray(Q['viol'][-1])[:len(L)], h=np.array(h)[:, :len(L)].T)); m = J[:b + len(L)]
        np.savez(out, group=np.array([a[0] for a in m]), name=np.array([a[1] for a in m]), flips=np.array([str(a[2]) for a in m]), **{q: np.concatenate([r[q] for r in res]) for q in ('x', 'phi', 'viol', 'h')})
        p = np.where(res[-1]['viol'] < 3e-3, res[-1]['phi'], 9.0); print('batch %d  %.0f s  best by group' % (b // B, time.time() - t), {k: round(float(min(p[i] for i in range(len(L)) if L[i][0] == k)), 3) for k in sorted({a[0] for a in L})}, flush=True)
