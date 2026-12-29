"""Train the ER/NR likelihood-ratio score.

Usage: python train.py --data /data/public --manifest training_manifest.txt --seed K --out MODEL_DIR [--threads 4]

Reads only the events of the manifest from DATA/ER.npz and DATA/NR500.npz; writes MODEL_DIR/model.npz."""
import argparse
import os
import sys
import time


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--data", required=True)
    p.add_argument("--manifest", required=True)
    p.add_argument("--seed", type=int, required=True)
    p.add_argument("--out", required=True)
    p.add_argument("--threads", type=int, default=4)
    a = p.parse_args()
    if a.seed < 1:
        sys.exit("the seed must be a positive integer")
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = str(a.threads)
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import torch
    torch.set_num_threads(a.threads)
    from erllr.io import read_training
    from erllr.model import Model

    start = time.time()
    ids, ev, y = read_training(a.data, a.manifest)
    print("read", len(ids), "training events:", int((y == 0).sum()), "ER,", int((y == 1).sum()), "NR", flush=True)
    Model().fit(ev, y, a.seed).save(a.out)
    print("model written to", a.out, " wall %.1f s" % (time.time() - start))


if __name__ == "__main__":
    main()
