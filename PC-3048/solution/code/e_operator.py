"""Sec. 2.1: largest eigenvalues of the operator chi^2 M' of c = 2 dp - dq (critical) and of the operator chi (S-2F) M' of e = dp - dq (not critical),
at the square-well A3 point and for Percus-Yevick hard spheres."""
import sys, os, runpy, io, contextlib; import numpy as np; from mct3d import *
HERE = os.path.dirname(os.path.abspath(__file__))
def spec(name, m, f):
    A1 = (1-f)[:, None]*m.jac(f)*(1-f)[None, :]; D = (1-2*f)/(1-f); top = lambda B: np.sort(np.linalg.eigvals(B).real)[::-1][:2]; e2 = np.linalg.eigvals(D[:, None]*A1)
    print(f'{name}: operator of c, two largest eigenvalues {top(A1).round(4)};  operator of e {top(D[:, None]*A1).round(4)}, smallest {e2.real.min():.3f}, min |1-eigenvalue| = {np.abs(1-e2).min():.3f}')
z = np.load(os.path.join(HERE, '..', 'data', 'a3_msa_d03.npz')); spec('square well A3', MCT(SquareWell(float(z['phi']), float(z['u']), float(z['delta']), 'MSA'), len(z['q']), float(z['q'][1]-z['q'][0])), z['f'])
sys.argv = ['run_hs.py', '300', '0.2']
with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path(os.path.join(HERE, 'run_hs.py'))
spec('hard spheres A2', ns['m'], ns['f'])
