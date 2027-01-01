"""Figure 1 of solution.md: planar curves Gamma_alpha = {(X_alpha(t), X_alpha(t-1))} for six values of alpha.  Floating point, an illustration only.
usage: python3 make_figure.py ../figures/nested_curves.png"""
import sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fourier import branch, full, slope

def orbit(alpha, omega=1.5):
    """X_alpha on the grid of one period, together with X_alpha(t-1); Newton in omega for omega/tau(omega) = alpha"""
    for _ in range(30):
        x = branch([omega])[0]; tau, dtau = x[0].real, slope(x, omega)[0].real
        step = (omega/tau-alpha)/((tau-omega*dtau)/tau**2); omega = min(omega-step, 1.5705)
        if abs(step) < 1e-10: break
    x = branch([omega])[0]; _, s, z = full(x); n = len(x)//2; ks = np.arange(-n, n+1); c = np.where(ks % 2 != 0, np.sqrt(s.real), s.real)*z
    theta = np.linspace(0, 2*np.pi, 4001); X = lambda th: np.log1p((c*np.exp(1j*np.outer(th, ks))).sum(1).real)
    return X(theta), X(theta-omega)

alphas = [1.6, 1.7, 1.9, 2.2, 2.6, 3.0]; blues = ['#84b9f3', '#519ced', '#257de0', '#1b64be', '#0f4a96', '#0e3d7e']
ink, grey, grid = '#191919', '#666666', '#e6e6e6'
fig, ax = plt.subplots(figsize=(6.4, 6.0), dpi=160)
ticks = [-10, -5, -2, -1, -0.5, 0, 0.5, 1, 2]
for a, col in zip(alphas, blues):
    u, v = orbit(a); ax.plot(u, v, color=col, lw=2); i = np.argmin(u)
    ax.annotate('%.1f' % a, (u[i], v[i]), xytext=(4, 0), textcoords='offset points', ha='left', va='center', fontsize=9, color=ink)
ax.plot([0], [0], 'o', ms=6, color=ink); ax.annotate('0', (0, 0), xytext=(6, 5), textcoords='offset points', fontsize=9, color=ink)
for setter in (ax.set_xscale, ax.set_yscale): setter('asinh', linear_width=0.5)
for axis in (ax.xaxis, ax.yaxis): axis.set_major_locator(matplotlib.ticker.FixedLocator(ticks)); axis.set_minor_locator(matplotlib.ticker.NullLocator()); axis.set_major_formatter('{x:g}')
ax.set_xlim(-16, 3); ax.set_ylim(-16, 3); ax.set_aspect('equal'); ax.grid(color=grid, lw=0.8); ax.set_axisbelow(True)
for sp in ax.spines.values(): sp.set_visible(False)
ax.tick_params(colors=grey, labelsize=8, length=0); ax.set_xlabel('X(t)', color=grey); ax.set_ylabel('X(t−1)', color=grey)
ax.set_title('Each slow orbit encloses the slow orbits with smaller α\n(number at the left end of each curve: α)', fontsize=10, color=ink, loc='left')
fig.tight_layout(); fig.savefig(sys.argv[1]); print('written', sys.argv[1])
