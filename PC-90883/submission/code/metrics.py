"""eps (task.md section 7.1), log loss and AUC on the GPU, for the training log and the summary; the official numbers come from check.py."""
import math

import torch

EDGES = [0.1, 0.25, 0.45, 0.6, 0.725, 0.875]


def fast(logit, y):
    """eps, log loss and AUC from logits."""
    logit = logit.double()
    qr = torch.tanh(logit / 2)
    t = 2 * y.double() - 1
    b = torch.bucketize(qr.abs(), torch.tensor(EDGES, device=qr.device, dtype=torch.float64), right=True)
    n = torch.bincount(b, minlength=7).double()
    s = torch.bincount(b, weights=torch.sign(qr) * t, minlength=7)
    eps = float((s * s.abs() / n.clamp(min=1)).sum() / len(y))
    loss = float(torch.nn.functional.softplus(-t * logit).mean())
    r = torch.empty_like(logit)
    r[torch.argsort(logit)] = torch.arange(1, len(y) + 1, device=y.device, dtype=torch.float64)
    n1 = float(y.sum())
    auc = (float(r[y > 0].sum()) - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))
    return {"eps": eps, "loss": loss, "auc": auc}


def temperature(logit, y):
    """The one number k that minimises the log loss of k * logit (Newton steps)."""
    z, t = logit.double(), y.double()
    k = 1.0
    for _ in range(30):
        p = torch.sigmoid(k * z)
        g, h = float(((p - t) * z).mean()), float((p * (1 - p) * z * z).mean())
        k -= g / h
        if abs(g / h) < 1e-9:
            break
    return k if math.isfinite(k) else 1.0
