"""start designs in which the two small coils are linked with each other like two rings of a chain (a topology that no descent can reach while the limit between small coils is on): linked_twin.py PARENTS.npz OUT.npz NPAR NVAR SEED
The NPAR lowest semi-ghost minima with two large and two small coils keep their large coils and one small coil; the other small coil is turned by 15 to 90 degrees about a random axis in its plane, moved (up to 0.25 m in the plane, 0.06 m along the normal
of the first one) and scaled (0.85 to 1.15) until both are linked and nowhere closer than 0.06 m.   python linked_twin.py links FILE.npz PHIMAX: linking number of the two small coils of the designs below PHIMAX"""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ['JAX_PLATFORMS'] = 'cpu'; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, gen, gather
Q = gen.F0[::2]


def small2(x):
    """indices of the two small coils (neither around the plasma nor around the axis), None if there are not exactly two"""
    import fineclass; w = np.abs(np.asarray(fineclass.windings_fast(x[None]))[0]).reshape(4, -1).sum(1); s = np.where(w == 0)[0]; return s if len(s) == 2 else None


def link(a, b): g, h = (Q @ a.T)[None], Q @ b.T; return int(round(float(gen.linking(g, h)[0])))


def dist(a, b): g, h = Q @ a.T, Q @ b.T; return np.sqrt(((g[:, None] - h[None]) ** 2).sum(-1).min())


def plane(c):
    """centre, unit normal (right-handed with the sense) and mean radius of a loop"""
    g = Q @ c.T; m = g.mean(0); n = np.cross(g - m, np.roll(g, -1, 0) - m).sum(0); return m, n / np.linalg.norm(n), np.sqrt(((g - m) ** 2).sum(1)).mean()


def rot(k, a): K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K


if __name__ == '__main__' and sys.argv[1] == 'links':
    z = np.load(sys.argv[2]); p = z['phi']
    for i in [i for i in np.argsort(p) if p[i] < float(sys.argv[3]) and z['viol'][i] < 3e-2][:40]:
        s = small2(z['x'][i]); c = z['x'][i][:396].reshape(4, 3, 33); print('%.4f viol %.1e why %d link %s distance %s  %s L %s' % (p[i], z['viol'][i], z['why'][i], link(c[s[0]], c[s[1]]) if s is not None else '-', '%.3f' % dist(c[s[0]], c[s[1]]) if s is not None else '-', gather.label(z['x'][i][None])[0], np.round(gen.lengths(z['x'][i][None])[0], 2)))
elif __name__ == '__main__':
    z = np.load(sys.argv[1]); out, npar, nvar, seed = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]); X, S, F, K = [], [], [], []; par = []
    for i in np.argsort(z['phi']):
        if small2(z['x'][i]) is not None and gather.label(z['x'][i][None])[0].startswith('1,'): par.append(int(i))
        if len(par) == npar: break
    for i in par:
        x0 = z['x'][i]; s = small2(x0); rng = np.random.default_rng([seed, i, 98]); n = t = 0
        while n < nvar and t < 20000:
            t += 1; a, b = s if rng.random() < 0.5 else s[::-1]; c = x0[:396].reshape(4, 3, 33).copy(); ma, na, ra = plane(c[a]); mb, nb, rb = plane(c[b]); u = np.cross(na, rng.normal(size=3)); u /= np.linalg.norm(u); v = np.cross(na, u); w = rng.uniform(0, 2 * np.pi); ax = np.cos(w) * u + np.sin(w) * v; tau = np.radians(rng.uniform(15, 90)); A = rot(ax, tau) * rng.uniform(0.85, 1.15); r = 0.25 * np.sqrt(rng.random()); q = rng.uniform(0, 2 * np.pi)
            m = ma + r * (np.cos(q) * u + np.sin(q) * v) + rng.uniform(-0.06, 0.06) * na; d = A @ c[b]; d[:, 0] = m + A @ (c[b][:, 0] - mb); c[b] = d
            if abs(link(c[a], c[b])) != 1 or dist(c[a], c[b]) < 0.06: continue
            X.append(np.r_[c.ravel(), x0[396:]]); S.append('%s:%d:%d' % (os.path.basename(sys.argv[1]), i, n)); F.append(z['phi'][i]); K.append('tilt%d_shift%.2f' % (round(np.degrees(tau)), r)); n += 1
        print('parent %d (%.3f): %d linked starts in %d trials' % (i, z['phi'][i], n, t), flush=True)
    np.savez(out, x=np.array(X), src=np.array(S), F=np.array(F), kind=np.array(K)); print(len(X), 'starts')
