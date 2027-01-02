"""two extra checks of a coil set with check.py's own functions (CPU, 4 threads): robust.py DIR
1. J on much finer grids than the protocol's two resolutions (is J a converged integral?);
2. J after random smooth displacements of the four coils (images follow by symmetry; currents unchanged): how much accuracy of position does the value need?"""
import os
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ[_k] = '4'
import sys, json, time, numpy as np
sys.path.insert(0, '/task'); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check as ck, coilbase as cb


def J(c, cur, modes, nq, nphi, nt, nr, shift):
    q = ck.coil_quadrature(c, cur, nq, shift); xp, fw = ck.flux_grid(modes, nr, nt); flux = -float(np.sum(ck.field(xp, q)[:, 1] * fw)); f = ck.FLUX_TARGET / flux
    x, n, w = ck.surface(modes, nphi, nt, shift); b = np.concatenate([ck.field(x[i:i + 4096], q) for i in range(0, len(x), 4096)]) * f; r = (b * n).sum(1) ** 2 / (b * b).sum(1); return float((w * r).sum() / w.sum()), float(np.sqrt(r.max()))


if __name__ == '__main__':
    d = json.load(open(sys.argv[1] + '/coils.json')); c, cur = np.array(d['coils']), np.array(d['currents']); modes = None
    for name in ('load_target',):
        t = ck.load_target(); modes = t if isinstance(t, list) else t[0]
    out = dict(file=sys.argv[1], fine=[], shift=[])
    for g in ((256, 32, 64, 16, 0.0), (512, 64, 128, 32, 0.5), (1024, 128, 256, 32, 0.0), (2048, 192, 384, 48, 0.3)):
        t0 = time.time(); j, m = J(c, cur, modes, *g); out['fine'].append(dict(nodes_per_coil=g[0], nphi=g[1], ntheta=g[2], J=j, max_normal=m)); print('%d nodes per coil, %d x %d surface points: J = %.12e  max |B.n|/B = %.4e  (%.0f s)' % (g[0], g[1], g[2], j, m, time.time() - t0), flush=True)
    rng = np.random.default_rng(1); k = np.arange(1, 17)
    for mm in (0.01, 0.03, 0.1, 0.3, 1.0, 3.0):
        v = []
        for _ in range(16):
            e = np.zeros_like(c); a = rng.normal(size=(4, 3, 7)); e[:, :, :7] = a; g = np.einsum('iak,qk->iqa', e, cb.basis(256)[0]); e *= mm * 1e-3 / np.sqrt((g ** 2).sum(-1).mean()); v.append(J(c + e, cur, modes, 256, 32, 64, 16, 0.0)[0])
        out['shift'].append(dict(rms_mm=mm, J_median=float(np.median(v)), J_min=float(min(v)), J_max=float(max(v)))); print('rms displacement %.2f mm (rigid + 3 harmonics): J median %.2e, range %.2e to %.2e' % (mm, np.median(v), min(v), max(v)), flush=True)
    json.dump(out, open(sys.argv[2], 'w'), indent=1) if len(sys.argv) > 2 else None
