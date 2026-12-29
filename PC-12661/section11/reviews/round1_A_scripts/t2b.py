"""Tests of Lemma B.3 (lines, injectivity, area formula (B0.4)), Lemma B.4 and B1a on explicit surfaces."""
import numpy as np, sys
from concurrent.futures import ProcessPoolExecutor
from surf import Surf
SPEC = {
 'part I (one sigma)':            ([], [(0., 1.)], 12),
 'disc, 2 sigma':                 ([], [(-1.5, .9), (1.2, .7)], 9),
 'disc, 3 sigma':                 ([], [(-2.5, .8), (0.1, .7), (2.1, .9)], 7),
 'annulus: sigma between pair':   ([(-2., .6, 2.2, .5)], [(0.1, .7)], 7),
 'annulus: circle of axis+sigma': ([(-.2, .5, 1.6, .5)], [(-2.0, .8)], 7),
 'one-holed torus + sigma':       ([(-2.6, .45, .3, .5), (-1.1, .5, 1.7, .45)], [(3.2, .5)], 6),
 'genus 1 + axis circle + 2 sig': ([(-2.6, .4, -.2, .4), (-1.4, .4, .9, .4), (2.2, .35, 3.6, .35)], [(-4., .5), (4.8, .4)], 5),
}
def make(name):
    p, q, d = SPEC[name]; s = Surf(p, q, d)
    k = np.abs(s.res) > 1e-9
    for n in ('pole', 'res', 'sg'): setattr(s, n, getattr(s, n)[k])
    return s
def follow_up(s, w, smax, m, R, h=.02):
    """follow the gradient line of w upwards by the Newton-corrected steps in Zbar; return zhat, number of crossings, max |w| history"""
    w = complex(w); cross = 0; Z = complex(s.Zb(w)); left = False
    while True:
        if Z.real > m and abs(w) > 2*R: return Z.imag, cross, w
        d = complex(s.dZb(w)); st = min(h, .05*abs(d)*max(w.imag, .05)+1e-4)*(1 if abs(w) < 2*R else 5)
        if abs(d) < 1e-5: return None, cross, w
        target = Z+st; w1 = w+st/d
        for _ in range(3):
            w1 = w1-(complex(s.Zb(w1))-target)/complex(s.dZb(w1))
        w = w1; Z = target
        if not s.inF(w):
            for (c, r, i) in s.circ:
                if abs(w-c) < r and s.gens[i][1]: w = c+(w-c)*r/abs(w-c)*(1+1e-12)   # sigma: numerically tangential
            w2 = s.fold(w)
            if w2 != w: cross += 1
            w = w2; Z = complex(s.Zb(w))
def job(a):
    name, seed, n = a; s = make(name); g = np.random.default_rng(seed)
    R = max(abs(c)+r for c, r, i in s.circ)*1.0001
    th = np.linspace(1e-3, np.pi-1e-3, 2001); m = s.rho(R*np.exp(1j*th)).max()
    c0, s0 = 1.3*R, 1.1*R; B = 5.2*R
    A = 0; tot = 0; sup = 0; cr = 0; bad = 0; nin = 0; inside = 0; maxin = 0
    X = g.uniform(-B, B, n)+1j*g.uniform(0, B, n); vol = 2*B*B
    for w in X:
        if not s.inF(w): continue
        r0 = float(s.rho(w))
        if abs(w) <= R: maxin = max(maxin, r0)
        z = None
        if abs(w) < 2*R or r0 < s0:
            z, c, _ = follow_up(s, w, None, m, R)
            if z is None: bad += 1; continue
            cr += c > 0
            if abs(w) < 2*R: sup = max(sup, abs(z)); inside += 1
            if r0 < s0 and abs(z) < c0: A += abs(complex(s.dZb(w)))**2
    return A*vol, n, sup, cr, bad, inside, m, R, maxin, 2*c0*s0
if __name__ == '__main__':
    N = 700; np_ = int(sys.argv[1]) if len(sys.argv) > 1 else 60; sel = [list(SPEC)[int(k)] for k in sys.argv[2].split(',')] if len(sys.argv) > 2 else list(SPEC)
    for name in sel:
        with ProcessPoolExecutor(np_) as ex: r = list(ex.map(job, [(name, k, N) for k in range(120)]))
        v = np.array([x[0]/x[1] for x in r]); R = r[0][7]; ex_ = r[0][9]
        print(f"{name:34s} R={R:.3f} max_(r=R) rho/(pi R)={r[0][6]/np.pi/R:.4f}  max inside/max on r=R={max(x[8] for x in r)/r[0][6]:.4f}  sup|zhat|/R on B_2R={max(x[2] for x in r)/R:.3f}"
              f"  area test: {v.mean():.3f} +- {v.std()/np.sqrt(len(v)):.3f} exact {ex_:.3f}  lines crossing a pairing {sum(x[3] for x in r)} of {sum(x[5] for x in r)}, stopped at crit. pts {sum(x[4] for x in r)}", flush=True)
