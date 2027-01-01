"""Figure 1 of solution.md. usage: figure.py [rundir] [outfile stem]
left: (alpha_d, Sigma_d) at p=200. gray: admissible members of the 4-parameter family (runs/surf*.jsonl, runs/box/surf_box, top200_a, top200_s.jsonl); orange circles: weights of table 5.1 (final200b.jsonl); orange diamonds: diluted weights (rough/final_h.jsonl); blue: M_0 and M_3, the largest values found for the bounds B_0, B_3 over all weights (interval.load).
right: for each grid the bound of Sigma_d for all weights with alpha_d >= 37.5 (interval.thin) and Sigma_d of the explicit diluted weight."""
import json, sys, os, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from qfit import load, result
from interval import load as loadB, grid, maxima, thin
D = sys.argv[1] if len(sys.argv) > 1 else "../runs"; out = sys.argv[2] if len(sys.argv) > 2 else "../solution/tradeoff"
SURF, INK, INK2, GRID, BLUE, ORANGE, GRAY, LIGHT = "#ffffff", "#191919", "#666666", "#e6e6e6", "#257de0", "#f47230", "#b9b9b9", "#8fbcf0"
pts = []
for fn in ('surf_a', 'surf_s', 'surf2_a', 'surf2_s', 'surf3_a', 'box/surf_box', 'box/top200_a', 'box/top200_s'):
    for l in open(os.path.join(D, fn+'.jsonl')) if os.path.exists(os.path.join(D, fn+'.jsonl')) else []:
        r = json.loads(l); Y = np.array(r['rows']); x = (Y[:, 1]-.85)/.1; g = np.linspace(-1, 1, 401); a = np.polyval(np.polyfit(x, Y[:, 0], 4), g); i = np.argmin(a)
        if r['KS'] >= 1.05*a[i]: pts.append((a[i], np.polyval(np.polyfit(x, Y[:, 2], 4), g[i])))
pts = np.array(pts); g = load(os.path.join(D, 'final200b.jsonl')); K = {k[0]: result(g[k], 3)[0] for k in g}; g = load(os.path.join(D, 'rough/final_h.jsonl')); H = {k[0]: result(g[k], 3)[0] for k in g}
HF = {(200, 'h85'): H['h85']}
for fn in ('final_hfine', 'final_h70'):
    if os.path.exists(os.path.join(D, 'rough/%s.jsonl' % fn)): g = load(os.path.join(D, 'rough/%s.jsonl' % fn)); HF.update({(k[2], k[0]): result(v, 3)[0] for k, v in g.items() if len({r['Q'] for r in v}) >= 5})
