"""Referee R1: does the weighted norm of L^-1 at nu=-0.1 saturate for l=0 and l=2 even?  Expected law: N(m) = N_inf - const*m^{|nu|}."""
import numpy as np
from uniform_test_fd import build, norm
ms = [1e-4, 1e-6, 1e-8, 1e-10, 1e-12, 1e-14, 1e-16]
for (l, par) in [(0, 'even'), (2, 'even')]:
    for dens in (12, 18):
        v = np.array([norm(build(m, l, par, dens, -0.1))[0] for m in ms])
        X = np.vstack([np.ones(len(ms)), np.array(ms)**0.1]).T
        c, res, *_ = np.linalg.lstsq(X[2:], v[2:], rcond=None)
        print(f'l={l} {par} dens={dens}:', ' '.join('%.3f' % z for z in v), '| fit N_inf=%.2f, slope %.2f, max residual %.1e' % (c[0], c[1], np.abs(X[2:]@c-v[2:]).max()), flush=True)
b = [norm(build(m, 1, 'even', 18, -0.1), True)[:2] for m in ms]
print('l=1 even, bordered: norm', ' '.join('%.3f' % z[0] for z in b), '| lambda', ' '.join('%.3f' % z[1] for z in b))
