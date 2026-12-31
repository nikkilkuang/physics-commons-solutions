"""Predictions of a trained network in the format of the task.

  python predict.py --data TFlaT_test_samples.parquet --seed 1 --out predictions_seed1.parquet [--networks FOLDER]

Reads only the 395 allowed input columns (never the label or the index column) and the network of this seed. Every event is predicted on its
own, with 32-bit numbers (the choice of the pi0 and K_S candidates with 64-bit numbers, so that every computer finds the same ones). Output: row (int64, zero-based position in the file) and qr (float64 in [-1, 1]; positive means B0).

The input columns must be stored as 64-bit numbers, as in the public files: identification probabilities very close to 1 lose their
information in 32 bits. An event with infinite or absurdly large inputs, for which the network has no finite output, gets qr = 0."""
import argparse
import os

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import torch

import data
import features
from train import build, predict32


def candidates64(trk, mt, clu, mc, find=data.composites):
    """The pi0 and K_S candidates of data.py, chosen with 64-bit numbers. The windows for their masses are the only sharp decisions among the features. With
    the 32-bit numbers of the training, about one event in a million has a mass so close to an edge that a CPU and a GPU would choose different candidates."""
    return [x.float() if x.is_floating_point() else x for x in find(trk.double(), mt, clu.double(), mc)]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--networks", default=os.path.join(here, "..", "networks"), help="folder with seed<k>/net.pt")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu", help="cuda or cpu; the same numbers up to rounding, but a CPU is much slower")
    a = ap.parse_args()
    f = torch.load(os.path.join(a.networks, f"seed{a.seed}", "net.pt"), map_location="cpu", weights_only=True)
    c = f["config"]
    allowed = set(features.names())
    short = [x.name for x in pq.ParquetFile(a.data).schema_arrow if x.name in allowed and pa.types.is_floating(x.type) and x.type != pa.float64()]
    if short:
        print(f"WARNING: {len(short)} input columns (first: {short[0]}) are not stored as 64-bit numbers; qr will differ from the values for the original file")
    data.composites = candidates64
    store = data.Store(features.load(a.data, False, c["no_id"], a.workers), a.device, c)
    net = build(c, store, a.device)
    net.load_state_dict(f["state"])
    z = predict32(net, store, c)
    bad = ~torch.isfinite(z)
    if bad.any():
        print(f"WARNING: {int(bad.sum())} events have infinite or absurdly large inputs and get qr = 0; first rows: {torch.nonzero(bad)[:5, 0].tolist()}")
    qr = torch.tanh(torch.where(bad, 0, z) * f["k"] / 2).cpu().numpy().astype(np.float64)
    assert len(qr) == store.n and np.isfinite(qr).all() and (np.abs(qr) <= 1).all()
    pq.write_table(pa.table({"row": np.arange(len(qr), dtype=np.int64), "qr": qr}), a.out)
    print(f"{a.out}: {len(qr)} events, share with qr > 0: {(qr > 0).mean():.4f}")


if __name__ == "__main__":
    main()
