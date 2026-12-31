"""Figures of the README, from the evaluation reports of the exported models (held-out background and synthetic suite only)."""
import json, sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BLUE, ORANGE, AQUA, INK, INK2, GRID = "#257de0", "#f47230", "#00b894", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                     "axes.edgecolor": GRID, "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 1})
F = "/workspace/final"
def style(ax, axis):
    ax.grid(True, axis=axis, color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(length=0)
def distribution(out):
    S = [np.load(f"{F}/eval/seed{k}_open_ho_scores.npy") for k in (1, 2, 3)]
    fig, ax = plt.subplots(1, 2, figsize=(9.6, 3.6), constrained_layout=True)
    s = S[0]; n = len(s); t = np.sort(s)[::-1][int(1e-5 * n)]
    h, e = np.histogram(s, bins=np.arange(np.floor(s.min()), np.ceil(s.max()) + 0.25, 0.25))
    a = ax[0]; a.stairs(h, e, fill=True, color=BLUE, alpha=0.10); a.stairs(np.where(h > 0, h, np.nan), e, color=BLUE, lw=2)
    a.set_yscale("log"); a.set_ylim(0.7, h.max() * 2); style(a, "y")
    a.axvline(t, color=INK2, lw=1.5, ls=(0, (4, 2.7))); a.text(t + 0.15, h.max(), f"1e-5 threshold\n{t:.2f}", va="top", ha="left", color=INK2)
    a.set_xlabel("anomaly score (log power-mean likelihood ratio)"); a.set_ylabel("held-out background events per 0.25")
    a.set_title("Seed 1: score of 2,017,541 held-out background events", loc="left", fontsize=9.5)
    a = ax[1]
    for k, (v, c) in enumerate(zip(S, (BLUE, ORANGE, AQUA))):
        q = np.sort(v)[::-1]; i = np.unique(np.concatenate([np.arange(0, 200), np.geomspace(200, n - 1, 600).astype(int)]))
        a.plot(q[i], (i + 1) / n, color=c, lw=2, solid_capstyle="round", label=f"seed {k + 1}")
    a.set_yscale("log"); style(a, "y"); a.axhline(1e-5, color=INK2, lw=1.5, ls=(0, (4, 2.7)))
    a.text(a.get_xlim()[0], 1.15e-5, " working point 1e-5", color=INK2, va="bottom"); a.legend(frameon=False, labelcolor=INK)
    a.set_xlabel("threshold on the score"); a.set_ylabel("fraction of held-out background above")
    a.set_title("Background acceptance, three training seeds", loc="left", fontsize=9.5)
    fig.savefig(out, dpi=160, facecolor="white"); plt.close(fig)
def efficiency(out, rows):
    """rows: list of (label, method %, pilot %, group title or None)"""
    fig, a = plt.subplots(figsize=(8.2, 0.33 * len(rows) + 1.3), constrained_layout=True)
    y = 0; ticks, labels = [], []
    for lab, m, p in rows:
        if m is None:
            a.text(1.15e-3, y, lab, color=INK, fontweight="bold", va="center", bbox=dict(facecolor="white", edgecolor="none", pad=1.5)); y += 1; continue
        lo = 1e-3; pp = max(p, lo)
        a.plot([pp, m], [y, y], color=GRID, lw=2, zorder=1)
        a.scatter([pp], [y], s=64, color=ORANGE, edgecolor="white", lw=1.5, zorder=3, marker="o" if p >= lo else "<"); a.scatter([m], [y], s=64, color=BLUE, edgecolor="white", lw=1.5, zorder=3)
        a.text(m * 1.25, y, f"{m:.2g} %" if m < 10 else f"{m:.0f} %", va="center", color=INK); ticks.append(y); labels.append(lab); y += 1
    a.set_xscale("log"); a.set_xlim(7e-4, 300); a.set_ylim(y - 0.4, -0.6); a.set_yticks(ticks, labels); style(a, "x")
    a.axvline(1e-3, color=INK2, lw=1.5, ls=(0, (4, 2.7))); a.text(1.08e-3, y - 0.45, "background rate 0.001 %", color=INK2, va="bottom", fontsize=8)
    a.set_xticks([1e-3, 1e-2, 1e-1, 1, 10, 100], ["0.001 %", "0.01 %", "0.1 %", "1 %", "10 %", "100 %"])
    h = [plt.Line2D([], [], marker="o", ls="", ms=8, color=BLUE, mec="white"), plt.Line2D([], [], marker="o", ls="", ms=8, color=ORANGE, mec="white")]
    fig.legend(h, ["this method", "pilot autoencoder (left-pointing: at or below the axis start)"], loc="outside upper left", ncols=2, frameon=False, labelcolor=INK)
    a.set_xlabel("events kept at a background acceptance of 1e-5"); fig.savefig(out, dpi=160, facecolor="white"); plt.close(fig)
if __name__ == "__main__":
    R = json.load(open(f"{F}/results.json"))
    distribution("/workspace/figures/background_score.png"); efficiency("/workspace/figures/efficiency_1e-5.png", R["figure_rows"])
