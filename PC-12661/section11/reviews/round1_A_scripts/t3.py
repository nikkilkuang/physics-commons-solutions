"""Interval test of Lemma B.3(b),(c): follow the gradient line up from every point p of Gamma (all arcs and circles of the axis), get zhat(p).
Claim: p -> zhat(p) is injective off finitely many p, covers R, preserves the measure |dzhat| = |grad rho| dl on Gamma.
So the image intervals of the pieces of Gamma must tile R exactly once (an interval exchange).
Also: Lemma B.4 on Gamma cap B_2R, m(Gamma') <= 8.4 R, period of zbar along the axis circles, maximum of rho on B_R."""
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from surf import Surf
import t2
SPEC = {
 'annulus: sigma between pair':   ([(-1.6, .75, 1.75, .8)], [(0., .75)], 8),
 'annulus: circle of axis+sigma': ([(-.9, .95, 1.2, .95)], [(-2.7, .7)], 8),
 'one-holed torus + sigma':       ([(-2.6, .6, .3, .6), (-1.15, .65, 1.75, .6)], [(3.2, .6)], 6),
 'one-holed torus, sigma in the middle': ([(-2.4, .5, 1.3, .5), (-1.2, .5, 2.5, .5)], [(0., .5)], 6),
 'genus 1 + axis circle + 2 sig': ([(-2.6, .45, -.2, .45), (-1.4, .45, .9, .45), (2.2, .45, 3.5, .5)], [(-4., .6), (4.9, .6)], 5),
}
def mk(name):
    p, q, d = SPEC[name]; s = Surf(p, q, d); k = np.abs(s.res) > 3e-9
    for n in ('pole', 'res', 'sg'): setattr(s, n, getattr(s, n)[k])
    return s
def intervals(s, B):
    e = sorted((c-r, c+r) for c, r, i in s.circ); xs = [-B]
    out = []
    for a, b in e: out.append((xs[-1], a)); xs.append(b)
    out.append((xs[-1], B)); return out
def job(a):
    name, i, x = a; s = mk(name)
    R = max(abs(c)+r for c, r, _ in s.circ)*1.0001
    m = s.rho(R*np.exp(1j*np.linspace(1e-3, np.pi-1e-3, 1001))).max()
    eps = 1e-6; d = complex(s.dZb(x+1j*eps)); z, c, w = t2.follow_up(s, x+1j*eps, None, m, R)
    return i, x, (np.nan if z is None else z), c, abs(d)
if __name__ == '__main__':
    for name in SPEC:
        s = mk(name); R = max(abs(c)+r for c, r, _ in s.circ)*1.0001; I = intervals(s, 3*R); n = 160; jobs = []
        for i, (a, b) in enumerate(I):
            t = (np.arange(n)+.5)/n; jobs += [(name, i, a+(b-a)*(1-np.cos(np.pi*u))/2) for u in t]
        with ProcessPoolExecutor(10 if len(s.res) > 5000 else 40) as ex: r = list(ex.map(job, jobs, chunksize=8))
        r = np.array(r); th = np.linspace(1e-3, np.pi-1e-3, 1001); m = s.rho(R*np.exp(1j*th)).max()
        # measure of Gamma pieces: |Zb(b)-Zb(a)|, image: split at jumps
        seg = []
        for i, (a, b) in enumerate(I):
            q = r[r[:, 0] == i]; x, z = q[:, 1], q[:, 2]; Zx = s.Zb(x+1e-9j).imag    # zhat - Im Zb(x) is locally constant on a piece without jump
            off = z-Zx; k = np.where(np.abs(np.diff(off)) > 1e-3)[0]; st = np.concatenate(([0], k+1)); en = np.concatenate((k, [len(x)-1]))
            for u, v in zip(st, en):
                za, zb_ = s.Zb((a if u == 0 else x[u])+1e-9j).imag+off[u], s.Zb((b if v == len(x)-1 else x[v])+1e-9j).imag+off[v]
                seg.append((min(za, zb_), max(za, zb_), i, r[r[:, 0] == i][u, 3]))
        seg.sort(); over = max([seg[k][1]-seg[k+1][0] for k in range(len(seg)-1)]+[-9]); gap = max([seg[k+1][0]-seg[k][1] for k in range(len(seg)-1)]+[-9])
        inn = np.abs(r[:, 1]) < 2*R
        g = np.linspace(0, 1, 90); W = (np.linspace(-R, R, 241)[:, None]+1j*np.linspace(1e-3, R, 121)[None]).ravel(); W = W[s.inF(W) & (abs(W) <= R)]
        inside = max(s.rho(W[k:k+2000]).max() for k in range(0, len(W), 2000))
        print(f"{name:38s} R={R:.3f} pieces {len(seg)}, starting inside a pairing-crossing line: {sum(q[3] > 0 for q in seg)};  largest overlap of image intervals {over:.3f}, largest gap {gap:.3f} (grid resolution about {3*R*np.pi/n/2:.3f})")
        print(f"      sup |zhat|/R on Gamma cap B_2R = {np.nanmax(abs(r[inn, 2]))/R:.3f} (<4.2);  max_B_R rho/(pi R) = {inside/np.pi/R:.4f}, on r=R {m/np.pi/R:.4f};  total period-like jumps per piece: {[round(float(s.Zb(b+1e-9j).imag-s.Zb(a+1e-9j).imag), 3) for a, b in I]}", flush=True)
