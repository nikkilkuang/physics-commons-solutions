"""Figures of solution.md.  usage: figures.py [1] [2] [3] [4] [5] [6]   (reads the .npz files in ../data, writes ../figures/figN.png)"""
import os, sys; import numpy as np; os.environ.setdefault('MPLCONFIGDIR', '/tmp/mpl'); import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from log_window import window, mean_field, fine
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data'); OUT = os.path.join(HERE, '..', 'figures'); load = lambda f: np.load(os.path.join(DATA, f))
INK, INK2, GRID, SURF = '#191919', '#666666', '#e4e4e4', '#ffffff'; BLUE, ORANGE, AQUA = '#257de0', '#f47230', '#00b894'; RAMP = ['#84b9f3', '#519ced', '#2370cd', '#0e3d7e']      # ordinal ramp for ordered fields
plt.rcParams.update({'font.family': 'sans-serif', 'font.size': 9, 'axes.edgecolor': GRID, 'axes.labelcolor': INK, 'xtick.color': INK2, 'ytick.color': INK2, 'text.color': INK, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True,
    'grid.color': GRID, 'grid.linewidth': 0.7, 'lines.linewidth': 1.8, 'lines.solid_capstyle': 'round', 'axes.titlesize': 9.5, 'axes.titlelocation': 'left', 'legend.frameon': False, 'legend.fontsize': 8, 'figure.facecolor': SURF, 'axes.facecolor': SURF, 'savefig.dpi': 200, 'axes.axisbelow': True})
def fig1():
    z = load('path_r0_L64.npz'); hs = list(z['hs']); M = lambda h: np.interp(fine, z['grid'], z['D'][0, int(np.argmin(abs(np.array(hs)-h))), :, 0].mean(0)); from hartree import hartree
    f, ax = plt.subplots(1, 2, figsize=(8.6, 3.5), constrained_layout=True)
    for h, c in zip((0, -0.05, -0.2, -1), RAMP):
        k = fine < 9.5; m0 = mean_field(h) if h else 4/fine**2; ax[0].plot(fine[k], m0[k], color=c, lw=1.2, ls=(0, (4, 2.5))); ax[0].plot(fine[k], M(h)[k], color=c); ax[0].annotate(f'{h:g}'.replace('-', '−'), (9.5, M(h)[k][-1]), xytext=(5, 0), textcoords='offset points', va='center', color=INK2, fontsize=8)
    ax[0].annotate('σ/σ$_G$', (9.5, 0.22), xytext=(2, 0), textcoords='offset points', color=INK2, fontsize=8, va='center'); ax[0].plot([], [], color=INK2, label='with fluctuations (lattice)'); ax[0].plot([], [], color=INK2, lw=1.2, ls=(0, (4, 2.5)), label='mean field'); ax[0].legend(loc='upper right')
    ax[0].set(xlim=(1, 10.6), ylim=(-1.15, 2), xticks=(2, 4, 6, 8), xlabel='ln t / ℓ$_0$', ylabel='⟨g⟩ / g$_0$', title='a  Relaxation at μ$_1$ = 0')
    H = np.array([h for h in hs if h < 0]); a = -H; W = [window(M(h), 0.2)[2] for h in H]; hh = -np.geomspace(0.01, 3, 25); ax[1].plot(-hh, [window(mean_field(h), 0.2)[2] for h in hh], color=INK2, lw=1.4, ls=(0, (4, 2.5)), label='mean field'); ax[1].plot(-hh, [window(hartree(h), 0.2)[2] for h in hh], color=ORANGE, label='self-consistent one loop, Eq. (11.1)')
    ax[1].plot(a, W, 'o', color=BLUE, ms=6.5, mec=SURF, mew=1.2, label='lattice'); ax[1].set(xscale='log', ylim=(0, 3.4), xlabel='|σ| / σ$_G$', ylabel='width in ln t / ℓ$_0$', title='b  Window of the logarithmic law'); ax[1].legend(loc='upper right'); ax[1].set_xticks([0.01, 0.1, 1]); ax[1].set_xticklabels(['0.01', '0.1', '1']); ax[1].minorticks_off()
    f.savefig(os.path.join(OUT, 'fig1.png')); plt.close(f)
