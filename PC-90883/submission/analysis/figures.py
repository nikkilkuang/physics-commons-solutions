"""Figures of the report, from prediction files (columns row, qr) and the truth of the same events.

  python figures.py calibration --truth VALIDATION.parquet --submission S1 S2 S3 --reference R1 R2 R3 --out calibration.png
  python figures.py curves --submission seed1/curves.csv ... --reference net1/curves.csv ... --out curves.png
  python figures.py ablation --folder /workspace/runs/ablation --tflat 0.4319 --out ablation.png
  python figures.py seeds --metrics all_metrics.json --out seeds.png          every seed of both groups on one axis, with the thresholds of L3 and L4

calibration: the measured dilution D = 1 - 2w against the mean predicted dilution <r>, in the seven bins of |qr|, separately for events tagged as B0 (qr > 0) and
as anti-B0 (qr < 0). Mean over the seeds; the error bars are binomial, for one seed. (.npy files hold logits before the temperature, for trials.)"""
import argparse
import csv

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pyarrow.parquet as pq

EDGES = np.array([0, 0.1, 0.25, 0.45, 0.6, 0.725, 0.875, 1.0000001])
BLUE, ORANGE, INK, SOFT, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e4e4e4"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "text.color": INK, "axes.labelcolor": INK, "xtick.color": SOFT, "ytick.color": SOFT, "axes.edgecolor": GRID,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True})


def read(path, y):
    if path.endswith(".npy"):
        import torch
        import metrics
        z = torch.from_numpy(np.load(path)).double()
        return np.tanh((z * metrics.temperature(z, torch.from_numpy(y).double())).numpy() / 2)
    t = pq.read_table(path)
    q = np.empty(t.num_rows)
    q[t["row"].to_numpy()] = t["qr"].to_numpy()
    return q


def bins(qr, y):
    """(2, 7, 3): for B0 tags and anti-B0 tags and each bin: mean |qr|, measured dilution, its binomial error."""
    out = np.full((2, 7, 3), np.nan)
    r, right = np.abs(qr), (qr > 0) == (y == 1)
    b = np.digitize(r, EDGES[1:-1])
    for j, tag in enumerate((qr > 0, qr < 0)):
        for i in range(7):
            m = tag & (b == i)
            if m.sum() > 1:
                w = 1 - right[m].mean()
                out[j, i] = r[m].mean(), 1 - 2 * w, 2 * np.sqrt(w * (1 - w) / m.sum())
    return out


def calibration(a):
    y = pq.read_table(a.truth, columns=["qrCombined"])["qrCombined"].to_numpy().astype(int)
    groups = [(n, np.mean([bins(read(p, y), y) for p in files], 0), len(files)) for n, files in (("Submission", a.submission), ("Matched reference (TFlaT)", a.reference)) if files]
    off = np.concatenate([(100 * (v[..., 1] - v[..., 0]) + s * 100 * v[..., 2]).ravel() for _, v, _ in groups for s in (-1, 1)])
    span = min(-1.5, np.nanmin(off) - 0.3), max(1.5, np.nanmax(off) + 0.3)           # one range for all lower panels, with room for every point and its error bar
    fig, ax = plt.subplots(2, len(groups), figsize=(4.1 * len(groups), 5.6), sharex=True, squeeze=False, gridspec_kw={"height_ratios": [1.9, 1]}, constrained_layout=True)
    for k, (name, v, n) in enumerate(groups):
        top, low = ax[0][k], ax[1][k]
        top.plot([0, 1], [0, 1], color=SOFT, lw=1.5, ls=(0, (6, 4)), zorder=1)
        low.axhline(0, color=SOFT, lw=1.5, ls=(0, (6, 4)), zorder=1)
        for j, (label, color, shift) in enumerate((("tagged as $B^0$", BLUE, -0.004), ("tagged as $\\overline{B}{}^0$", ORANGE, 0.004))):
            kw = dict(color=color, marker="os"[j], mec="white", lw=0, label=label, zorder=3)
            top.errorbar(v[j, :, 0] + shift, v[j, :, 1], v[j, :, 2], ms=8, mew=1.5, elinewidth=1.5, **kw)
            low.errorbar(v[j, :, 0] + 3 * shift, 100 * (v[j, :, 1] - v[j, :, 0]), 100 * v[j, :, 2], ms=6.5, mew=0.8, elinewidth=2, **kw)
        top.set_title(f"{name}, mean of {n} seeds" if n > 1 else name, loc="left", fontsize=10, color=INK)
        top.set(xlim=(0, 1), ylim=(-0.02, 1.02))
        low.set(ylim=span, xlabel="mean predicted dilution ⟨r⟩ in the bin")
        top.text(0.60, 0.50, "perfect calibration", color=SOFT, fontsize=8)
    ax[0][0].set_ylabel("measured dilution D = 1 − 2w")
    ax[1][0].set_ylabel("D − ⟨r⟩ (in 0.01)")
    ax[0][0].legend(frameon=False, loc="upper left")
    fig.savefig(a.out, dpi=170, facecolor="white")
    for name, v, n in groups:
        print(name)
        for j, t in enumerate(("B0 tags     ", "anti-B0 tags")):
            print("  ", t, " ".join(f"{r:.3f}/{d:.3f}+-{e:.3f}" for r, d, e in v[j]), " (<r>/D+-error)")


