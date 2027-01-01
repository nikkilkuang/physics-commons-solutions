"""Sec. 13: relaxations of (U) above the critical field (sigma > sigma_c), d = 4 (r = -2.75, L = 32) and d = 5 (r = -2.04, L = 16), 8 samples, large lattice constant.  Test of (8.1) for dsigma > 0:
   y = (<g>-gc)/D^(1/delta) as a function of D^phi l for three distances D = h - h_c, with gc and 1/delta of the final states and phi of the decays below h_c (nothing fitted here);
   the same in the measure used below h_c: times at which y has fallen to the heights Y, ratio of the largest to the smallest of D^phi l for the three distances, and the phi for which ln(D^phi l) differs least (with its standard deviation, error from jackknife);
   both sides treated alike, for three assumed values of h_c: gc, 1/delta and the amplitudes A+, A- fitted to the final states for 0.01 < |h-h_c| < 0.1, phi from the times at equal y above (y = A+ + 0.2, 0.15, 0.1, 0.05) and below h_c (y = 0.9, 0.5, 0, -0.4, -0.7; files without 'up'), errors: jackknife over the samples, with a new fit each time;
   phi from the approach to the final state: time at which (<g> - <g>_final)/D^(1/delta) has fallen to u; <g>_final: static branch of the same sample.  Errors: jackknife over the samples.
data: ../data/lattice_d4_L32_r275up_s?.npz, lattice_d5_L16_r204up_s?.npz, made with the samples of lattice_d4_L32_r275, lattice_d5_L16_r204 by
   python3 lattice_jumps.py add 8 x 300 0.1 1.0 files    with x = -0.1019, -0.0319, -0.0119 (d = 4);   ... add 8 x 300 0.1 0.7 files    with x = -0.1011, -0.0311, -0.0111 (d = 5)   (field: largest drop of the sample - x)
usage: python3 above_critical.py      (output: above_critical.out)"""
import os, glob, numpy as np
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', '')
U = np.array([.3, .2, .1, .05, .03]); X = np.array([.5, 1, 2, 4, 8])


def curve(C, I, l): return np.mean([np.interp(l, C[i][0], C[i][1], right=C[i][1][-1]) for i in I], 0)


def time(C, I, D, b, u):
    """time at which the mean of <g> - <g>_final has fallen to u D^b"""
    l = np.geomspace(2, min(C[i][0][-1] for i in I), 800); m = (curve(C, I, l)-np.mean([C[i][2] for i in I]))/D**b; k = np.argmax(m < u); return np.interp(u, m[[k, k-1]], l[[k, k-1]]) if m.min() < u and k > 0 else np.nan


def final(Z, I, hc):
    """gc, 1/delta, A+, A- of the static branch; hc relative to the largest drop of each sample"""
    x = np.geomspace(.01, .1, 15); y = np.concatenate([np.mean([np.interp(float(Z[i]['hi'])+hc+e*x, Z[i]['H'][::-1], Z[i]['M'][::-1]) for i in I], 0) for e in (1, -1)]); best = None
    for k in np.arange(.05, .35, .001):
        A = np.stack([np.ones(30), np.r_[x**k, 0*x], np.r_[0*x, -x**k]], 1); c = np.linalg.lstsq(A, y, rcond=None)[0]; q = np.sum((A@c-y)**2)
        if best is None or q < best[0]: best = (q, c[0], k, c[1], c[2])
    return best[1:]


def phi(C, I, Ds, g, k, Y):
    """exponent of the time at which the mean passes g + Y D^k, mean over Y"""
    t = []
    for D, c in zip(Ds, C): l = np.geomspace(1.5, min(c[i][-1, 0] for i in I), 1500); m = np.mean([np.interp(np.log(l), np.log(c[i][:, 0]), c[i][:, 1]) for i in I], 0); j = np.array([np.argmax(m < g+u*D**k) for u in Y]); t.append(np.where(j > 0, np.log(l[j]), np.nan))
    return -np.polyfit(np.log(Ds), np.array(t), 1)[0].mean()


