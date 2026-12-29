"""Score events.

Usage: python predict.py --data FILE.npz --model MODEL_DIR --out predictions.csv [--threads 4]

FILE.npz has the layout of reference/convert.py. The score of an event is a deterministic function of its own inputs and the
trained parameters: no statistics of the file, no dependence on the order of the rows or on the ids. Higher = more NR-like."""
import argparse
import csv
import os
import sys


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", required=True)
    p.add_argument("--model", required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--threads", type=int, default=4)
    a = p.parse_args()
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = str(a.threads)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import numpy as np
    from erllr.io import read_inputs, without_nonfinite
    from erllr.model import Model

    ids, ev = read_inputs(a.data)
    ev, bad = without_nonfinite(ev)
    score = Model.load(a.model).score(ev)
    bad |= ~np.isfinite(score)
    if bad.any():                                   # does not occur in the public data; the checker refuses non-finite scores
        print("WARNING:", int(bad.sum()), "events with a non-finite input or score get the score 0 (most ER-like)")
        score[bad] = 0.0
    with open(a.out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["event_id", "score"])
        w.writerows([e, repr(float(v))] for e, v in zip(ids, score))
    print(len(ids), "events scored ->", a.out)


if __name__ == "__main__":
    main()