def drift(t, g, w=0.35):
    """-d<g>/d ln l from differences over a window of width w in ln l"""
    x = np.log(t); u = np.arange(np.log(1.5), x[-1]-w/2, 0.05); return np.exp(u), (np.interp(u-w/2, x, g)-np.interp(u+w/2, x, g))/w
def fig2():
    zs = [load(f) for f in ('relax_r065_L128.npz', 'relax_r065_L256.npz', 'relax_r065_L512.npz') if os.path.exists(os.path.join(DATA, f))]; best = {}
    for z in zs:
        for j, h in enumerate(z['hs']): best[round(float(h), 4)] = (z['grid'], z['D'][0, j, :, 0].mean(0), z['D'][0, j, :, 0].std(0)/np.sqrt(z['D'].shape[2]-1))
    f, ax = plt.subplots(1, 3, figsize=(11.4, 3.5), constrained_layout=True); lab = lambda h: f'{h:g}'.replace('-', '−')
    for h, c, x in zip((-0.2, -0.055, -0.02, -0.016), RAMP[::-1], ((5.0, 0, 7, 0), (16.7, 0, 7, 0), (280, 0, 7, 0), (300, .645, 0, 9))):
        t, g, e = best[h]; k = t > 1.2; ax[0].plot(t[k], g[k], color=c); ax[0].annotate(lab(h), x[:2], xytext=x[2:], textcoords='offset points', color=INK2, fontsize=8, va='center')
    ax[0].plot([], [], ' ', label='numbers: σ/σ$_G$'); ax[0].legend(loc='upper right', handlelength=0); ax[0].set(xscale='log', ylim=(-1, 2), xlabel='ln t / ℓ$_0$', ylabel='⟨g⟩ / g$_0$', title='a  Relaxation at μ$_1$ = −0.65 μ$_3$g$_0^2$'); ax[0].set_xticks([2, 5, 10, 20, 50, 100, 200]); ax[0].set_xticklabels(['2', '5', '10', '20', '50', '100', '200']); ax[0].minorticks_off()
    t, g, e = best[-0.016]; u, d = drift(t, g); k = u < 350; ax[1].plot(u[k], d[k], color=BLUE, label='lattice, σ = −0.016 σ$_G$'); x = np.geomspace(1.5, 340, 80); ax[1].plot(x, 8/x**2, color=INK2, lw=1.4, ls=(0, (4, 2.5)), label='mean-field law 1/ln$^2$t'); ax[1].plot(x[x > 4], 0.77*0.015*x[x > 4]**-0.015, color=ORANGE, lw=1.4, label='Eq. (12.2), θ = 0.015')
    ax[1].set(xscale='log', yscale='log', ylim=(5e-4, 6), xlabel='ln t / ℓ$_0$', ylabel='−d⟨g⟩ / d ln ln t', title='b  Drift at the singularity'); ax[1].legend(loc='upper right'); ax[1].set_xticks([2, 5, 10, 20, 50, 100, 200]); ax[1].set_xticklabels(['2', '5', '10', '20', '50', '100', '200']); ax[1].minorticks_off()
    hs = [h for h in sorted(best) if best[h][1].min() < -0.5 and -0.06 < h < -0.0179]; cols = RAMP if len(hs) <= 4 else plt.matplotlib.colors.LinearSegmentedColormap.from_list('b', RAMP)(np.linspace(0, 1, len(hs)))
    for h, c in zip(hs, cols): t, g, e = best[h]; l0 = np.interp(0, -g[t > 2.5], t[t > 2.5]); k = t > 2; ax[2].plot(t[k]/l0, g[k], color=c, label=lab(h))
    ax[2].set(xlim=(0, 2), ylim=(-1, 1.2), xlabel='ln t / ln t$_*$', ylabel='⟨g⟩ / g$_0$', title='c  Final decay, time in units of ln t$_*$'); ax[2].legend(title='σ/σ$_G$', loc='upper right', title_fontsize=8); f.savefig(os.path.join(OUT, 'fig2.png')); plt.close(f)
