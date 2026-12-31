"""Muon for the hidden weight matrices (orthogonalised momentum), AdamW for everything else. Matrices of the same shape are handled in one batch."""
import torch


@torch.no_grad()
def orthogonal(g, steps=5):
    """Newton-Schulz iteration: nearly orthogonal matrices with the row and column spaces of g (N, a, b)."""
    x = g.float()
    flip = x.shape[1] > x.shape[2]
    if flip:
        x = x.transpose(1, 2)
    x = x / (x.flatten(1).norm(dim=1)[:, None, None] + 1e-7)
    for _ in range(steps):
        s = x @ x.transpose(1, 2)
        x = 3.4445 * x + (-4.7750 * s + 2.0315 * s @ s) @ x
    return x.transpose(1, 2) if flip else x


class Muon(torch.optim.Optimizer):
    """Learning rates are on the scale of AdamW: the update of a matrix is lr * 0.2 * sqrt(max(a, b)) times an orthogonal matrix."""

    def __init__(self, params, lr=1e-3, momentum=0.95, weight_decay=0.05):
        super().__init__([{"params": list(params)}], dict(lr=torch.tensor(lr, device="cuda"), momentum=momentum, weight_decay=weight_decay))
        shapes = {}
        for p in self.param_groups[0]["params"]:
            shapes.setdefault(tuple(p.shape), []).append(p)
        self.sets = list(shapes.values())
        self.buf = [torch.zeros(len(s), *s[0].shape, device=s[0].device) for s in self.sets]

    @torch.no_grad()
    def step(self):
        g = self.param_groups[0]
        for s, m in zip(self.sets, self.buf):
            d = torch.stack([p.grad if p.grad is not None else torch.zeros_like(p) for p in s])
            m.mul_(g["momentum"]).add_(d)
            u = orthogonal(d + g["momentum"] * m)
            f = g["lr"] * (0.2 * max(s[0].shape) ** 0.5)
            torch._foreach_mul_(s, 1 - g["lr"] * g["weight_decay"])
            torch._foreach_sub_(s, list((u * f).unbind(0)))

    def saved(self):
        return [m.cpu() for m in self.buf]

    def restore(self, buf):
        for m, x in zip(self.buf, buf):
            m.copy_(x)
