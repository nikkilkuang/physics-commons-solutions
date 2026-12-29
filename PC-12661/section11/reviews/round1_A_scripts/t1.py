import numpy as np
from surf import Surf
S = {
 'part I (one sigma)':            Surf([], [(0., 1.)], 12),
 'disc, 2 sigma':                 Surf([], [(-1.5, .9), (1.2, .7)], 9),
 'disc, 3 sigma':                 Surf([], [(-2.5, .8), (0.1, .7), (2.1, .9)], 7),
 'annulus: sigma between pair':   Surf([(-2., .6, 2.2, .5)], [(0.1, .7)], 8),
 'annulus: circle of axis+sigma': Surf([(-.2, .5, 1.6, .5)], [(-2.0, .8)], 8),
 'one-holed torus + sigma':       Surf([(-2.6, .45, .3, .5), (-1.1, .5, 1.7, .45)], [(3.2, .5)], 7),
 'genus 1 + axis circle + 2 sig': Surf([(-2.6, .4, -.2, .4), (-1.4, .4, .9, .4), (2.2, .35, 3.6, .35)], [(-4., .5), (4.8, .4)], 6),
}
rng = np.random.default_rng(1)
for name, s in S.items():
    x = rng.uniform(-6, 6, 40)+1j*rng.uniform(.05, 6, 40); x = x[s.inF(x)]
    # invariance under generators, Neumann on sigma, zero on axis
    e1 = 0
    for (c, r, i) in s.circ:
        ph = np.linspace(.1, np.pi-.1, 50); w = c+r*np.exp(1j*ph); g, a = s.gens[i]; z = np.conj(w) if a else w
        e1 = max(e1, np.abs(s.rho(w)-s.rho((g[0,0]*z+g[0,1])/(g[1,0]*z+g[1,1]))).max())
        if a: # sigma: Im Zb const
            v = s.Zb(w).imag; e1 = max(e1, np.ptp(v))
    print(f"{name:34s} elements {s.n:7d}  invariance/Neumann residual {e1:.1e}  rho>0 {bool((s.rho(x)>0).all())}")
