"""Key figure: score distributions of ER and NR events in each S1 bin, with the threshold (median NR score) and the leaking ER.

Usage: python figure.py --data /data/public --task /task --scores oof.csv --out figure.png --title "..."

The scores file needs the columns event_id and score; events are matched to DATA/ER.npz and DATA/NR500.npz by id. A score that lies
between 0 and 1 (predict.py) is shown as ln(score / (1 - score)), which is the log likelihood ratio."""
import argparse
import csv
import json
import math
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SURFACE, INK, INK2, GRID = "#ffffff", "#191919", "#666666", "#e6e6e6"
COLOR = {"ER": "#257de0", "NR": "#f47230"}
LOW, HIGH = -24.0, 16.0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", required=True)
    p.add_argument("--task", required=True)
    p.add_argument("--scores", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--title", required=True)
    a = p.parse_args()
    sys.path.insert(0, a.task)
    from metric import bin_index
    with open(os.path.join(a.task, "task_config.json")) as f:
        edges = np.array(json.load(f)["s1_bin_edges"])
    with open(a.scores) as f:
        score = {r["event_id"]: float(r["score"]) for r in csv.DictReader(f)}
    value, s1, nr = [], [], []
    for name, c in (("ER.npz", False), ("NR500.npz", True)):
        with np.load(os.path.join(a.data, name)) as d:
            ids, p1, p2 = d["event_id"].astype(str), d["ppeakS1"], d["ppeakS2"]
        k = np.array([e in score for e in ids]) & (p2[:, 0] - p1[:, 0] > 0)
        value.append([score[e] for e in ids[k]])
        s1.append(p1[k, 1])
        nr.append(np.full(k.sum(), c))
    value, s1, nr = np.concatenate(value), np.concatenate(s1), np.concatenate(nr)
    if value.min() >= 0 and value.max() <= 1:
        value = np.log(np.clip(value, 1e-300, 1)) - np.log(np.clip(1 - value, 1e-16, 1))
    b = bin_index(s1, edges)
    bins = np.linspace(LOW, HIGH, 61)
    shown = np.clip(value, LOW + 1e-6, HIGH - 1e-6)

    plt.rcParams.update({"font.size": 9, "axes.edgecolor": GRID, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
                         "text.color": INK, "axes.linewidth": 0.8})
    fig, axes = plt.subplots(2, 5, figsize=(14, 6.4), sharex=True, sharey=True, facecolor=SURFACE)
    leaks = total = 0
    for i, ax in enumerate(axes.flat):
        k = b == i
        threshold = np.median(value[k & nr])
        n_leak, n_er = int(np.sum(value[k & ~nr] > threshold)), int(np.sum(k & ~nr))
        leaks, total = leaks + n_leak, total + n_er
        ax.set_facecolor(SURFACE)
        ax.grid(axis="y", color=GRID, linewidth=0.8)
        ax.set_axisbelow(True)
        for name, m in (("ER", k & ~nr), ("NR", k & nr)):
            h = np.histogram(shown[m], bins)[0]
            ax.stairs(np.maximum(h, 0.5), bins, baseline=0.5, fill=True, color=COLOR[name], alpha=0.10, linewidth=0)
            ax.stairs(np.maximum(h, 0.5), bins, baseline=0.5, color=COLOR[name], linewidth=1.8, label=name)
            if i in (0, 5):
                j = 1 + h[1:-1].argmax()                                    # the outermost bins hold the overflow
                x = 0.5 * (bins[j] + bins[j + 1])
                x, side = (x, -1) if name == "ER" else (max(x, threshold), 1)        # keep the labels off the threshold line
                ax.annotate(name, (x, h[j]), xytext=(16 * side, 6), textcoords="offset points", ha="center", color=INK,
                            fontsize=10, fontweight="bold")
        ax.axvline(threshold, color=INK2, linewidth=1.5, dashes=(4, 2.7))
        ax.set_yscale("log")
        ax.set_ylim(0.6, 1500)
        ax.set_xlim(LOW, HIGH)
        ax.set_yticks([1, 10, 100, 1000], ["1", "10", "100", "1,000"])
        ax.tick_params(which="both", length=0)
        for side in ("top", "right", "left"):
            ax.spines[side].set_visible(False)
        ax.set_title(f"S1 {edges[i]:.1f}\u2013{edges[i + 1]:.1f} PE", loc="left", fontsize=10, color=INK, pad=16)
        ax.text(0, 1.025, f"{n_leak} of {n_er:,} ER above the NR median", transform=ax.transAxes, color=INK2, fontsize=9)
    for ax in axes[:, 0]:
        ax.set_ylabel("Events per bin (log scale)")
    handles, labels = axes.flat[0].get_legend_handles_labels()
    handles.append(plt.Line2D([], [], color=INK2, linewidth=1.5, dashes=(4, 2.7)))
    fig.legend(handles, labels + ["threshold: median NR score of the bin (50 % acceptance)"], loc="center right", ncols=3,
               frameon=False, bbox_to_anchor=(0.995, 0.922), labelcolor=INK, borderaxespad=0)
    fig.suptitle(a.title, x=0.012, y=0.975, ha="left", fontsize=12, fontweight="bold")
    leakage = math.ceil(leaks / total * 1e5 - 1e-9) / 1e5                        # rounded up like the task does
    note = f"{leaks} of {total:,} scored ER events leak: {leakage:.5f}. Scores beyond the axis are shown in the outermost bins."
    fig.text(0.012, 0.915, note, color=INK2, fontsize=9.5)
    fig.supxlabel("Log likelihood ratio NR / ER (natural log)", x=0.52, y=0.012, fontsize=10, color=INK2)
    fig.subplots_adjust(left=0.05, right=0.99, top=0.80, bottom=0.10, hspace=0.42, wspace=0.08)
    fig.savefig(a.out, dpi=160, facecolor=SURFACE)
    print("figure written to", a.out)


if __name__ == "__main__":
    main()
