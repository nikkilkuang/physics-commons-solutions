"""where do the coils of a design come close?  near_pairs(x, dmax): list of close stretches (coil i, coil j, image g, minimum distance, length closer than dmax, position R, z of the closest point)"""
import sys, numpy as np
sys.path.insert(0, '/workspace/code'); import coilbase as cb, gen
B, B1 = cb.basis(400)[:2]
def curves(x): c = x[:396].reshape(4, 3, 33); return np.einsum('iak,qk->iqa', c, B), np.linalg.norm(np.einsum('iak,qk->iqa', c, B1), axis=2) * 2 * np.pi / 400
def near_pairs(x, dmax=0.095):
    g, ds = curves(x); out = []
    for G in range(4):
        for i in range(4):
            for j in range(i + (G == 0), 4):
                h = g[j] * cb.T_GROUP[G]; D = np.sqrt(((g[i][:, None] - h[None]) ** 2).sum(-1)); m = D.min(1)
                if m.min() < dmax: k = m.argmin(); out.append((i, j, G, float(m.min()), float(ds[i][m < dmax].sum()), float(np.hypot(*g[i][k, :2])), float(g[i][k, 2])))
    return out
if __name__ == '__main__':
    z = np.load(sys.argv[1]); X, F = z[sys.argv[2]], z[sys.argv[3]]; n = int(sys.argv[4]); D = gen.desc(X); keep = []
    for i in np.argsort(F):
        if not keep or gen.ddist(D[i], D[keep]).min() > 0.25: keep.append(i)
        if len(keep) >= n: break
    for i in keep:
        L = gen.lengths(X[i][None])[0]; P = near_pairs(X[i]); print('F %.2f lengths %s: near stretches %d, total length closer than 0.095 m: %.2f m' % (F[i], np.round(L, 2), len(P), sum(p[4] for p in P)))
        for p in sorted(P, key=lambda p: -p[4])[:8]: print('     coil %d (%.1f m) - coil %d (%.1f m) image %d: min %.3f m, %.2f m close, at R %.2f z %.2f' % (p[0], L[p[0]], p[1], L[p[1]], p[2], p[3], p[4], p[5], p[6]))
