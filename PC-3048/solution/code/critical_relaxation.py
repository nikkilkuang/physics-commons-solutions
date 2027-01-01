"""Relaxation curves near the shifted singularity (output of relax.py), Sec. 12.
For every field: <g> at chosen times with the error from sample-to-sample scatter, slope -d<g>/dln(l) over a factor 1.44 in l, ratio <v^2>/<v> (v = -dg/dl), fraction of samples
that crossed <g>=0, time l* at which the averaged curve crosses 0, and the range of l over which it falls from 0.4 to -0.4.
usage: critical_relaxation.py file.npz ..."""
import sys, numpy as np
P = [2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384]
def table(fn):
    z = np.load(fn); D, g = z['D'], z['grid']; L, a = int(z['L']), float(z['a']); pts = [p for p in P if p <= g[-1]]; ix = [int(np.argmin(abs(g-p))) for p in pts]; ns = D.shape[2]
    for i, r in enumerate(z['rs']):
        print(f'L={L} a={a} r={r:.3f}, {ns} samples\n   l =                ', ' '.join('%6g' % p for p in pts))
        for j, h in enumerate(z['hs']):
            if not np.any(D[i, j]): continue
            m, v, v2 = D[i, j, :, 0], D[i, j, :, 2], D[i, j, :, 3]; M = m.mean(0); e = m.std(0)/max(1, ns-1)**.5; at = lambda y, x: y[int(np.argmin(abs(g-x)))]
            sl = [(at(M, p/1.2)-at(M, p*1.2))/(2*np.log(1.2)) if p*1.2 <= g[-1] else np.nan for p in pts]; av = lambda y, p: y.mean(0)[(g > p/1.1) & (g < p*1.1)].mean(); c = np.where(M < 0)[0]; x = lambda q: np.interp(-q, -M, g) if M[-1] < q else np.nan
            t = np.array([np.interp(0, -y, g) for y in m if y[-1] < 0])
            print(f' h={h:+.4f} <g>           ', ' '.join('%6.3f' % M[k] for k in ix)); print('           (error)       ', ' '.join('%6.3f' % e[k] for k in ix)); print('           -d<g>/dln l   ', ' '.join('%6.3f' % s for s in sl)); print('           <v^2>/<v>     ', ' '.join('%6.3f' % (av(v2, p)/max(av(v, p), 1e-9)) for p in pts))
            print(f'           crossed 0: {len(t)}/{ns}' + (f', mean time {t.mean():.1f}+-{t.std()/max(1, len(t)-1)**.5:.1f}' if len(t) else '') + f';  averaged curve: 0 at l={x(0.):.1f}, from 0.4 to -0.4: {x(.4):.1f} ... {x(-.4):.1f}')
if __name__ == '__main__':
    for f in sys.argv[1:]: table(f)
