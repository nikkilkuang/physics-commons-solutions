"""Packets, windows and reference symbols used by the checks (notation of step4_stationarity.md).  Units r_h = 1."""
import numpy as np
from barrier import g, TH
def step(x):                                                        # smooth step, 0 for x <= 0, 1 for x >= 1, step(x)+step(1-x) = 1
    x = np.clip(x, 0, 1); a = np.where(x > 0, np.exp(-1/np.where(x > 0, x, 1)), 0); b = np.where(x < 1, np.exp(-1/np.where(x < 1, 1-x, 1)), 0); return a/(a+b)
def window(w, w1, w2, eta):                                         # Nyquist window: w(w)^2 + w(w+W)^2 = 1 near the edges, W = w2-w1
    return np.sin(np.pi/2*step((w-w1+eta)/(2*eta)))*np.cos(np.pi/2*step((w-w2+eta)/(2*eta)))
class Band:
    """one channel: circle of 'frequencies' theta in [w1, w2), folded symbols rho (reflection), nu (occupation), y = zeta (1-rho^2)^(-1/2); zeta = 0 within eta of the band edges and where 1-rho^2 < q"""
    def __init__(s, w1, w2, eta, q, refl, occ, n=4096, gam=None):
        s.w1, s.w2, s.eta, s.q, s.W, s.T, s.n = w1, w2, eta, q, w2-w1, 2*np.pi/(w2-w1), n; th = w1+(np.arange(n)+.5)*s.W/n; s.th = th
        s.rho = 0j; s.nu = 0.; s.om = 0.
        for m in (-1, 0, 1):
            w = th+m*s.W; k = (w > w1-eta) & (w < w2+eta); W2 = np.where(k, window(np.where(k, w, w1+eta), w1, w2, eta)**2, 0.); ww = np.where(k, w, w1+eta)
            s.rho = s.rho+W2*refl(ww); s.nu = s.nu+W2*occ(ww)
        s.gap = np.maximum(1-np.abs(s.rho)**2, 1e-300)
        if gam is not None: s.gap = np.where((th > w1+eta) & (th < w2-eta), gam(th), s.gap)               # there 1-|r'|^2 = Gamma, without cancellation
        s.zeta = step(s.gap/q-1)*step((th-w1)/eta-1)*step((w2-th)/eta-1); s.y = s.zeta/np.sqrt(s.gap)
    def fourier(s, f):                                              # coefficients c_d, d = -n/2..n/2-1, of f(theta) = sum_d c_d exp(i theta d T); returned as function of d
        c = np.fft.fft(f)/s.n; k = np.fft.fftfreq(s.n, 1/s.n).round().astype(int); c = c*np.exp(-1j*k*s.th[0]*s.T); return k, c
