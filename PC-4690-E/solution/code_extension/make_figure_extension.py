"""Figure 1 of extension.md: the branches of periodic orbits for c = 0, 0.3, 1.  Floating point, an illustration only (needs matplotlib and scipy).

python3 make_figure_extension.py ../figures/branches.png"""

import os, sys
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tests"))
import family_fourier as ff
from compare_tail import orbit


def slow_curve(c, top):
    """alpha, P(alpha) and max X_alpha: Newton's method in Fourier space for alpha <= 2.8, time integration above"""
    x, par, rows = ff.hopf(c), np.pi / 2, [(np.pi / 2, 2 * np.pi, 0.0)]
    theta = np.linspace(0, 2 * np.pi, 1201)
    for new in np.concatenate([np.pi / 2 + np.linspace(0, 1, 15)[1:] ** 2 * 0.3, np.arange(1.95, 2.81, 0.05)]):
        x, par = ff.follow(x, "alpha", par, new, c), new
        tau, s, z = ff.full(x)
        k = np.arange(-(len(x) // 2), len(x) // 2 + 1)
        y = ((np.where(k % 2 != 0, np.sqrt(s.real), s.real) * z)[None, :] * np.exp(1j * np.outer(theta, k))).sum(1).real.max()
        rows.append((new, 2 * np.pi / tau.real, np.log((1 + y) / (1 - c * y)) / (1 + c)))
    for a in np.arange(2.9, top, 0.1):
        f, P = orbit(a, c, n=600, rounds=12)
        rows.append((a, P, float(f(a))))
    return np.array(rows).T


ink, grey, grid, blue = "#191919", "#666666", "#e6e6e6", "#257de0"
fig, axes = plt.subplots(1, 3, figsize=(10.4, 4.1), dpi=160, sharey=True, sharex=True)
right, high = 40, 7
for ax, c, name in zip(axes, (0.0, 0.3, 1.0), ("c = 0 (Wright)", "c = 0.3", "c = 1 (tanh)")):
    a, P, m = slow_curve(c, {0.0: 9.0, 0.3: 9.0, 1.0: 9.0}[c])
    for k in range(5):
        mu = a + k * P
        ax.plot(mu, m, color=blue, lw=2, solid_capstyle="round")
        ax.plot([np.pi / 2 + 2 * np.pi * k], [0], "o", ms=5, color=ink, clip_on=False, zorder=3)
        if mu[m <= high][-1] >= right:  # label at the right end of the curve
            ax.annotate(
                "k = %d" % k,
                (right, np.interp(right, mu, m)),
                xytext=(4, 0),
                textcoords="offset points",
                ha="left",
                va="center",
                fontsize=8.5,
                color=ink,
                annotation_clip=False,
            )
        else:
            left = k > 0
            at = (np.interp(6.4, m, mu), 6.4)
            ax.annotate(
                "k = %d" % k,
                at,
                xytext=(-6, 0) if left else (6, 0),
                textcoords="offset points",
                ha="right" if left else "left",
                va="center",
                fontsize=8.5,
                color=ink,
            )
    ax.set_xlim(0, right)
    ax.set_ylim(0, high)
    ax.grid(color=grid, lw=0.8)
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(colors=grey, labelsize=8, length=0)
    ax.set_xlabel("μ", color=grey)
    ax.set_title(name, fontsize=10, color=ink, loc="left")
axes[0].set_ylabel("max x on the orbit", color=grey)
fig.suptitle("Every branch starts at its Hopf point (dots) and is a graph over μ", fontsize=11, color=ink, x=0.05, ha="left")
fig.subplots_adjust(left=0.05, right=0.955, top=0.84, bottom=0.12, wspace=0.17)
fig.savefig(sys.argv[1])
print("written", sys.argv[1])
