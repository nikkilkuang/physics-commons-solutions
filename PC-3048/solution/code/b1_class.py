"""The soft-line-free class of arXiv:1305.4136 (two parallel critical ladders joined by the compact part of the four-leg vertex), coefficient b^(1), and its value
in the units of the noise strength:  class = n [2g(1-lambda)]^2 b^(1) = - n sum_{k1,k2} W_k1 W_k2 < vt_K^2(k1,k2) S_K/m_K >_angle,
W_k = a*_k F_k^2/[S_k (1-f_k)],  vt_K = K.(c1 k1 + c2 k2)/K^2,  m = f/(1-f)."""
import io, contextlib, runpy, sys, numpy as np
from mct3d import *
from mct3d import _bilinear
def b1_noise(m, f, b):
    q, h = m.q, m.h; W = b*(m.S*f)**2/m.S/(1-f); G = m.S*(1-f)/f                      # angular average = int K dK/(2 k1 k2)
    return -m.n*_bilinear(q, m.c, W/q**2, W/q**2, h*G/(8*q**3)).sum()
if __name__ == '__main__':
    sys.argv = ['run_hs.py', '300', '0.2']
    with contextlib.redirect_stdout(io.StringIO()): ns = runpy.run_path('run_hs.py')
    m, f, cr = ns['m'], ns['f'], ns['cr']; x = b1_noise(m, f, cr['b']); g2 = (2*ns['g']*(1-ns['lam']))**2
    print(f"hard spheres A2: b1 = {x/m.n/g2:.4f} (published -0.1065); in noise units {x:.4f}; with the published b2/b1 = 0.07074/0.1065: {x*(1+0.07074/0.1065):.4f}")
    z = np.load('../data/a3_msa_d03.npz'); m = MCT(SquareWell(float(z['phi']), float(z['u']), float(z['delta']), 'MSA'), 500, 0.4); print(f"square well A3: b1 class in noise units {b1_noise(m, z['f'], z['b']):.5f}  (b2 has no published formula)")
