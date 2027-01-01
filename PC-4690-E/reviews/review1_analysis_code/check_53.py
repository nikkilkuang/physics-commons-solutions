"""Prop 5.3: (1) derivative of G by central differences; (2) identity xi' = -F xi(.-a) and the period relation for xi built from (Xdot, pdot);
(3) second Floquet multiplier (power iteration of h -> xi(P+.) - xi(P) x'(P+.)/x'(P)), which must differ from 1 (kernel trivial)."""
import numpy as np
from dde import *
rng = np.random.default_rng(5)
def multiplier(a, M=60, it=12):
    x, P, z, e = orbit(a, M=M, iters=2000); H = a/M; t = -a+H*(np.arange(M)[:, None]+(nodes+1)/2); F = np.exp(x.v); n = int(np.ceil((P+1e-9)/H))+1
    xp = lambda s: 1-np.exp(x(np.where(s-a < -a, s-a+P, s-a)))
    h = rng.standard_normal((M, 1))*0+np.sin(3*t)+.3*t; h -= 0; old = 1; lamb = []
    for _ in range(it):
        vals = [h[i] for i in range(M)]; acc = 0.0
        for j in range(n):
            w = H/2*(INT@(F[j]*vals[j])); vals.append(-(acc+w)); acc += w[-1]
        xi = PW(-a, H, vals); new = xi(P+t)-xi(np.array([P]))[0]*xp(P+t)/xp(np.array([P]))[0]; nn = np.abs(new).max(); lamb.append((new*h).sum()/(h*h).sum()); h = new/nn
    return lamb[-1], lamb[-2]
print('second Floquet multiplier:', [(a, '%.6f' % multiplier(a)[0]) for a in (1.7, 2.0, 2.5, 3.0, 3.5, 4.0)])
a0 = 3.2; x, P0, z, e = orbit(a0, M=120); n = 4096; th = np.arange(n)/n; X0 = lambda q: x(np.mod(q, 1)*P0)
Xd = lambda q: np.cos(2*np.pi*q)*.7+np.sin(6*np.pi*q+.3)*.2; Xdp = lambda q: -2*np.pi*.7*np.sin(2*np.pi*q)+6*np.pi*.2*np.cos(6*np.pi*q+.3); pd = 1.7
X0p = lambda q: P0*(1-np.exp(X0(q-a0/P0)))                                     # X0' from the equation
def G(h):
    p = P0+h*pd; return (X0p(th)+h*Xdp(th))-p*(1-np.exp(X0(th-a0/p)+h*Xd(th-a0/p)))
h = 1e-5; num = (G(h)-G(-h))/(2*h); r = a0/P0; E = np.exp(X0(th-r)); ana = Xdp(th)-pd*(1-E)+P0*E*(Xd(th-r)+a0*pd/P0**2*X0p(th-r))
print('derivative of G: max |numerical - formula| = %.2e (size %.2e)' % (abs(num-ana).max(), abs(ana).max()))
# general (Xdot, pdot): xi'(s) + F(s-a) xi(s-a) must equal (first component of DG)(s/P0)/P0, and xi(s+P0) - xi(s) + pdot x0'(s) = 0
xp = lambda s: 1-np.exp(X0((s-a0)/P0)); xi = lambda s: Xd(s/P0)-pd/P0*s*xp(s); s = th*P0+.0; k = 1e-5
lhs = (xi(s+k)-xi(s-k))/(2*k)+np.exp(X0((s-a0)/P0))*xi(s-a0); q = s/P0; E = np.exp(X0(q-r)); DG = Xdp(q)-pd*(1-E)+P0*E*(Xd(q-r)+a0*pd/P0**2*X0p(q-r))
print('reduction to (5.8): max |xi\' + F xi(.-a) - DG/P0| = %.2e;  period relation: %.2e' % (abs(lhs-DG/P0).max(), abs(xi(s+P0)-xi(s)+pd*xp(s)).max()))