B = loadB(D)
def curve(l): g = grid(B, 200, (l,)); a = np.array(sorted(g)); return a, np.array([g[v][2] for v in a])          # only densities where B_l itself was maximized
a0, m0 = curve(0); a3, m3 = curve(3)
plt.rcParams['font.family'] = 'DejaVu Sans'; fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 5.6), dpi=200, gridspec_kw=dict(width_ratios=[1.72, 1])); fig.patch.set_facecolor(SURF)
for c in (ax, bx): c.set_facecolor(SURF); c.grid(True, color=GRID, lw=.8); c.set_axisbelow(True); [c.spines[s].set_visible(False) for s in ('top', 'right')]; [c.spines[s].set_color(GRID) for s in ('left', 'bottom')]; c.tick_params(colors=INK2, labelsize=9, length=0)
ax.scatter(pts[:, 0], pts[:, 1], s=12, c=GRAY, edgecolors=SURF, linewidths=.4, label="smooth 4-parameter family (%d weights)" % len(pts), zorder=2)
k = a3 >= 34; ax.plot(a3[k], m3[k], color=BLUE, lw=2, solid_capstyle='round', label=r"bound for every weight, $M_3(\alpha)$", zorder=3); ax.plot(a0, m0, color=LIGHT, lw=2, solid_capstyle='round', label=r"bound for every weight, $M_0(\alpha)$ (explicit functional)", zorder=3)
x = np.linspace(a3[k][0], 46.5, 300); ax.fill_between(x, np.maximum(np.interp(x, a3[k], m3[k]), 0), 1.0, color=BLUE, alpha=.07, lw=0, zorder=1); ax.text(46.2, .65, "excluded by the bound\n(numerical maximum)", fontsize=9, color=INK2, ha='right', va='center', zorder=6)
ax.annotate(r"$M_3$", (34.6, np.interp(34.6, a3, m3)), xytext=(-3, 6), textcoords='offset points', fontsize=10, color=INK); ax.annotate(r"$M_0$", (40.6, np.interp(40.6, a0, m0)), xytext=(6, 5), textcoords='offset points', fontsize=10, color=INK)
lab = {'flat': ("no bias (flat)", (-8, -4), 'right'), 'fopt': ("published optimum", (-52, -12), 'right'), 'f1': (r"$f_1$ (contact ×2.5)", (-52, -14), 'right'), 'f2': (r"$f_2$ (contact ×4.6)", (-26, -26), 'right'), 'fa4': ("largest $\\alpha_d$\n(4 parameters)", (9, -8), 'left'), 'fS': ("$f_S$: largest $\\Sigma_d$ found\nwithout empty bins", (-10, 2), 'right')}
kx = np.array([K[n][0] for n in lab]); ky = np.array([K[n][2] for n in lab]); ax.scatter(kx, ky, s=58, c=ORANGE, edgecolors=SURF, linewidths=1.4, label="weights of table 5.1", zorder=5)
ax.scatter([v[0] for v in H.values()], [v[2] for v in H.values()], s=66, c=ORANGE, marker='D', edgecolors=SURF, linewidths=1.4, label="diluted weights (part of the distances forbidden)", zorder=5)
for n, (t, off, ha) in lab.items(): ax.annotate(t, (K[n][0], K[n][2]), xytext=off, textcoords='offset points', ha=ha, va='center', fontsize=9, color=INK, zorder=6, bbox=dict(boxstyle='round,pad=.12', fc=SURF, ec='none', alpha=.85), arrowprops=dict(arrowstyle='-', color=INK2, lw=.7, shrinkA=0, shrinkB=4) if n in ('fopt', 'f1', 'f2') else None)
for n, t in (('h75', "75 %"), ('h85', "85 %"), ('h90', "90 %")): ax.annotate(t, (H[n][0], H[n][2]), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=9, color=INK, zorder=6)
ax.text(16.6, .795, "only a part of the distances allowed:", fontsize=9, color=INK, ha='center', va='center', zorder=6); ax.set_xlabel(r"clustering threshold $\alpha_d(f)$", color=INK, fontsize=10); ax.set_ylabel(r"complexity at the threshold $\Sigma_d(f)$", color=INK, fontsize=10); ax.set_xlim(7.5, 46.5); ax.set_ylim(0, .85); ax.legend(loc='upper center', bbox_to_anchor=(.5, -.125), ncols=2, fontsize=8.5, frameon=False, labelcolor=INK); ax.set_title("p = 200 states", fontsize=10.5, color=INK, loc='left', pad=8)
P = [200, 400, 800, 1600, 3200]; X = np.arange(5); b0 = []; b3 = []; hb = []
for p in P: G = maxima(B, p); b0.append(thin(G, p, 37.5, (0,))[0]); b3.append(thin(G, p, 37.5, (1, 2, 3, 4, 5) if p == 200 else (0, 3))[0]); hb.append(HF[(p, 'h85' if p == 200 else 'h80')])
hy = [v[2] for v in hb]; bx.plot(X, b0, color=LIGHT, lw=2, marker='o', ms=8, mec=SURF, mew=1.4, zorder=4); bx.plot(X, b3, color=BLUE, lw=2, marker='o', ms=8, mec=SURF, mew=1.4, zorder=4); bx.plot(X, hy, color=ORANGE, lw=2, marker='D', ms=8, mec=SURF, mew=1.4, zorder=5)
for i in range(5): bx.annotate(r"$\alpha_d=%.1f$" % hb[i][0], (X[i], hy[i]), xytext=(-9, 5), textcoords='offset points', ha='right', fontsize=8.5, color=INK, zorder=6)
bx.text(-1.05, 1.62, "orange: $\\Sigma_d$ of an explicit\ndiluted weight", fontsize=9, color=INK, ha='left', va='center'); bx.text(4.42, .16, "blue: bounds of $\\Sigma_d$ for every\nweight with $\\alpha_d\\geq 37.5$", fontsize=9, color=INK, ha='right', va='center')
bx.annotate("from $B_0$", (X[3], b0[3]), xytext=(10, -5), textcoords='offset points', ha='left', va='center', fontsize=9, color=INK, zorder=6); bx.annotate("from $B_3$", (X[3], b3[3]), xytext=(10, -5), textcoords='offset points', ha='left', va='center', fontsize=9, color=INK, zorder=6)
bx.set_xticks(X, [str(p) for p in P]); bx.set_xlim(-1.2, 4.45); bx.set_ylim(0, 1.85); bx.set_xlabel("number of states p", color=INK, fontsize=10); bx.set_ylabel(r"complexity at the threshold $\Sigma_d$", color=INK, fontsize=10); bx.set_title("all weights, p = 200 to 3200 states", fontsize=10.5, color=INK, loc='left', pad=8)
fig.suptitle("The largest complexity and the largest threshold belong to different weights", fontsize=12, color=INK, x=.012, ha='left', y=.985); fig.subplots_adjust(left=.052, right=.99, top=.865, bottom=.235, wspace=.155); fig.savefig(out+".png", facecolor=SURF); fig.savefig(out+".pdf", facecolor=SURF)
print("saved", out, len(pts), "designs; bounds", [round(float(v), 3) for v in b0], "diluted", [(round(float(v[0]), 2), round(float(v[2]), 3)) for v in hb], 'deeper', [round(float(v), 3) for v in b3])