def curves(a):
    sets = [(n, f, first, second) for n, f, first, second in (("Submission", a.submission, "train_loss", "loss"), ("Matched reference (TFlaT)", a.reference, "loss", "val_loss")) if f]
    fig, ax = plt.subplots(1, len(sets), figsize=(4.4 * len(sets), 3.6), sharey=True, squeeze=False, constrained_layout=True)
    for k, (name, files, first, second) in enumerate(sets):
        for i, p in enumerate(files):
            with open(p) as f:
                rows = list(csv.DictReader(f))
            for key, color, label in ((first, BLUE, "training (with dropout" + (" and hidden tracks)" if k == 0 else ")")), (second, ORANGE, "validation")):
                xy = [(float(r["epoch"]) + (1 if k and rows[0]["epoch"] in ("0", "0.0") else 0), float(r[key])) for r in rows if r.get(key)]
                ax[0][k].plot(*zip(*xy), color=color, lw=2 if i == 0 else 1.2, alpha=1 if i == 0 else 0.55, label=label if i == 0 else None)
        ax[0][k].set_title(f"{name}: {len(files)} seed{'s' if len(files) > 1 else ''}", loc="left", fontsize=10)
        ax[0][k].set_xlabel("epoch")
        ax[0][k].legend(frameon=False)
    ax[0][0].set_ylabel("log loss")
    ax[0][0].set_ylim(a.low, a.high)
    fig.savefig(a.out, dpi=170, facecolor="white")


def ablation(a):
    """Loss in eps when one part of the method is taken away (summary.json of the runs of ablation.sh); the noise between two seeds is given in the title."""
    import glob
    import json
    import os
    names = {"no_pairs": "pair features and pair states", "no_vertex": "vertex fits and resolutions", "relative_xy": "vertex fits, resolutions and\nabsolute impact parameters", "no_exact_symmetry": "exact charge symmetry\n(and with it the hidden-track task)", "no_hidden_task": "hidden-track task",
             "no_triangles": "triangle updates", "no_three_body": "three-body masses", "no_candidates": "π⁰ and K$_S$ candidates", "raw_id": "identification as likelihood ratios\n(probabilities instead)", "adamw": "Muon (AdamW instead)", "cosine": "long constant rate\n(cosine decay instead)", "old_recipe": "Muon and long constant rate\n(AdamW and cosine decay instead)",
             "recipe_only": "everything except the recipe", "plain_large": "everything, in a larger network", "plain": "everything"}          # what is taken away; "everything": all of the parts above (what the plain variants keep is said in the README)
    R = {}          # eps of the one or two seeds of every variant
    for f in sorted(glob.glob(os.path.join(a.folder, "*", "summary.json"))):
        R.setdefault(os.path.basename(os.path.dirname(f)).removesuffix("_again"), []).append(json.load(open(f))["validation"]["eps"])
    full = R["full"]
    base = np.mean(full)
    rows = sorted(((base - np.mean(R[n]), names[n]) for n in names if n in R), reverse=True)
    fig, ax = plt.subplots(figsize=(7.6, 0.36 * len(rows) + 1.3), constrained_layout=True)
    y = np.arange(len(rows))[::-1]
    ax.barh(y, [100 * r[0] for r in rows], height=0.56, color=BLUE, zorder=2)
    for v, (d, _) in zip(y, rows):
        ax.text(100 * max(d, 0) + 0.06, v, f"{100 * d:.2f}", va="center", fontsize=8.5, color=INK)
    if a.tflat:
        x = 100 * (base - a.tflat)
        ax.axvline(x, color=SOFT, lw=1.5, ls=(0, (6, 4)), zorder=3)
        ax.text(x + 0.06, len(rows) - 0.42, f"TFlaT, fully trained: {x:.2f}", fontsize=8.5, color=SOFT, va="bottom", bbox=dict(facecolor="white", edgecolor="none", pad=1))
    ax.set_yticks(y, [r[1] for r in rows], color=INK)
    ax.set(xlabel="loss in ε (in 0.01) when this part is taken away", ylim=(-0.6, len(rows) + (0.25 if a.tflat else -0.4)))
    ax.set_xlim(min(0, 100 * min(r[0] for r in rows) - 0.1), 100 * max([r[0] for r in rows] + ([base - a.tflat] if a.tflat else [])) * 1.22)
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    ax.set_title(f"Full method after 16 passes: ε = {base:.4f}" + (f" (two seeds: {full[0]:.4f}, {full[1]:.4f})" if len(full) == 2 else ""), loc="left", fontsize=10, color=INK)
    fig.savefig(a.out, dpi=170, facecolor="white")


