"""Cost figures of task.md section 7.3 for one trained network: parameters, bytes, multiply-accumulates, latency, throughput.

  python cost.py --network ../networks/seed1/net.pt --data TFlaT_validation_samples.parquet --out cost.json

MACs: torch.utils.flop_counter (matrix products; 1 MAC = 2 FLOPs) on single events without any padding, plus the element-wise products of the three-body module, counted
by formula; for a full event (10 tracks, 20 clusters) and as the mean over the events of the file (one count per combination of tracks, clusters and candidates).
Times start with the 395 input values in host memory and end with qr in host memory."""
import argparse
import json
import platform
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pyarrow
import pyarrow.parquet as pq
import torch
from torch.utils.flop_counter import FlopCounterMode

import features
from data import Store
from train import build, evaluate, predict32


def store(X, c):
    trk, clu, evt, nt, nc = features.convert(X, c["no_id"])
    mt, mc = np.arange(10) < nt[:, None], np.arange(20) < nc[:, None]
    return Store(dict(trk=trk[mt], clu=clu[mc], evt=evt, nt=nt, nc=nc), "cuda", c)


def convert_part(a):
    X, no_id = a
    trk, clu, evt, nt, nc = features.convert(X, no_id)
    return trk[np.arange(10) < nt[:, None]], clu[np.arange(20) < nc[:, None]], evt, nt, nc


@torch.no_grad()
def macs(net, S, c, i):
    n = int(S.length[i]) + 1                     # no padding
    with FlopCounterMode(display=False) as f:
        evaluate(net, S, torch.tensor([i], device="cuda"), n, None, c)
    return f.get_total_flops() // 2 + 2 * n ** 3 * c["three"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--network", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=12)
    ap.add_argument("--events", type=int, default=0, help="for tests: only the first events")
    a = ap.parse_args()
    f = torch.load(a.network, map_location="cpu", weights_only=True)
    c = f["config"]
    t = pq.read_table(a.data, columns=features.names())
    X = np.stack([t[k].to_numpy().astype(np.float64) for k in features.names()], 1)[:a.events or None]
    N = len(X)
    S = store(X[:200000], c)
    net = build(c, S)
    net.load_state_dict(f["state"])
    net.eval()
    used = [p for n, p in net.named_parameters() if n.split(".")[0] not in ("aid", "au", "av", "az")]           # the heads for hidden tracks serve the training only
    out = {"parameters_trainable": sum(p.numel() for p in net.parameters()), "parameters_non_trainable": sum(b.numel() for b in net.buffers()), "parameters_used_for_inference": sum(p.numel() for p in used),
           "model_size_bytes": sum(p.numel() * p.element_size() for p in used)}
    key = torch.stack([S.nt, S.nc, S.length], 1).cpu().numpy()
    kinds, first, count = np.unique(key, axis=0, return_index=True, return_counts=True)
    m = np.array([macs(net, S, c, int(i)) for i in first])
    out["macs_mean_padding_skipped"] = float((m * count).sum() / count.sum())
    full = [x for k, x in zip(kinds, m) if k[0] == 10 and k[1] == 20]
    if not full:                                                       # a constructed full event: the tokens of two events
        r = X[np.argmax((X[:, :270:27] != 0).sum(1))].copy()
        r[270:390] = X[np.argmax((X[:, 270:390:6] > 0).sum(1)), 270:390]
        G = store(np.stack([r, r]), c)
        assert int(G.nt[0]) == 10
        full = [macs(net, G, c, 0)]
        out["macs_full_event_note"] = f"constructed from two events: 10 tracks, {int(G.nc[0])} clusters"
    out["macs_full_event"] = float(max(full))
    out["macs_tool"] = f"torch.utils.flop_counter {torch.__version__} (MAC = FLOP / 2), plus the element-wise products of the three-body module by formula"

    @torch.no_grad()
    def one(i):
        s = time.perf_counter()
        torch.tanh(predict32(net, store(X[i:i + 1], c), c) * f["k"] / 2).item()
        return 1000 * (time.perf_counter() - s)

    lat = []
    for r in range(5):
        d = [one((r * 11000 + i) % N) for i in range(11000 if not a.events else 300)]
        d = np.array(d[1000 if not a.events else 100:])
        lat.append((np.median(d), np.quantile(d, 0.99)))
    lat = np.array(lat)
    out["latency_median_ms"], out["latency_p99_ms"] = (round(float(x), 3) for x in lat.mean(0))
    out["latency_spread_ms"] = [round(float(x), 3) for x in lat.std(0, ddof=1)]
    rate = []
    with ProcessPoolExecutor(a.workers) as pool:
        list(pool.map(convert_part, [(X[:100], c["no_id"])] * a.workers))
        for r in range(5):
            s = time.perf_counter()
            parts = list(pool.map(convert_part, [(X[i:i + 20000], c["no_id"]) for i in range(0, N, 20000)]))
            q = torch.tanh(predict32(net, Store({k: np.concatenate([p[j] for p in parts]) for j, k in enumerate(("trk", "clu", "evt", "nt", "nc"))}, "cuda", c), c) * f["k"] / 2).cpu().numpy()
            rate.append(len(q) / (time.perf_counter() - s))
    out["throughput_events_per_s"], out["throughput_spread"] = round(float(np.mean(rate))), round(float(np.std(rate, ddof=1)))
    out["hardware"] = f"{torch.cuda.get_device_name()}, {a.workers} CPU processes for the input features"
    out["precision"] = "float32"
    out["library_versions"] = {"python": platform.python_version(), "torch": torch.__version__, "numpy": np.__version__, "pyarrow": pyarrow.__version__}
    out["batch_size"] = "events of equal width together, 60000 pairs of tokens per batch"
    with open(a.out, "w") as g:
        json.dump(out, g, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
