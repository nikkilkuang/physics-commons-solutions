"""ONNX export of a trained ratio network with a fixed composite of the class ratios, and its checks."""
import math

import torch
import torch.nn as nn


class Score(nn.Module):
    """x -> anomaly score. groups: list of lists of ratio networks (one list per view). Within a list the class log-ratios
    are averaged over the members (ensemble); all classes of all views are then combined by `combine`. All networks share
    one evaluation of the preprocessing (they must have the same cleaning)."""

    def __init__(self, groups, combine):
        super().__init__()
        self.pre = groups[0][0].pre
        self.groups = nn.ModuleList([nn.ModuleList(g) for g in groups])
        self.combine = combine

    def forward(self, x):
        f, fe = self.pre(x)
        out = []
        for g in self.groups:
            l = 0.0
            for m in g:
                o = m.dense(f, fe)
                l = l + (o[:, 1:] - o[:, :1])
            out.append(l * (1.0 / len(g)))
        return self.combine(torch.cat(out, 1) if len(out) > 1 else out[0])


class PowerMean(nn.Module):
    """log of the power mean of the class likelihood ratios: (1/alpha) log( sum_f w_f r_f^alpha ), r_f = n_class exp(l_f).

    alpha = 1: likelihood ratio of the equal mixture of the classes; alpha -> 0: mean of the log ratios (all classes must
    agree); alpha -> infinity: largest ratio. l_f = logit_f - logit_0 of a network trained with prior 1/2 for the background
    and 1/(2 n_class) for every class. weights: w_f (sum 1), one per column of the input."""

    def __init__(self, n_class, alpha, weights):
        super().__init__()
        self.alpha, self.shift = float(alpha), math.log(n_class)
        self.register_buffer("lnw", torch.log(torch.tensor([weights], dtype=torch.float32)))

    def forward(self, l):
        a = l * self.alpha + self.lnw
        m = a.amax(1, keepdim=True)
        return (m + torch.log(torch.exp(torch.clamp(a - m, min=-60.0)).sum(1, keepdim=True)))[:, 0] * (1.0 / self.alpha) + self.shift


class Student(nn.Module):
    """One small network with a single output (track budget10k)."""

    def __init__(self, net):
        super().__init__()
        self.net = net

    def forward(self, x):
        return self.net(x)[:, 0]


class Chunked(nn.Module):
    """Evaluates the score in `chunks` consecutive slices of the batch. Same numbers; it only bounds the memory of large
    batches (check.py uses 262,144 events), because intermediate tensors of one slice are freed before the next one."""

    def __init__(self, inner, chunks):
        super().__init__()
        self.inner, self.chunks = inner, chunks

    def forward(self, x):
        n = x.shape[0]
        cut = [torch.div(n * c, self.chunks, rounding_mode="trunc") for c in range(self.chunks)] + [n]
        return torch.cat([self.inner(x[a:b]) for a, b in zip(cut[:-1], cut[1:])])


def export(model, path, opset=17, chunks=1):
    model.eval()
    if chunks > 1:
        model = Chunked(model, chunks)
    torch.onnx.export(model, (torch.zeros(64, 57),), path, input_names=["x"], output_names=["score"],
                      dynamic_axes={"x": {0: "n"}, "score": {0: "n"}}, dynamo=False, opset_version=opset)


def edge_cases(n=2048, seed=1):
    """Legal but extreme inputs that random test samples rarely contain; the score must be finite for all of them."""
    g = torch.Generator().manual_seed(seed)
    u = lambda *k: torch.rand(*k, generator=g)
    pi = math.pi
    out = [torch.zeros(4, 57)]                                                 # empty events, MET = 0
    for slot in (1, 5, 9):                                                     # e, mu, jet: pairs of equal pT
        for sep in ("back-to-back", "same direction"):
            x = torch.zeros(n, 57)
            pt, f, e = 4 * torch.exp(u(n) * math.log(1000.0)), (2 * u(n) - 1) * pi, 4 * u(n) - 2
            d = pi if sep == "back-to-back" else 0.0
            tiny = 1e-4 * (2 * u(n) - 1) * (u(n) < 0.5)
            g2 = (f + d + tiny + pi) % (2 * pi) - pi
            x[:, 0], x[:, 2] = pt * (u(n) < 0.5), f
            x[:, 3 * slot:3 * slot + 3] = torch.stack([pt, e, f], 1)
            x[:, 3 * slot + 3:3 * slot + 6] = torch.stack([pt * (1 - 1e-7 * (u(n) < 0.5)), -e if d else e, g2], 1)
            out.append(x)
    x = torch.zeros(n, 57)                                                     # all slots occupied, up to 6 TeV
    x[:, 0::3] = torch.sort(4 * torch.exp(u(n, 19) * math.log(1500.0)), 1, descending=True).values
    x[:, 4::3], x[:, 2::3] = 8 * u(n, 18) - 4, (2 * u(n, 19) - 1) * pi
    out.append(x)
    return torch.cat(out)


def verify(model, path, x, task="/task"):
    """ONNX vs PyTorch on x (float32 events), finite scores there and on edge_cases(), and, if available, the operator / size
    inspection of the task's check.py."""
    import os
    import sys

    import numpy as np
    import onnxruntime as ort
    so = ort.SessionOptions()
    so.intra_op_num_threads = torch.get_num_threads()
    s = ort.InferenceSession(path, so, providers=["CPUExecutionProvider"])
    run = lambda z: np.concatenate([s.run(None, {"x": z[i:i + 65536].numpy()})[0] for i in range(0, len(z), 65536)])
    y, ye = run(x), run(edge_cases())
    with torch.no_grad():
        t = torch.cat([model(x[i:i + 65536]) for i in range(0, len(x), 65536)]).numpy()
    out = {"n": len(x), "max_abs_diff_onnx_torch": float(np.abs(y - t).max()), "score_min": float(y.min()),
           "score_max": float(y.max()), "finite": bool(np.isfinite(y).all()), "finite_on_edge_cases": bool(np.isfinite(ye).all())}
    out["ok"] = (out["finite"] and out["finite_on_edge_cases"] and y.shape == (len(x),)
                 and out["max_abs_diff_onnx_torch"] < 1e-3)
    if os.path.exists(os.path.join(task, "check.py")):
        sys.path.insert(0, task)
        import check
        info, err = check.inspect_model(path)
        out.update(inspect_error=err, stored_numbers=None if err else info["params"])
        out["ok"] = out["ok"] and err is None
    return out
