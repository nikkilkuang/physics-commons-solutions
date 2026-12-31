"""Checks of the inputs and of the network on validation events (labels are not used). Usage: python tests.py --data VALIDATION.parquet [--network net.pt]

 1 the output of an event does not depend on the padding or on the other events of the batch
 2 charge conjugation of the file columns flips the sign of the output exactly
 3 the order of the clusters does not matter; mirror reflection and rotation about the beam axis change the output only through the lab quantities
 4 the index column and the label are not read: a file without them gives the same output, and so does a file with the events in another order
 5 training only: what is hidden (identification, charge) cannot be read from any other input"""
import argparse
import os
import tempfile

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import torch

import features as FE
from data import Store, hide, width
from train import DEFAULT, build, evaluate, predict32

ap = argparse.ArgumentParser()
ap.add_argument("--data", required=True)
ap.add_argument("--network", help="a trained network; else random weights")
ap.add_argument("--events", type=int, default=400)
a = ap.parse_args()
torch.manual_seed(0)
f = torch.load(a.network, map_location="cpu", weights_only=True) if a.network else {"config": {**DEFAULT, "seed": 1}}
c = f["config"]
cols = FE.names()
t = pq.ParquetFile(a.data).read_row_group(0).slice(0, a.events)
X = np.stack([t[k].to_numpy().astype(np.float64) for k in cols], 1)
N = len(X)


def store(X, no_id=False):
    trk, clu, evt, nt, nc = FE.convert(X.copy(), no_id)
    return Store(dict(trk=trk[np.arange(10) < nt[:, None]], clu=clu[np.arange(20) < nc[:, None]], evt=evt, nt=nt, nc=nc), "cuda", {**c, "no_id": no_id or c["no_id"]})


S = store(X)
net = build(c, S)
if a.network:
    net.load_state_dict(f["state"])
else:
    torch.nn.init.normal_(net.h2.weight, std=0.5)
net.eval()


@torch.no_grad()
def out(S, w=40, idx=None):
    return torch.cat([evaluate(net, S, i, w, None, c) for i in (torch.arange(S.n, device="cuda") if idx is None else idx).split(100)])


def turn(X, a, mirror=False):
    Y = X.copy()
    for col, real in [(3 + 27 * k, 1 + 27 * k) for k in range(10)] + [(270 + 2 + 6 * k, 270 + 6 * k) for k in range(20)]:
        v = (-Y[:, col] if mirror else Y[:, col]) + a
        Y[:, col] = np.where(Y[:, real] > 0, (v + np.pi) % (2 * np.pi) - np.pi, 0)
    ca, sa = np.cos(a), np.sin(a)
    for k in range(10):
        x, y = Y[:, 22 + 27 * k].copy(), Y[:, 23 + 27 * k].copy()
        y = -y if mirror else y
        Y[:, 22 + 27 * k], Y[:, 23 + 27 * k] = ca * x - sa * y, sa * x + ca * y
    return Y


q = lambda z: torch.tanh(z / 2)  # noqa: E731
base = out(S)
print(f"{N} events, rms of qr {float(q(base).square().mean().sqrt()):.3f}")
alone = torch.cat([out(S, width(int(S.length[i])), torch.tensor([i], device="cuda")) for i in range(min(N, 200))])
d = float((q(alone) - q(base[:len(alone)])).abs().max())
print(f"1 alone in the batch and with the smallest padding: largest change of qr {d:.1e}")
assert d < 1e-5
Y = X.copy()
Y[:, 0:270:27] *= -1
d = float((q(out(store(Y))) + q(base)).abs().max())
print(f"2 the charge columns flipped in the file: largest |qr(x) + qr(flipped x)| {d:.1e}")
assert d == 0
Y, nc, rng = X.copy(), (X[:, 270:390:6] > 0).sum(1), np.random.default_rng(0)
for i in range(N):
    C = X[i, 270:390].reshape(20, 6).copy()
    C[:nc[i]] = C[rng.permutation(nc[i])]
    Y[i, 270:390] = C.ravel()
d = float((q(out(store(Y))) - q(base)).abs().max())
assert d < 1e-5
print(f"3 clusters in another order: largest change of qr {d:.1e}; mirror: rms {float((q(out(store(turn(X, 0.0, True)))) - q(base)).square().mean().sqrt()):.3f}; "
      f"rotation by 1 rad: rms {float((q(out(store(turn(X, 1.0)))) - q(base)).square().mean().sqrt()):.3f}")
with tempfile.TemporaryDirectory() as d:
    p = rng.permutation(N)
    res = {}
    for name, tab in (("whole file", t), ("only the inputs", t.select(cols)), ("other order", t.take(p))):
        pq.write_table(tab, os.path.join(d, "x.parquet"))
        res[name] = predict32(net, Store(FE.load(os.path.join(d, "x.parquet"), False, c["no_id"], 1, verbose=False), "cuda", c), c)
    d, e = float((q(res["whole file"]) - q(res["only the inputs"])).abs().max()), float((q(res["whole file"])[torch.from_numpy(p).cuda()] - q(res["other order"])).abs().max())
    print(f"4 without the label and index columns: largest change of qr {d:.1e}; events in another order: {e:.1e}")
    assert d == 0 and e < 1e-5
if c["aux"]:
    idx, R = torch.arange(N, device="cuda"), []
    for s in (S, store(X, True)):                      # the true file, and a copy without any identification
        x, k, _, g, _ = s.batch(idx, 40)
        torch.manual_seed(5)
        R.append(hide(x, g, k, s.dims, 1.0))
    ev = R[0][2][0].any(1)
    d, e = float((R[0][0] - R[1][0])[ev].abs().max()), float((R[0][1] - R[1][1])[ev].abs().max())
    print(f"5 all identifications of {int(ev.sum())} events hidden: largest difference to a file without identification: tokens {d:.1e} (16-bit rounding), geometry {e:.1e}")
    assert d < 0.02 and e < 1e-5
    Y = X.copy()
    Y[:, 0:270:27] *= rng.choice([-1, 1], (N, 10))     # other charges in the file: after hiding all of them, the particles and the event token must be the same
    R = []
    for s in (S, store(Y)):
        x, k, _, g, _ = s.batch(idx, 40)
        x[..., 0] = x[..., s.dims[0]] = x[..., 6] = 0  # the network never gets the first two; the size of the total charge stays visible on purpose
        torch.manual_seed(5)
        x, g, target = hide(x, g, k, s.dims, 1.0)
        R.append((x, g, target, k))
    ev, m = R[0][2][2].any(1), ((R[0][3] < 3) & (R[1][3] < 3))[..., None]
    d, e = float(((R[0][0] - R[1][0]) * m)[ev].abs().max()), float(((R[0][1] - R[1][1]) * m)[ev].abs().max())
    print(f"  all charges of {int(ev.sum())} events hidden: tokens {d:.1e}, geometry {e:.1e} (without the size of the total charge and the K_S candidates, which need opposite charges)")
    assert d == 0 and e == 0
print("all checks passed")