def fig3():
    f, ax = plt.subplots(1, 2, figsize=(8.6, 3.5), constrained_layout=True); rng = np.random.default_rng(0)
    for L, c in zip((16, 32, 64, 128), RAMP):
        z = load(f'jumps_a1_L{L}.npz'); k = [i for i in range(len(z['rs'])) if np.any(z['J'][i])]; o = sorted(k, key=lambda i: z['rs'][i]); r = z['rs'][o]; J = z['J'][o]; ax[0].errorbar(r, J.mean(1), J.std(1)/np.sqrt(J.shape[1]-1), color=c, marker='o', ms=4.5, mec=SURF, mew=.8, elinewidth=1, label=f'{L}')
    ax[0].axvspan(-0.69, -0.63, color=GRID, lw=0, zorder=0); ax[0].annotate('r$_c$', (-0.66, 0.5), ha='center', color=INK2); ax[0].set(ylim=(0.4, 1.7), xlabel='r = μ$_1$ / (μ$_3$g$_0^2$)', ylabel='largest jump of ⟨g⟩ / g$_0$', title='a  Quasi-static descending branch'); ax[0].legend(title='L', title_fontsize=8, loc='upper right')
    Ls = np.array([16, 32, 64]); 
    for k, c, n in ((0, BLUE, 'equation (U)'), (1, ORANGE, 'zero-temperature relaxation')):
        m, e = [], []
        for L in Ls: z = load(f'avalanche_L{L}.npz'); d = z['T'][:, k, 2]-z['T'][:, k, 0]; m.append(d.mean()); e.append(d.std()/np.sqrt(len(d)-1))
        ax[1].errorbar(Ls, m, e, color=c, marker='o', ls='', ms=6.5, mec=SURF, mew=1.2, elinewidth=1.2, label=n); ax[1].plot(Ls, m[1]*(Ls/32)**1.6, color=c, lw=1.2)
    ax[1].plot([], [], color=INK2, lw=1.2, label='slope 1.6'); ax[1].set(xscale='log', yscale='log', ylim=(5, 3e3), xlabel='L', ylabel='t$_{90}$ − t$_{10}$', title='b  Duration of the largest avalanche'); ax[1].set_xticks(Ls); ax[1].set_xticklabels([str(L) for L in Ls]); ax[1].minorticks_off(); ax[1].legend(loc='upper left')
    f.savefig(os.path.join(OUT, 'fig3.png')); plt.close(f)
def local_exponent(t, g, gc, w=0.35):
    u, d = drift(t, g, w); return u, d/(np.interp(np.log(u), np.log(t), g)-gc)