def seeds(a):
    import json
    with open(a.metrics) as f:
        m = json.load(f)
    groups = [(n, [v["eps"] for k, v in m.items() if k.startswith(g)], c) for n, g, c in (("This method", "submission", BLUE), ("TFlaT,\nmatched reference", "reference", ORANGE))]
    base = np.mean(groups[1][1])
    fig, ax = plt.subplots(figsize=(7.6, 2.3), constrained_layout=True)
    for x, text in ((1.1 * base, "L3: +10%"), (1.3 * base, "L4: +30%")):
        ax.axvline(x, color=SOFT, lw=1.5, ls=(0, (6, 4)), zorder=2)
        ax.text(x + 0.001, 1.62, text, fontsize=9, color=SOFT, va="center")
    for y, (n, e, c) in zip((1, 0), groups):
        at = y + (np.linspace(-0.24, 0.24, len(e)) if len(e) > 1 else np.zeros(1))
        ax.plot(e, at, "o", ms=8, color=c, mec="white", mew=1.2, zorder=4)
        ax.text(max(e) + 0.0035, y, (f"mean {np.mean(e):.4f}\n{len(e)} seeds, scatter {np.std(e, ddof=1):.4f}" if len(e) > 1 else f"{e[0]:.4f}\n1 seed so far"), va="center", fontsize=9, color=INK, bbox=dict(facecolor="white", edgecolor="none", pad=1.5), zorder=3)
    ax.set_yticks((1, 0), [g[0] for g in groups], color=INK, fontsize=10)
    ax.set(xlim=(min(groups[1][1]) - 0.008, 1.3 * base + 0.018), ylim=(-0.5, 1.8), xlabel="ε on the validation file (one point per seed)")
    ax.grid(axis="y", visible=False)
    ax.spines["left"].set_visible(False)
    ax.tick_params(length=0)
    fig.savefig(a.out, dpi=170, facecolor="white")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["calibration", "curves", "ablation", "seeds"])
    ap.add_argument("--truth")
    ap.add_argument("--submission", nargs="*", default=[])
    ap.add_argument("--reference", nargs="*", default=[])
    ap.add_argument("--out", required=True)
    ap.add_argument("--low", type=float, default=0.38)
    ap.add_argument("--high", type=float, default=0.48)
    ap.add_argument("--folder", default="/workspace/runs/ablation")
    ap.add_argument("--tflat", type=float, default=0.0, help="eps of the matched reference, drawn as a line")
    ap.add_argument("--metrics", default="/workspace/submission/validation/all_metrics.json")
    a = ap.parse_args()
    {"calibration": calibration, "curves": curves, "ablation": ablation, "seeds": seeds}[a.what](a)
