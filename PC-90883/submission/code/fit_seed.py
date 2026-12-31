"""Trains one network of the submission from the two public files and a seed.

  python fit_seed.py --train TFlaT_training_samples.parquet --val TFlaT_validation_samples.parquet --seed 1 --out networks/seed1

The training file is used to fit. The validation file is used for the curve and for one number, the temperature k of the output; the
weights are those after the last step, so no epoch is chosen. No other file is read (settings: config.json next to this program).
Any whole number from 1 to 2147483647 is a valid seed, and every random choice follows from it. After an interruption, the same command continues
after the last complete epoch. --no-id: the variant without the 160 identification columns (task.md section 6)."""
import argparse
import csv
import json
import os
import platform
import time

os.environ.setdefault("PYTORCH_CUDA_ALLOC_CONF", "expandable_segments:True")          # before torch starts; less unused memory, no effect on the numbers

import numpy as np  # noqa: E402
import torch  # noqa: E402

import features  # noqa: E402
import metrics  # noqa: E402
from data import Store  # noqa: E402
from train import DEFAULT, fit, predict32  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--train", required=True)
    ap.add_argument("--val", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--config", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "config.json"))
    ap.add_argument("--no-id", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--set", nargs="*", default=[], metavar="key=value", help="other settings, for tests and for the ablation")
    a = ap.parse_args()
    assert 1 <= a.seed <= 2147483647, "the seed must be a whole number from 1 to 2147483647"
    with open(a.config) as f:
        given = json.load(f)
    assert set(given) <= set(DEFAULT), f"unknown settings: {set(given) - set(DEFAULT)}"
    c = {**DEFAULT, **given, "seed": a.seed}
    for s in a.set:
        k, v = s.split("=", 1)
        assert k in DEFAULT, k
        c[k] = json.loads(v)
    c["no_id"] = c["no_id"] or a.no_id
    os.makedirs(a.out, exist_ok=True)
    assert not os.path.exists(os.path.join(a.out, "net.pt")), "this folder already holds a finished network"
    start = time.time()

    def log(s):
        print(s, flush=True)
        with open(os.path.join(a.out, "training.log"), "a") as f:
            f.write(f"{time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())} {s}\n")

    torch.backends.cuda.matmul.allow_tf32 = True
    train, val = (Store(features.load(p, True, c["no_id"], a.workers), "cuda", c) for p in (a.train, a.val))
    torch.cuda.empty_cache()
    log(f"{train.n} training and {val.n} validation events, {time.time() - start:.0f} s")
    net, info = fit(c, train, val, log, checkpoint=os.path.join(a.out, "checkpoint.pt"))
    z = predict32(net, val, c)
    k = metrics.temperature(z, val.y)
    torch.save({"config": c, "k": k, "state": {n: x.cpu() for n, x in net.state_dict().items()}}, os.path.join(a.out, "net.pt"))
    hist = info.pop("history")
    keys = sorted({x for h in hist for x in h}, key=lambda x: (x != "epoch", x != "train_loss", x))
    with open(os.path.join(a.out, "curves.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, keys)
        w.writeheader()
        w.writerows(hist)
    m = metrics.fast(z * k, val.y)
    np.save(os.path.join(a.out, "validation_logit.npy"), z.cpu().numpy())          # before the temperature
    with open(os.path.join(a.out, "summary.json"), "w") as f:
        json.dump({"seed": a.seed, "without_identification_columns": c["no_id"], "k": k, "validation": m, **info, "peak_gpu_memory_gb": round(torch.cuda.max_memory_allocated() / 1e9, 2),
                   "gpu": torch.cuda.get_device_name(), "torch": torch.__version__, "python": platform.python_version(), "total_seconds": round(time.time() - start), "config": c}, f, indent=1)
    os.remove(os.path.join(a.out, "checkpoint.pt"))
    log(f"validation: eps {m['eps']:.5f}, log loss {m['loss']:.5f}, AUC {m['auc']:.5f}, k {k:.4f}")


if __name__ == "__main__":
    main()
