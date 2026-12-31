"""Predictions of the matched reference (public TFlaT network of one seed) for a parquet file:

  python predict_reference.py --data <file.parquet> --seed <k> --out <file> [--networks folder]

Uses predict() of run_tflat.py: the checkpoint with the best validation loss, only the 395 input columns, qr = 2 p - 1. The networks are
expected in <folder>/seed<k>/ (default: the folder networks next to this program), as run_tflat.py leaves them: config.yaml, model.py, utils.py, ckpt/checkpoint.model.keras."""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "code") if os.path.exists(os.path.join(HERE, "code", "run_tflat.py")) else HERE)
os.environ.setdefault("TF_FORCE_GPU_ALLOW_GROWTH", "true")
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
import gpu  # noqa: E402

if gpu.environment().get("LD_LIBRARY_PATH") != os.environ.get("LD_LIBRARY_PATH"):      # the CUDA libraries of pip must be known before the process starts
    os.execve(sys.executable, [sys.executable, *sys.argv], gpu.environment())
import run_tflat  # noqa: E402

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--networks", default=os.path.join(HERE, "networks"))
    a = ap.parse_args()
    p = run_tflat.predict(os.path.abspath(os.path.join(a.networks, f"seed{a.seed}")), a.data)
    run_tflat.write(a.out, p)
    print(f"{a.out}: {len(p)} events, share with qr > 0: {(p > 0.5).mean():.4f}")
