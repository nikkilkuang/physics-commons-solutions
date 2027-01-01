"""Eshelby kernels.

scalar_kernel(L, psi, mode): exact construction of Ozawa & Biroli (arXiv:2209.08861, SI,
'Rotation of Eshelby kernel'): rotated lattice wave-vectors, Laplacian correction,
2L x 2L fine grid averaged over 4 fine sites, q=0 mode removed, normalised to G(0) = -1.
mode='sym'  : the source is spread over its 4 fine sites as well (fine-grid method of Nicolas et al.)
mode='resp' : only the response is averaged over 4 fine sites (literal, asymmetric reading)
mode='coarse': no fine grid.
"""
import numpy as np

def ghat(qx, qy, psi):
    c, s = np.cos(psi), np.sin(psi)
    qxp, qyp = c*qx + s*qy, -s*qx + c*qy
    a, b = 1-np.cos(qxp), 1-np.cos(qyp)
    den = (a+b)**2
    with np.errstate(divide='ignore', invalid='ignore'):
        g = -4*a*b/den
    g[den == 0] = 0.0
    return g

def scalar_kernel(L, psi, mode='sym'):
    M = L if mode == 'coarse' else 2*L
    n = np.fft.fftfreq(M, d=1.0/M)          # 0..M/2-1, -M/2..-1
    n = np.where(n == -M//2, M//2, n)       # paper: n = -M/2+1 .. M/2
    q = 2*np.pi*n/M
    qx, qy = np.meshgrid(q, q, indexing='ij')
    g = ghat(qx, qy, psi)
    # The +pi modes have no -q partner in the list n=-M/2+1..M/2: the real part is what enters.
    G = np.fft.ifft2(g).real
    if mode == 'coarse':
        out = G
    elif mode == 'resp':
        out = 0.25*(G + np.roll(G, -1, 0) + np.roll(G, -1, 1) + np.roll(np.roll(G, -1, 0), -1, 1))[::2, ::2]
    else:
        f = np.zeros((M, M)); f[:2, :2] = 0.25
        H = np.fft.ifft2(np.fft.fft2(G)*np.fft.fft2(f)).real        # source over 4 fine sites
        out = 0.25*(H + np.roll(H, -1, 0) + np.roll(H, -1, 1) + np.roll(np.roll(H, -1, 0), -1, 1))[::2, ::2]
    out = out - out.mean()                  # q=0 mode is zero
    return out/(-out[0, 0])

def table(L, npsi=64, mode='sym'):
    """Kernels at the midpoints of npsi equal bins of psi in [0, pi/2)."""
    psis = (np.arange(npsi)+0.5)*(np.pi/2)/npsi
    return psis, np.stack([scalar_kernel(L, p, mode) for p in psis])

def ob_kernel(L, psi):
    """Off-site kernel that reproduces alpha=0.110138 of Ozawa & Biroli: normalised to G=-1 at the origin of the
    fine grid, unit source on each of the 4 fine sites of a cell, response averaged over the 4 fine sites."""
    M = 2*L
    n = np.fft.fftfreq(M, d=1.0/M); n = np.where(n == -M//2, M//2, n); q = 2*np.pi*n/M
    qx, qy = np.meshgrid(q, q, indexing='ij')
    G = np.fft.ifft2(ghat(qx, qy, psi)).real
    G = G/(-G[0, 0])
    f = np.zeros((M, M)); f[:2, :2] = 1.0
    H = np.fft.ifft2(np.fft.fft2(G)*np.fft.fft2(f)).real
    return 0.25*(H + np.roll(H, -1, 0) + np.roll(H, -1, 1) + np.roll(np.roll(H, -1, 0), -1, 1))[::2, ::2]

if __name__ == '__main__':
    for mode in ('sym', 'resp', 'coarse'):
        for L in (8, 16, 64):
            p, G = table(L, 32, mode)
            G2 = (G**2).sum((1, 2)) - G[:, 0, 0]**2
            asym = np.abs(G - np.roll(np.roll(G[:, ::-1, ::-1], 1, 1), 1, 2)).max()
            nn = G[:, 1, 0]
            print(mode, L, 'alpha=%.4f' % (0.5*G2.mean()), 'max|G_offsite|=%.3f' % np.abs(G.reshape(len(p), -1)[:, 1:]).max(),
                  'asym=%.2e' % asym, 'row-sum max=%.1e' % np.abs(G.sum(2)).max(), 'abs-sum=%.3f' % (np.abs(G).sum((1,2)).mean()-1))
