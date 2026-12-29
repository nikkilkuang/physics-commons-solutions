"""Test of predict.py on the mock files: two runs, two row orders, a part of the rows, other thread numbers. The scores of an event
must agree within 1e-4 (tolerance of the level-1 rerun) and all scores must be finite.

Usage: python check_predictions.py --mock DIR --model MODEL_DIR --out DIR"""
import argparse
import csv
import os
import subprocess
import sys
import numpy as np


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--mock", required=True)
    p.add_argument("--model", required=True)
    p.add_argument("--out", required=True)
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    predict = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "predict.py")
    runs = (("first run", "mock_input.npz", 4), ("second run", "mock_input.npz", 4),
            ("other row order", "mock_input_other_order.npz", 4), ("30 % of the rows", "mock_input_part.npz", 4),
            ("one thread", "mock_input.npz", 1))
    reference, ok = None, True
    for name, file, threads in runs:
        out = os.path.join(a.out, "check_" + name.replace(" ", "_").replace("%", "pct") + ".csv")
        subprocess.run([sys.executable, predict, "--data", os.path.join(a.mock, file), "--model", a.model, "--out", out,
                        "--threads", str(threads)], check=True, stdout=subprocess.DEVNULL)
        with open(out) as f:
            rows = list(csv.reader(f))
        assert rows[0] == ["event_id", "score"]
        score = {i: float(v) for i, v in rows[1:]}
        assert len(score) == len(rows) - 1, "duplicated ids"
        reference = reference or score
        v = np.array(list(score.values()))
        diff = max(abs(score[i] - reference[i]) for i in score)
        ok &= diff <= 1e-4 and np.isfinite(v).all()
        print("%-18s %6d events, finite: %s, distinct scores: %d, largest difference to the first run: %.2e"
              % (name, len(score), np.isfinite(v).all(), len(np.unique(v)), diff))
        os.remove(out)
    print("PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
