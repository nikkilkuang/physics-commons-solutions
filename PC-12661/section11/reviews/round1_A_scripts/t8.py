"""Disc case of B1b without the 0.02 R tolerance of t5.py: compare the maximum of zbar over a fine grid in {r <= 0.999 R} with its maximum on r = R."""
import numpy as np
from surf import Surf
rng = np.random.default_rng(7); n = 0; exc = -9; sep = 9; worst = 0
while n < 40:
    k = rng.integers(1, 5); c = np.sort(rng.uniform(-4, 4, k)); r = rng.uniform(.1, 1.2, k)
    if any(c[i]+r[i]+.15 > c[i+1]-r[i+1] for i in range(k-1)): continue
    s = Surf([], list(zip(c, r)), {1: 6, 2: 9, 3: 7, 4: 6}[int(k)]); n += 1; R = np.max(np.abs(c)+r)*1.0005
    t = np.linspace(0, np.pi, 2001); W = (R*np.linspace(1e-3, .999, 200)[:, None]*np.exp(1j*t[::8])[None]).ravel(); W = np.where(W.imag < 1e-9, W.real+1e-9j, W); W = W[s.inF(W)]
    zb = np.concatenate([s.Zb(W[i:i+3000]).imag for i in range(0, len(W), 3000)]); arc = s.Zb(R*np.exp(1j*np.clip(t, 1e-6, np.pi-1e-6))).imag
    sg = [float(s.Zb(ci+ri*1j).imag) for ci, ri in zip(c, r)]
    exc = max(exc, (zb.max()-arc.max())/R, (arc.min()-zb.min())/R); sep = min([sep]+[min(arc.max()-v, v-arc.min())/R for v in sg]); worst = max(worst, max(max(np.abs(zb-v).max(), np.abs(arc-v).max()) for v in sg)/R)
print(f"40 discs: largest excess of an interior value of zbar over its extrema on r=R: {exc:.2e} R;  smallest distance of a value zbar(sigma_i) from these extrema: {sep:.3f} R;  largest |zbar|/R: {worst:.3f}")