for name, pre, xs, shift, b, gc, phs in (('d = 4, r = -2.75', 'd4_L32_r275up', (-.1019, -.0319, -.0119), .0019, .099, -.82, (1.02, .98)), ('d = 5, r = -2.04', 'd5_L16_r204up', (-.1011, -.0311, -.0111), .0011, .172, -.33, (.90,))):
    Z = [np.load(f) for f in sorted(glob.glob(DATA+f'lattice_{pre}_s?.npz'))]; N = list(range(len(Z))); R = []; print(f'{name}, {len(Z)} samples, gc = {gc}, 1/delta = {b}')
    for x in xs: R.append((-x-shift, [(z[f'd{x}'][:, 0], z[f'd{x}'][:, 1], np.interp(float(z['hi'])-x, z['H'][::-1], z['M'][::-1])) for z in Z]))
    for D, C in R: print(f'   D = {D:.3f}: runs end at l = {min(c[0][-1] for c in C):.0f} to {max(c[0][-1] for c in C):.0f} with <g> = {np.mean([c[1][-1] for c in C]):.4f}; static branch {np.mean([c[2] for c in C]):.4f}, i.e. y = {(np.mean([c[2] for c in C])-gc)/D**b:.3f}')
    for ph in phs:
        print(f'   y at D^{ph} l = '+' '.join(f'{x:g}' for x in X))
        for D, C in R: l = X/D**ph; print(f'      D = {D:.3f}:  '+'  '.join(f'{v:.3f}' for v in (curve(C, N, l)-gc)/D**b)+'     l = '+' '.join(f'{v:.0f}' for v in l))
    Y = np.array([2.8, 2.75, 2.7, 2.65, 2.62]) if name[4] == '4' else np.array([2.6, 2.4, 2.3, 2.2, 2.1])
    def equal(I, e0):
        """ln of the time at which y = Y, for the three distances"""
        L = []
        for D, C in R: l = np.geomspace(1.5, min(C[i][0][-1] for i in I), 1500); m = (curve(C, I, l)-gc)/(D+e0)**b; L.append([np.log(l[np.argmax(m < u)]) if (m < u).any() else np.nan for u in Y])
        return np.array(L)
    def best(L, e0):
        w = np.log([D+e0 for D, C in R]); w = w-w.mean(); M = L-L.mean(0); ph = -(w[:, None]*M).sum()/((w**2).sum()*M.shape[1]); return ph, np.sqrt(np.mean((M+ph*w[:, None])**2))
    for e0 in (0, .001):
        L = equal(N, e0); w = np.log([D+e0 for D, C in R])[:, None]; ph, sd = best(L, e0); ej = np.std([best(equal([i for i in N if i != k], e0), e0)[0] for k in N])*(len(N)-1)**.5
        print(f'   equal height, h_c lower by {e0}: y = '+' '.join(f'{u:g}' for u in Y)+f':  largest/smallest D^{phs[0]} l  '+'  '.join(f'{v:.2f}' for v in np.exp(np.ptp(L+phs[0]*w, axis=0)))+f';  best phi = {ph:.3f}({ej*1000:.0f}), standard deviation in ln l {sd*100:.1f} %')
    B = [np.load(f) for f in sorted(glob.glob(DATA+f'lattice_{pre[:-2]}_s?.npz'))]; cu = [[z[f'd{x}'] for z in Z] for x in xs]; cd = [[z[k] for z in B] for k in ('d0.1', 'd0.03', 'd0.01')]
    assert all(float(p['hi']) == float(q['hi']) for p, q in zip(Z, B))
    for hc in (shift, shift-.001, 0.):
        def both(I): g, k, Ap, Am = final(B, I, hc); return np.array([g, k, Ap, Am, phi(cu, I, [-x-hc for x in xs], g, k, Ap+np.array([.2, .15, .1, .05])), phi(cd, I, [x+hc for x in (.1, .03, .01)], g, k, np.array([.9, .5, 0, -.4, -.7]))])
        v = both(N); J = np.array([both([i for i in N if i != k]) for k in N]); e = np.std(J, 0)*(len(N)-1)**.5; print(f'   h_c = field of the largest drop + {hc:.4f}: gc = {v[0]:.3f}, 1/delta = {v[1]:.3f}, A+ = {v[2]:.2f}, A- = {v[3]:.2f};  phi above {v[4]:.3f}({e[4]*1000:.0f}), below {v[5]:.3f}({e[5]*1000:.0f})')
    print('   time at which (<g> - <g>_final)/D^(1/delta) = '+' '.join(f'{u:g}' for u in U)); T = []
    for D, C in R: T.append((D, np.array([time(C, N, D, b, u) for u in U]), np.array([[time(C, [i for i in N if i != k], D, b, u) for u in U] for k in N]))); print(f'      D = {D:.3f}:  '+'  '.join(f'{v:6.1f}' for v in T[-1][1]))
    for e0 in (0, .001):         # the same with h_c lower by 0.001, its error
        if e0: print(f'   h_c lower by {e0}:')
        for (D1, t1, J1), (D2, t2, J2) in zip(T, T[1:]):
            t1, J1, t2, J2 = (np.array(v) for v in (t1, J1, t2, J2)) if not e0 else (np.array([time(C, N, D+e0, b, u) for u in U]) if k == 0 else np.array([[time(C, [i for i in N if i != m], D+e0, b, u) for u in U] for m in N]) for D, C in [q for q in R if q[0] in (D1, D2)] for k in (0, 1)); f = lambda p, q: np.log(q/p)/np.log((D1+e0)/(D2+e0)); print(f'      phi between D = {D1+e0:.3f} and {D2+e0:.3f}:  '+'  '.join(f'{v:.2f}({e*100:.0f})' for v, e in zip(f(t1, t2), np.std(f(J1, J2), 0)*(len(N)-1)**.5)))
