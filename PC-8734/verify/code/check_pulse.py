"""Appendix D.5, openings that are not slits: a pulse of any shape acts like that of a slit, up to factors of order one.

u'' = v(y) u with y = z/eps and a pulse v of any shape on [-1, 1], |v| <= K.  It multiplies (u, eps u') by a matrix with determinant 1.  In the region Q a solution arrives at the first
pulse with the value 1 and no slope, leaves it as a straight line, runs through infinity (where it changes its sign) and arrives at the second pulse, which has the same position.
Claim: if u > 0 on this whole way, the slope m after the first pulse is at least 1/(3 K1), where K1 is the largest matrix element.  So m is of order one if the pulses are (for the slit, (2.18), m = 2).
We draw random pairs of pulses of both signs, K between 0.1 and 20, and keep the pairs for which u > 0.

Usage: python3 check_pulse.py"""
import numpy as np
rng = np.random.default_rng(5); N = 60; h = 2/N; B = 4000; kept = 0; worst = np.inf

def passage(v, u, p):
    """solve through the pulse (piecewise constant v); returns u, eps u' behind it and the smallest u inside"""
    low = u.copy()
    for a in v.T:
        r = np.sqrt(np.abs(a)) + 1e-12; c = np.where(a > 0, np.cosh(r*h), np.cos(r*h)); s = np.where(a > 0, np.sinh(r*h), np.sin(r*h))/r; d = np.where(a > 0, np.sinh(r*h)*r, -np.sin(r*h)*r)
        u, p = c*u + s*p, d*u + c*p; low = np.minimum(low, u)
    return u, p, low

def pulses(K):
    y = np.linspace(-1, 1, N); f = rng.uniform(0, 4, (B, 1)) + sum(rng.normal(size=(B, 1))*np.cos(k*np.pi*(y + 1)/2) + rng.normal(size=(B, 1))*np.sin(k*np.pi*(y + 1)/2) for k in range(5))
    f = f*(1 - y**2); return K*f/np.abs(f).max(axis=1, keepdims=True)

for _ in range(100):
    K = 10**rng.uniform(-1, 1.3, (B, 1)); v1, v2 = pulses(K), pulses(K); one, zero = np.ones(B), np.zeros(B)
    u, m, low1 = passage(v1, one, zero); b, d, _low = passage(v1, zero, one); K1 = np.abs([u, m, b, d]).max(axis=0)
    assert np.abs((u*d - b*m - 1)/K1**2).max() < 1e-9
    arrive = -(u - 2*m); low2 = passage(v2, arrive, -m)[2]                       # the line u + m(y - 1) after infinity, at y = -1
    ok = (low1 > 0) & (u > 0) & (m >= 0) & (arrive > 0) & (low2 > 0); kept += ok.sum(); worst = min(worst, (3*K1*m)[ok].min())
y = np.linspace(-400, 400, 800001); g = y[1] - y[0]; u, p = 1., 0.
for q in .75/(y**2 + 1)**2: p += g*q*u; u += g*p
print(f'{kept} of {100*B} pairs of pulses have u > 0; for them m >= {worst:.2f}/(3 K1); the claim m >= 1/(3 K1) holds: {worst >= 1}; slit: m = {p:.4f} (2.18 gives 2)')
