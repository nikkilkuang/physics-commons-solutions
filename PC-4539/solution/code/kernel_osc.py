"""Lemma 1 (d) of section 3.5 (Theorem 6): the nearest-neighbour element G_(1,0)^psi of the kicks is not constant in psi.
Prints |G_(1,0)(psi=0) - G_(1,0)(psi=pi/4)| (a lower bound for the oscillation) for every L from 6 to 256 and L = 384, 512,
and compares L = 384 with L = 512.   usage: python3 kernel_osc.py > ../data/kernel_osc.txt      (about one minute)
"""
import numpy as np
def G(L, psi, ms):
    h = np.pi/L; n = np.arange(-L+1, L+1); qx, qy = np.meshgrid(h*n, h*n, indexing='ij'); c, s = np.cos(psi), np.sin(psi)
    ca, cb = np.cos(c*qx+s*qy), np.cos(-s*qx+c*qy); d = 2-ca-cb; z = (qx == 0) & (qy == 0); d[z] = 1
    g = -4*(1-ca)*(1-cb)/d**2; g[z] = 0
    F = (1+np.cos(qx))*(1+np.cos(qy)); N = L*L; S = -g.sum()/(4*N)
    return np.array([(g*F*np.cos(2*(qx*m[0]+qy*m[1]))).sum()/(4*N)/S for m in ms])
ms = [(1, 0), (0, 1)]
res = {}
for L in list(range(6, 257))+[384, 512]:
    res[L] = np.abs(G(L, 0., ms)-G(L, np.pi/4, ms))
lo = min(res, key=lambda L: res[L].min())
print('# |G_m(0)-G_m(pi/4)| for m = (1,0), (0,1)')
for L in (6, 7, 8, 9, 10, 12, 16, 24, 32, 48, 64, 96, 128, 256, 384, 512): print('%4d  %.4f  %.4f' % (L, *res[L]))
print('minimum over all L = 6..256, 384, 512: %.4f at L = %d' % (res[lo].min(), lo))
