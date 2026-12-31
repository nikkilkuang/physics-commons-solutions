"""Figure of task.md section 11 on the test file: D_i against <r>_i in the seven bins, separately for B0 and B0bar tags,
for the submission (6 seeds) and the matched TFlaT reference (7 seeds). Made by us (our evaluation, verification 0).

Inputs:
- D_i per bin and tag: from check.py's report on the test file, evaluation/checker/report_final.json
  (`<file>.count` = count[i][q][y], flattened as i*4 + q*2 + y; correct tags are those with y = q);
- <r>_i per bin and tag: from the submitted test prediction files only (submission/predictions_seed<k>.parquet and
  reference_seed<k>.parquet, columns row and qr). No label, truth or test-input file is read, and nothing is scored.
Binning and tags are those of check.py v1.3 (class Run): r = |qr|; bin = searchsorted(EDGES, r, side="right"), or 7
(untagged) if qr == 0; q = 1 (tagged as B0) if qr > 0, else 0. Files are taken in the order of their seed numbers, as
check.py's prediction_files does, so S1..S6 and R1..R7 of the report are these files.

Check of every cell: |<r> - D| computed here, as check.py does it (math.fsum of r and -sum(s)), must equal the report's
calib_plus (q = 1) and calib_minus (q = 0); also the number of events per bin and tag must equal the report's counts.
The script stops if any cell differs by more than 1e-12 and prints the largest difference.

Usage: python3 -I make_test_figure.py REPORT_JSON SUBMISSION_DIR OUT_DIR
Writes OUT_DIR/test_calibration.png and OUT_DIR/test_calibration_values.csv.
"""
import csv, json, math, os, re, sys

import numpy as np
import pyarrow.parquet as pq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

EDGES = [0.1, 0.25, 0.45, 0.6, 0.725, 0.875]  # inner edges, as in check.py
NB = 7
GROUPS = (("S", "predictions", "Submission, mean of 6 seeds"), ("R", "reference", "Matched reference (TFlaT), mean of 7 seeds"))
TAGS = ((1, "B0", "tagged as $B^0$", "plus", "o", "#1f77b4"), (0, "B0bar", "tagged as $\\overline{B}^0$", "minus", "s", "#ff7f0e"))


def files(folder, form):
    out = {}
    for name in os.listdir(folder):
        m = re.fullmatch(form + r"_seed([0-9]+)\.parquet", name)
        if m:
            out[int(m.group(1))] = os.path.join(folder, name)
    return [(k, out[k]) for k in sorted(out)]


def qr_of(path):
    tab = pq.ParquetFile(path).read(columns=["row", "qr"])
    row, qr = tab["row"].to_numpy(), tab["qr"].to_numpy()
    out = np.empty(len(qr))
    out[row] = qr
    return out


def cells(rep, key, qr):
    c = rep[f"{key}.count"]
    r = np.abs(qr)
    b = np.where(qr == 0, NB, np.searchsorted(np.array(EDGES), r, side="right"))
    q = (qr > 0).astype(np.int64)
    out, worst = {}, 0.0
    for i in range(NB):
        for tq, tag, _, name, _, _ in TAGS:
            m = (b == i) & (q == tq)
            n = int(m.sum())
            right, wrong = c[i * 4 + tq * 2 + tq], c[i * 4 + tq * 2 + (1 - tq)]
            assert n == right + wrong, (key, i, tag, n, right + wrong)
            S = right - wrong
            a = math.fsum(r[m].tolist() + [-S])            # sum over the cell of (r - s), as in check.py
            mean_r = math.fsum(r[m].tolist()) / n
            D = S / n
            calib = rep[f"{key}.bin{i + 1}.calib_{name}"]
            diff = abs(abs(a) / n - calib)
            worst = max(worst, diff)
            if diff > 1e-12:
                sys.exit(f"MISMATCH {key} bin {i + 1} {tag}: |<r> - D| = {abs(a) / n!r}, report {calib!r}")
            w = wrong / n
            out[(i, tq)] = dict(n=n, D=D, D_err=2 * math.sqrt(w * (1 - w) / n), mean_r=mean_r, r_minus_D=a / n,
                                err=rep[f"{key}.bin{i + 1}.calib_{name}.err"])
    return out, worst


def main(report, sub, outdir):
    rep = json.load(open(report))
    rows, means, worst = [], {}, 0.0
    for g, form, _ in GROUPS:
        per = {}
        for k, (seed, path) in enumerate(files(sub, form)):
            per[seed], w = cells(rep, f"{g}{k + 1}", qr_of(path))
            worst = max(worst, w)
            for (i, tq), x in sorted(per[seed].items()):
                rows.append([g, seed, i + 1, "B0" if tq else "B0bar", x["n"], f"{x['D']:.6f}", f"{x['D_err']:.6f}",
                             f"{x['mean_r']:.6f}", f"{x['r_minus_D']:+.6f}", f"{x['err']:.6f}"])
        assert len(per) == (6 if g == "S" else 7), (g, len(per))
        seeds = sorted(per)
        means[g] = {c: {f: sum(per[s][c][f] for s in seeds) / len(seeds) for f in ("D", "D_err", "mean_r", "r_minus_D", "err")}
                    for c in per[seeds[0]]}
    print(f"all cells match calib_plus / calib_minus of the report; largest |difference| = {worst:.3e}")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "test_calibration_values.csv"), "w", newline="") as fh:
        wr = csv.writer(fh)
        wr.writerow(["group", "seed", "bin", "tag", "n_events", "D", "D_stat_err", "mean_r", "mean_r_minus_D", "mean_r_minus_D_err"])
        wr.writerows(rows)

    fig, ax = plt.subplots(2, 2, figsize=(13, 9), sharex=True, gridspec_kw={"height_ratios": [3, 1.4]})
    for col, (g, _, title) in enumerate(GROUPS):
        top, bot = ax[0][col], ax[1][col]
        top.plot([0, 1], [0, 1], "--", color="0.4", lw=1.2)
        top.text(0.6, 0.5, "perfect calibration", color="0.35")
        bot.axhline(0, color="0.4", lw=1.2, ls="--")
        for tq, _, label, _, marker, color in TAGS:
            x = [means[g][(i, tq)]["mean_r"] for i in range(NB)]
            top.errorbar(x, [means[g][(i, tq)]["D"] for i in range(NB)], yerr=[means[g][(i, tq)]["D_err"] for i in range(NB)],
                         fmt=marker, color=color, ms=7, lw=1.0, label=label)
            bot.errorbar(x, [-100 * means[g][(i, tq)]["r_minus_D"] for i in range(NB)],
                         yerr=[100 * means[g][(i, tq)]["err"] for i in range(NB)], fmt=marker, color=color, ms=6, lw=1.0)
        top.set_title(title)
        top.set_xlim(0, 1); top.set_ylim(0, 1.02)
        top.set_ylabel("measured dilution D = 1 − 2w")
        top.legend(loc="upper left", frameon=False)
        bot.set_ylabel("D − ⟨r⟩ (in 0.01)")
        bot.set_xlabel("mean predicted dilution ⟨r⟩ in the bin")
    fig.suptitle("Test file (1,000,000 events), the seven bins of the task. Made by us (our evaluation, verification 0): "
                 "D from check.py's report, ⟨r⟩ from the submitted test predictions.\nError bars: statistical error of one file.",
                 fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(os.path.join(outdir, "test_calibration.png"), dpi=110, metadata={"Software": None})


if __name__ == "__main__":
    main(*sys.argv[1:4])