def fig4():
    """what replaces L1 and L2: local exponent at the singularity; time scale of the final decay below it"""
    f, ax = plt.subplots(1, 2, figsize=(9.4, 3.9), constrained_layout=True); mf = lambda p, dh: load(f'mf_jumps_p{p}_dh{dh}.npz')
    z3 = load('relax_r065_L512.npz'); j = int(np.argmin(abs(z3['hs']+0.016))); C = []
    C.append((z3['grid'], z3['D'][0, j, :, 0].mean(0), -0.09, 300, BLUE, 'd = 3'))
    z4 = load('relax_d4_L64.npz'); j = int(np.argmin(abs(z4['hs']-H4))); C.append((z4['grid'], z4['D'][0, j, :, 0].mean(0), -0.03, 34, ORANGE, 'd = 4')); z4 = load('relax_d4_L48.npz'); z4b = load('relax_d4_L32.npz')
    for p, c, n, lm in (('0.3', AQUA, 'infinite range, with jumps', 500), ('0', INK, 'infinite range, no jumps', 60)): z = mf(p, '0'); C.append((z['l'], z['g'], float(z['gc']), lm, c, n))
    for t, g, gc, lm, c, n in C:
        u, th = local_exponent(t, g, gc); k = (u > 1.5) & (u < lm); ax[0].plot(u[k], th[k], color=c, label=n)
    ax[0].axhline(2, color=INK2, lw=1.2, ls=(0, (4, 2.5)), zorder=1); ax[0].annotate('1/ln$^2$t', (400, 2), xytext=(0, 4), textcoords='offset points', color=INK2, fontsize=8, ha='right')
    ax[0].set(xscale='log', yscale='log', ylim=(8e-3, 6), xlabel='ln t / ℓ$_0$', ylabel='−d ln(⟨g⟩ − g$_c$) / d ln ln t', title='a  At the singularity: local exponent θ')
    ax[0].set_xticks([2, 5, 10, 20, 50, 100, 200, 500]); ax[0].set_xticklabels(['2', '5', '10', '20', '50', '100', '200', '500']); ax[0].minorticks_off(); ax[0].set_yticks([0.01, 0.1, 1]); ax[0].set_yticklabels(['0.01', '0.1', '1'])
    cross = lambda t, g, gc: np.interp(-gc, -g[t > 2], t[t > 2]) if g.min() < gc else np.nan
    P3 = []
    for name in ('relax_r065_L128.npz', 'relax_r065_L256.npz'):
        z = load(name)
        for j, h in enumerate(z['hs']):
            g = z['D'][0, j, :, 0].mean(0)
            if g[-1] < -0.5: P3.append((-0.0160-h, cross(z['grid'], g, 0.0)))
    S = [(np.array(sorted(P3)), BLUE, 'd = 3')]
    S.append((np.array(sorted((HC4-h, cross(z['grid'], z['D'][0, j, :, 0].mean(0), -0.03)) for z, lo, hi in ((z4, -0.009, HC4-1e-5), (z4b, -1, -0.009)) for j, h in enumerate(z['hs']) if lo < h < hi)), ORANGE, 'd = 4'))
    for p, c, n, L in (('0.3', AQUA, 'infinite range, with jumps', ('-0.01', '-0.001', '-0.0001', '-1e-05')), ('0', INK, 'infinite range, no jumps', ('-0.01', '-0.001', '-0.0001', '-1e-05'))):
        q = [mf(p, d) for d in L if os.path.exists(os.path.join(DATA, f'mf_jumps_p{p}_dh{d}.npz'))]; S.append((np.array(sorted((-float(z['dh']), cross(z['l'], z['g'], float(z['gc']))) for z in q)), c, n))
    for q, c, n in S: ax[1].plot(q[:, 0], q[:, 1], color=c, marker='o', ms=6.5, mec=SURF, mew=1.2, label=n)
    ax[1].set(xscale='log', yscale='log', ylim=(3, 1500), xlabel='|σ − σ$_c$| / σ$_G$', ylabel='ln t$_*$ / ℓ$_0$', title='b  Below it: time scale of the final decay'); H = ax[0].get_legend_handles_labels(); f.legend(*H, loc='outside upper center', ncols=4, fontsize=8.5)
    f.savefig(os.path.join(OUT, 'fig4.png')); plt.close(f)
