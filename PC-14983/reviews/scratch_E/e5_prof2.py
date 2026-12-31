import sys, time
sys.argv = ['x', '0.05', '3e-3', '3e-3']
import numpy as np
src = open('e5_coords.py').read().split("if __name__ == '__main__':")[0]
exec(src)
e = np.array([-2.94045442, -1.45777729, -1.20810844])*.05
pr = Param(e)
for ep, eq in ((1e-2, 1e-2), (3e-3, 3e-3), (1e-4, 1e-2), (1e-2, 1e-4)):
    t = time.time(); b = pr.beta(ep, eq, np.zeros(3), np.zeros(3), e); print(ep, eq, 'beta', time.time() - t, flush=True)
    F = field(b); f, J = make(F)
    _, vp, *_ = base(F, 0., 'p'); _, vq, *_ = base(F, 1., 'q')
    S = {}
    for nm, k in (('M', (0, 1)), ('S1', (0, 2)), ('I', (1, 2))): S[nm] = saddle(f, J, ep*vp[k])
    for nm, k in (("I'", (0, 1)), ('S2', (0, 2)), ("M'", (1, 2))): S[nm] = saddle(f, J, np.array([1., 0.]) + eq*vq[k])
    for nm in S: print(nm, S[nm][0], S[nm][3:], flush=True)
    half = lambda t, y: y[0] - .5
    for (nmp, nmq, k) in (('S1', "I'", 0), ('I', "I'", 1), ('I', 'S2', 2)):
        up = nmp in ('S1', 'I') and k != 1
        t = time.time(); s = shoot(f, S[nmp][0], S[nmp][1] if up else S[nmp][2], S[nmp][0] + np.array([1., -c[k]]), up, ep, half, tmax=20); print('  D p-side', k, s.status, len(s.t), s.y[:, -1], '%.2fs' % (time.time() - t), flush=True)
        t = time.time(); s = shoot(f, S[nmq][0], S[nmq][2] if up else S[nmq][1], S[nmq][0] + np.array([-1., -c[k]]), not up, eq, half, tmax=20); print('  D q-side', k, s.status, len(s.t), s.y[:, -1], '%.2fs' % (time.time() - t), flush=True)
