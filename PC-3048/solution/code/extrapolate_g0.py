"""Limit g0 -> 0 of the full-memory lattice model (test_critical.py) from the full model alone, against equation (U).  r = -0.65, h = -0.07, L = 16, a = 1.
Time l at which <g>/g0 passes a level, quadratic in 1/l0 = (mu3 g0/zeta(2))^(1/2) through g0 = 0.025, 0.0125, 0.00625.   usage: extrapolate_g0.py  (reads ../data/test_critical_L16.npz, ../data/test_critical_L16b.npz)"""
import os, numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data'); A, B = (np.load(os.path.join(D, f'test_critical_L16{x}.npz')) for x in ('', 'b')); G = np.array([0.1, 0.05, 0.025, 0.0125, 0.00625]); il = np.sqrt(G/3/(np.pi**2/6)); LV = (1.0, 0.65, 0.4, 0.0, -0.4, -0.7); dev = []
cr = lambda f, v: np.interp(-v, -f[1], f[0])
for s in range(4):
    F = [(A if g > 0.02 else B)[f'full_-0.07_{s}_{g:g}'] for g in G]; U = A[f'mini_-0.07_{s}']; print(f'sample {s}:  level   '+' '.join(f'g0={g:<8g}' for g in G)+' extrapolated   (U)')
    for v in LV:
        y = np.array([cr(f, v) for f in F]); e = np.polyfit(il[2:], y[2:], 2)[-1]; u = cr(U, v); dev.append(e-u); print(f'           {v:+.2f}   '+' '.join(f'{x:<11.3f}' for x in y)+f' {e:.3f}       {u:.3f}')
print(f'extrapolated - (U): largest {max(map(abs, dev)):.3f}, rms {np.sqrt(np.mean(np.square(dev))):.3f}')