H4, HC4 = -0.0003, -0.0003          # d = 4: field shown in panel a; critical field
def fig5():
    """tests of the law of motion F_s = Lam v: mean delay on a random graph; relaxation at its critical point; F_s/v in d = 3"""
    import re; f, ax = plt.subplots(1, 3, figsize=(11.4, 3.6), constrained_layout=True); num = r'([-+0-9.e]+)'; ref = dict(color=INK2, lw=1.2)
    T = [l for l in open(os.path.join(HERE, 'graph_delay.out')) if 't_d=' in l and 'dt=0.1' in l and 'r=-2.2' not in l]
    for key, c, n in (('inf ', ORANGE, 'infinite range'), ('graph', BLUE, 'finite range (random graph)')): q = np.array([[float(re.search(k+num, l)[1]) for k in (' v=', 't_d=')] for l in T if l.startswith(key)]); ax[0].plot(q[:, 0], q[:, 1], color=c, marker='o', ms=6, mec=SURF, mew=1, label=n); last = q[-1] if key == 'inf ' else last
    x = np.array([7.6e-5, 1.4e-2]); ax[0].plot(x, last[1]-.224*np.log(x/last[0])-.12, ls=(0, (4, 2.5)), label='predicted slope, 0.224 per unit of ln(1/v)', **ref)
    ax[0].set(xscale='log', ylim=(1.2, 3.4), xlabel='v = −d⟨g⟩/dℓ', ylabel='mean delay τ$_1$', title='a  Mean delay, field falling at a constant rate'); ax[0].legend(loc='upper right'); ax[0].minorticks_off()
    from graph_jumps import fit; from scipy.interpolate import PchipInterpolator as P; L = np.geomspace(1.5, 512, 120); A = []; B = []
    for s in range(31, 39):
        d = dict(load(f'graph_jumps_r224_s{s}.npz')); p = fit(d['H'], d['M'], .5)[0]; m, j = np.unique(d['M'], return_index=True); hs = P(m, d['H'][j]); o = d['d0.0']; A.append(np.interp(L, o[:, 0], o[:, 1])-p[2]); F = lambda z: max(0., float(hs(z))-float(d['fit'][0]))/1.7
        z = np.interp(16, o[:, 0], o[:, 1]); t = 16.; u = [(t, z)]
        while t < 512: dt = .03*t; z -= dt*F(z-dt*F(z)/2); t += dt; u.append((t, z))
        u = np.array(u); B.append(np.interp(L, u[:, 0], u[:, 1], left=np.nan)-p[2])
    A = np.mean(A, 0); B = np.mean(B, 0); ax[1].plot(L, A, color=BLUE, label='simulation, 8 graphs'); ax[1].plot(L, B, color=ORANGE, ls=(0, (3, 2)), label='solution of v = F$_s$/1.7'); x = np.array([40., 512]); ax[1].plot(x, .36*(x/170)**-.5*.72, label='slope of ℓ$^{−1/2}$', **ref); x = np.array([1.5, 12]); ax[1].plot(x, 4/x**2, ls=(0, (4, 2.5)), label='mean-field law L1, 4/ℓ$^2$', **ref)
    ax[1].set(xscale='log', yscale='log', ylim=(.05, 5), xlabel='ℓ', ylabel='⟨g⟩ − g$_c$', title='b  Random graph at its critical point'); ax[1].legend(loc='upper right'); ax[1].set_xticks([2, 5, 10, 20, 50, 100, 200, 500]); ax[1].set_xticklabels(['2', '5', '10', '20', '50', '100', '200', '500']); ax[1].set_yticks([.1, 1]); ax[1].set_yticklabels(['0.1', '1']); ax[1].minorticks_off()
    R = {}; k = None; V = []
    for l in open(os.path.join(HERE, 'friction_rate.out')):
        if l.startswith('rate_') and 'window' in l: k = (float(re.search(' r='+num, l)[1]), int(re.search(r'L=(\d+)', l)[1])); V = []
        elif l.startswith('   c='): V.append(float(re.search(': v='+num, l)[1]))
        elif l.startswith('   differences of') and k not in R: R[k] = np.array(V), np.array([[float(x) for x in y] for y in re.findall(num+r' \('+num+r'\)', l.split(':')[1])])
    for (r, L), c in (((-.5, 64), RAMP[3]), ((-.5, 128), RAMP[3]), ((-.4, 64), RAMP[1]), ((-.4, 128), RAMP[1]), ((0., 64), ORANGE)):
        v, q = R[r, L]; n = f'r = {r:g}'.replace('-', '−')+(' (no jumps)' if r == 0 else ''); ax[2].errorbar((v[1:]+v[:-1])/2, q[:, 0], q[:, 1], color=c, marker='o', ms=6, lw=1.6 if L == 64 else 0, elinewidth=1.2, mfc=c if L == 64 else SURF, mec=SURF if L == 64 else c, mew=1 if L == 64 else 1.4, label=n if L == 64 else None, zorder=2 if L == 64 else 3)
    h, n = ax[2].get_legend_handles_labels(); h += [ax[2].plot([], [], ls='', marker='o', ms=6, color=INK2)[0], ax[2].plot([], [], ls='', marker='o', ms=6, mfc=SURF, mec=INK2, mew=1.4)[0]]; n += ['L = 64', 'L = 128']; ax[2].set(xscale='log', yscale='log', ylim=(2e-3, 2.5), xlabel='v = −d⟨g⟩/dℓ', ylabel='slope dF$_s$/dv', title='c  Equation (U) in d = 3, constant rate'); ax[2].legend(h, n, loc='lower right'); ax[2].set_yticks([.01, .1, 1]); ax[2].set_yticklabels(['0.01', '0.1', '1']); ax[2].minorticks_off()
    f.savefig(os.path.join(OUT, 'fig5.png')); plt.close(f)
