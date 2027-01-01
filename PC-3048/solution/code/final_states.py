"""Secs. 12, 13: exponent 1/delta from the final states of (U) above and below the critical field h_c, without an assumption on g_c:
   D(x) = <g>(h_c+x) - <g>(h_c-x) = (A+ + A-) x^(1/delta);  printed: D and its local exponent dlnD/dlnx between neighbouring x.
d = 3 (lattice constant 1, r = -0.65): above h_c the static branch of branch_sor.py (L = 64: 64 samples; L = 128: 32 samples), below h_c the last <g> of the relaxations of relax.py (L = 128, 256).
      A regular part also contributes: fit D = B x^e + 2 c x. The singular part must grow with x, so 2c is at most the slope of D at the largest x (printed).
d = 4, 5 (large lattice constant): static branches of lattice_jumps.py.     usage: python3 final_states.py      (output: final_states.out)"""
import os, glob, numpy as np
from scipy.optimize import least_squares
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '')


def branch3(L):
    z = np.load(D+f'jumps_a1_L{L}.npz'); n = z['J'].shape[1]; i = [k for k, r in enumerate(z['rs']) if abs(r+.65) < 1e-6][0]; X = [(h[np.isfinite(h)][::-1], m[np.isfinite(h)][::-1]) for h, m in zip(z['HC'][i*n:(i+1)*n], z['MC'][i*n:(i+1)*n])]
    def up(u): v = np.array([np.interp(u, h, m, right=np.nan) for h, m in X]); return v.mean(), v.std(ddof=1)/n**.5
    return up


if __name__ == '__main__':
    up = {L: branch3(L) for L in (64, 128)}; low = {}
    for L in (128, 256):
        z = np.load(D+f'relax_r065_L{L}.npz'); E = z['D'][0][:, :, 0]
        for j, h in enumerate(z['hs']): e = E[j, :, -1]; low[L, round(float(h), 4)] = (e.mean(), e.std(ddof=1)/len(e)**.5, len(e))
    print('d = 3, r = -0.65: <g> above h_c, L = 64 and L = 128:  '+'  '.join(f'{h:+.3f}: {up[64](h)[0]:.3f} {up[128](h)[0]:.3f}' for h in (.005, 0, -.004, -.006)))
    print('   last <g> below h_c:  '+'  '.join(f'h={h:+.3f} (L={L}): {v[0]:.3f} ({v[1]:.3f})' for (L, h), v in low.items() if h < -.017))
    for hc in (-.0155, -.0158, -.0161):
        R = []
        for L, h in ((256, -.02), (128, -.024), (128, -.03), (128, -.04), (128, -.055)):
            x = hc-h; u = hc+x; a = up[128](u)[0] if u <= .005 else up[64](u)[0]
            if u < -.0078 or u > .0301: continue          # below -0.0078 some samples have already jumped
            R.append((x, a-low[L, h][0]))
        R = np.array(R); e = np.diff(np.log(R[:, 1]))/np.diff(np.log(R[:, 0])); print(f'   h_c={hc}: x = '+' '.join(f'{x:.4f}' for x in R[:, 0])+'   D = '+' '.join(f'{x:.3f}' for x in R[:, 1])+'   local exponent '+' '.join(f'{x:.3f}' for x in e)+f'   half the slope of D at the largest x: {(R[-1, 1]-R[-2, 1])/(R[-1, 0]-R[-2, 0])/2:.2f}')
        q = least_squares(lambda p: p[0]*R[:, 0]**p[1]-R[:, 1], [1.5, .02]); print(f'      without a regular part: 1/delta = {q.x[1]:+.3f}, rms deviation {np.sqrt(np.mean(q.fun**2)):.4f}'); q = least_squares(lambda p: p[0]*R[:, 0]**p[1]+2*p[2]*R[:, 0]-R[:, 1], [1.5, .02, .5], x_scale=[1, .01, 1]); print(f'      with a regular part 2cx, c free ({q.x[2]:.2f}): 1/delta = {q.x[1]:+.3f}, rms deviation {np.sqrt(np.mean(q.fun**2)):.4f}')
        for c in (.5, .75, 1.): q = least_squares(lambda p: p[0]*R[:, 0]**p[1]+2*c*R[:, 0]-R[:, 1], [1.5, .02]); print(f'      with a regular part 2cx, c={c}: 1/delta = {q.x[1]:+.3f}, rms deviation {np.sqrt(np.mean(q.fun**2)):.4f}')
    print('d = 4, 5: shift of h_c above the mean field of the largest drop as in lattice_jumps.out; x = 0.005 0.01 0.02 0.04 0.08 0.13'); x = np.array([.005, .01, .02, .04, .08, .13])
    for n, p, s in (('d = 4, L = 32, r = -2.65', 'd4_L32_r265', .0011), ('d = 4, L = 32, r = -2.70', 'd4_L32_r270', .0014), ('d = 4, L = 32, r = -2.75', 'd4_L32_r275', .0019), ('d = 5, L = 16, r = -2.00', 'd5_L16_r200', .0011), ('d = 5, L = 16, r = -2.04', 'd5_L16_r204', .0011), ('d = 5, L = 16, r = -2.08', 'd5_L16_r208', .0011)):
        Z = [np.load(f) for f in sorted(glob.glob(D+f'lattice_{p}_s?.npz'))]; M = lambda h, I: np.mean([np.interp(h, Z[i]['H'][::-1], Z[i]['M'][::-1]) for i in I], 0); N = range(len(Z))
        def ex(sh, I): hc = np.mean([float(Z[i]['hi']) for i in I])+sh; d = M(hc+x, I)-M(hc-x, I); return d, np.diff(np.log(d))/np.diff(np.log(x))
        d, e = ex(s, N); er = np.std([ex(s, [i for i in N if i != k])[1] for k in N], 0)*(len(Z)-1)**.5; print(f'{n}: D = '+' '.join(f'{v:.3f}' for v in d)+'   local exponent '+' '.join(f'{a:.3f}({b*1e3:.0f})' for a, b in zip(e, er))); print('      h_c lower / higher by 0.001: '+' / '.join(' '.join(f'{v:.3f}' for v in ex(s+t, N)[1]) for t in (-.001, .001)))
        y = np.geomspace(.01, .1, 40); hc = np.mean([float(z['hi']) for z in Z])+s; W = M(hc+y, N)-M(hc-y, N); q = least_squares(lambda p: p[0]*y**p[1]+2*p[2]*y-W, [3, .1, 0], x_scale=[1, .01, 1]); print(f'      0.01 < x < 0.1 with a regular part 2cx, c free ({q.x[2]:+.2f}): 1/delta = {q.x[1]:.3f}, rms deviation {np.sqrt(np.mean(q.fun**2)):.4f}')
