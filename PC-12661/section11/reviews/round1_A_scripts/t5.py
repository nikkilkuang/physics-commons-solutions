"""(1) disc case of B1b: zbar=0 on any one sigma_i -> |zbar|<8R on B_R, extrema of zbar over B_R on r=R, zbar(sigma_i) strictly between them.
(2) non-disc: period of dzbar along the inner boundary circle is not 0.  (3) parity of the Laurent coefficients (B2.1)."""
import numpy as np
from surf import Surf
rng = np.random.default_rng(7)
worst = 0; ok = True; n = 0
while n < 40:
    k = rng.integers(1, 5); c = np.sort(rng.uniform(-4, 4, k)); r = rng.uniform(.1, 1.2, k)
    if any(c[i]+r[i]+.15 > c[i+1]-r[i+1] for i in range(k-1)): continue
    s = Surf([], list(zip(c, r)), {1: 6, 2: 9, 3: 7, 4: 6}[int(k)]); n += 1
    c0 = 0; R = np.max(np.abs(c)+r)*1.0005
    t = np.linspace(0, np.pi, 401); rr = np.linspace(1e-3, 1, 160)
    W = (R*rr[:, None]*np.exp(1j*t)[None]).ravel(); W = np.where(W.imag < 1e-9, W.real+1e-9j, W); W = W[s.inF(W)]
    zb = np.concatenate([s.Zb(W[i:i+3000]).imag for i in range(0, len(W), 3000)]); arc = s.Zb(R*np.exp(1j*np.clip(t, 1e-6, np.pi-1e-6))).imag
    sg = [float(s.Zb(ci+ri*1j).imag) for ci, ri in zip(c, r)]
    ok &= zb.max() <= arc.max()+2e-2*R and zb.min() >= arc.min()-2e-2*R and all(arc.min() < v < arc.max() for v in sg)
    worst = max(worst, max(np.abs(zb-v).max() for v in sg)/R)
print("disc case: 40 random configurations with 1-4 components: extrema on r=R and sigma values strictly inside:", ok, "; largest |zbar|/R with zbar=0 on one sigma_i =", round(worst, 3), "(bound 8)")
s = Surf([(-1.6, .75, 1.75, .8)], [(0., .75)], 8)
f = lambda a, b: float(s.Zb(b+1e-9j).imag-s.Zb(a+1e-9j).imag)
print("annulus with sigma on the inner circle: period of dzbar =", f(-.85, -.75)+f(.75, .95), " (sum over the two Gamma arcs of the inner circle)")
# Laurent coefficients in Z = -i w at infinity: Zb = Z + sum gamma_n Z^-n, from FFT on |w| = 4
m = 256; R = 4.0; ph = 2*np.pi*np.arange(m)/m; w = R*np.exp(1j*ph); Z = -1j*w
G = np.fft.fft((s.Zb(w)-Z))/m       # coefficients in e^{i k ph}
gam = [G[-j]*R**j*(-1j)**j for j in range(1, 9)]     # w^-j = (iZ)^-j = (-i)^j Z^-j
print("gamma_n:", [f"{g.real:+.3e}{g.imag:+.3e}i" for g in gam], " constant term", abs(G[0]))