def fig6():
    """(U) in d = 4, 5 with a large lattice constant: static branch on both sides of the critical field; relaxation at it; decays below it in the variables of (8.1)"""
    import glob; from lattice_jumps import mean; F = lambda s: sorted(glob.glob(os.path.join(DATA, f'lattice_{s}_s?.npz'))); f, ax = plt.subplots(1, 4, figsize=(14.6, 3.6), constrained_layout=True)
    for s, sh, gc, b, c, n in (('d4_L32_r275', .0019, -.82, .099, BLUE, 'd = 4'), ('d5_L16_r204', .0011, -.33, .172, ORANGE, 'd = 5')):
        Z = [np.load(p) for p in F(s)]; hc = np.mean([float(z['hi']) for z in Z])+sh; x = np.geomspace(.006, .125, 14); M = lambda h: np.mean([np.interp(h, z['H'][::-1], z['M'][::-1]) for z in Z], 0)
        for y, mk in ((M(hc+x)-gc, 'o'), (gc-M(hc-x), 's')): ax[0].plot(x, y, mk, color=c, ms=4.5, mec=SURF, mew=.6, label=f'{n}, {"above" if mk == "o" else "below"}'); ax[0].plot(x, np.exp(np.mean(np.log(y)-b*np.log(x)))*x**b, color=INK2, lw=1)
    x = np.array([.007, .1]); ax[0].plot(x, .62*(x/.1)**(1/3), color=INK2, lw=1.1, ls=(0, (4, 2.5)), label='mean field, slope 1/3'); ax[0].set(xscale='log', yscale='log', ylim=(.22, 5.2), xlabel='|h − h$_c$|', ylabel='|⟨g⟩ − g$_c$|', title='a  Final state'); ax[0].legend(loc='upper left', ncols=2, fontsize=7.5, columnspacing=1, handlelength=1.6); ax[0].set_xticks([.01, .03, .1]); ax[0].set_xticklabels(['0.01', '0.03', '0.1']); ax[0].set_yticks([.5, 1, 2]); ax[0].set_yticklabels(['0.5', '1', '2']); ax[0].minorticks_off()
    for s, k, gc, th, c, n in (('d4_L32_r275', 'd1e-05', -.82, .11, BLUE, 'd = 4'), ('d5_L16_r204', 'd1e-05', -.33, .20, ORANGE, 'd = 5')):
        l, m = mean(F(s), k); a = ax[1]; a.plot(l, m-gc, color=c, label=n); x = np.array([4, 300.]); u = (np.interp(25, l, m)-gc)*.93; a.plot(x, u*(x/25)**-th, color=INK2, lw=1.1); a.annotate(f'slope −{th:.2f}', (305, u*(305/25)**-th), xytext=(3, 0), textcoords='offset points', fontsize=8, color=INK2, va='center')
    x = np.array([3.4, 7.2]); a.plot(x, 1.3*(x/3.4)**-2, color=INK2, lw=1.1, ls=(0, (4, 2.5)), label='mean-field law L1, slope −2'); a.set(xscale='log', yscale='log', xlim=(3, 900), ylim=(.28, 3.6), xlabel='ℓ', ylabel='⟨g⟩ − g$_c$', title='b  At the critical field'); a.legend(loc='upper right'); a.set_xticks([5, 20, 100, 500]); a.set_xticklabels(['5', '20', '100', '500']); a.set_yticks([.5, 1, 2]); a.set_yticklabels(['0.5', '1', '2']); a.minorticks_off()
    for i, d, gc, b, ph, S in ((2, 4, -.82, .099, 1.02, (('d4_L32_r275', .1019, 'd0.1'), ('d4_L32_r275', .0319, 'd0.03'), ('d4_L32_r275', .0119, 'd0.01'))), (3, 5, -.33, .172, .90, (('d5_L16_r204', .1011, 'd0.1'), ('d5_L24_r204', .0306, 'h-0.3101'), ('d5_L24_r204', .0106, 'h-0.2901')))):
        for (s, D, k), c, lw in zip(S, (RAMP[0], RAMP[1], RAMP[3]), (4.5, 2.6, 1.3)): l, m = mean(F(s), k); ax[i].plot(l*D**ph, (m-gc)/D**b, color=c, lw=lw, label=f'{D:.3f}')
        ax[i].set(xlim=(0, 6), ylim=(-1.6, 3.6), xlabel=f'|δσ|$^{{{ph:.2f}}}$ ℓ', ylabel=f'(⟨g⟩ − g$_c$) / |δσ|$^{{{b:.3f}}}$', title=f'{"abcd"[i]}  Below it, d = {d}'); ax[i].legend(title='|δσ|', loc='upper right', title_fontsize=8)
    f.savefig(os.path.join(OUT, 'fig6.png')); plt.close(f)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for k in sys.argv[1:] or ['1', '2', '3', '4', '5', '6']: globals()['fig'+k]()
