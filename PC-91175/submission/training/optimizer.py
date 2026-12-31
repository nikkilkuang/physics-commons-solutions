"""One training step for many networks side by side, made fast for small networks.

Optimizer: Muon (K. Jordan et al. 2024) for the larger matrices: the averaged gradient is replaced by the nearest matrix whose singular values are all about 1, so all directions of a matrix learn equally fast. AdamW for all other parameters. The gradient of every network is clipped by itself.
All parameters lie in one array (networks, parameters); the parameters of the network are parts of this array. Matrices of similar size are filled up with zeros and treated together. So a step needs about 100 operations instead of more than 1,000.
Step: on a GPU the whole training step is recorded once (CUDA graph) and then repeated, which saves the time for starting several hundred small operations one by one."""
import torch


def orthogonal(x, steps=5):
    """Newton-Schulz iteration: keeps the singular vectors of x (matrices, rows, columns), rows <= columns, and brings the singular values close to 1; rows and columns of zeros stay zero. The three coefficients and the number of steps are those of the published program."""
    x = x / (x.square().sum((1, 2), keepdim=True).sqrt() + 1e-8)
    for _ in range(steps):
        a = torch.bmm(x, x.transpose(1, 2))
        y = torch.bmm(a, x)
        x = 3.4445 * x - 4.7750 * y + 2.0315 * torch.bmm(a, y)
    return x


class Optimizer:
    """lr, decay: AdamW; muon, muon_decay, momentum: matrices with at least `smallest` rows and columns (muon = 0: AdamW for all). average: decay of a running mean of the parameters (0: none).
    Weight decay of AdamW only for the matrices. step(rate, keep): rate is the present share of the full learning rates, keep the present decay of the running mean; both are tensors on the device of the networks, because a recorded step can only read tensors."""
    def __init__(self, net, lr, decay, muon=0., muon_decay=0., momentum=.95, smallest=16, average=0.):
        self.lr, self.decay, self.muon, self.muon_decay, self.momentum = lr, decay, muon, muon_decay, momentum
        matrix = lambda p: p.dim() == 3 and p.shape[1] > 1
        large = [p for p in net.parameters() if muon and p.dim() == 3 and min(p.shape[1:]) >= smallest]
        ids = {id(p) for p in large}
        rest = [p for p in net.parameters() if id(p) not in ids]
        self.P = large + [p for p in rest if matrix(p)] + [p for p in rest if not matrix(p)]           # Muon; AdamW with decay; AdamW without decay
        self.values = torch.cat([p.detach().flatten(1) for p in self.P], 1)
        M, device, k, place = len(self.values), self.values.device, 0, []
        for p in self.P:
            n = p[0].numel()
            p.data = self.values[:, k:k + n].view_as(p)
            place.append(k)
            k += n
        size = lambda Q: sum(p[0].numel() for p in Q)
        self.n1, self.n2 = size(large), size(large) + size([p for p in rest if matrix(p)])
        self.first, self.second, self.t = torch.zeros(M, k - self.n1, device=device), torch.zeros(M, k - self.n1, device=device), torch.zeros((), dtype=torch.float64, device=device)          # t: number of steps
        self.speed = torch.zeros(M, self.n1, device=device)
        self.mean = self.values.clone() if average else None
        # groups of matrices: every matrix lying (rows <= columns), filled up with zeros; `where` says for every place of the filled matrix which parameter it holds (n1: none)
        self.groups, back, start = [], torch.zeros(self.n1, dtype=torch.long), 0
        for low, high in ((0, 32), (32, 100), (100, 10 ** 9)):
            Q = [(p, a) for p, a in zip(large, place) if low < min(p.shape[1:]) <= high]
            if not Q: continue
            R, C = max(min(p.shape[1:]) for p, _ in Q), max(max(p.shape[1:]) for p, _ in Q)
            where, scale = torch.full((len(Q), R, C), self.n1), []
            for i, (p, a) in enumerate(Q):
                r, c = p.shape[1:]
                w = torch.arange(a, a + r * c).view(r, c)
                w = w.T if r > c else w
                where[i, :w.shape[0], :w.shape[1]] = w
                scale.append(max(1., c / r) ** .5)
            used = (where.flatten() < self.n1).nonzero()[:, 0]
            back[where.flatten()[used]] = start + used
            start += where.numel()
            self.groups.append((where.to(device), torch.tensor(scale, device=device)[None, :, None, None]))
        self.back = back.to(device)

    @torch.no_grad()
    def step(self, rate, keep):
        g = torch.cat([p.grad.flatten(1) for p in self.P], 1)
        size = g.square().sum(1, keepdim=True).sqrt()
        g = g.nan_to_num(0., 0., 0.) * torch.where(size.isfinite(), (1 / (size + 1e-6)).clamp(max=1.), 0.)          # a gradient that is not finite is set to zero
        a, v = g[:, self.n1:], self.values[:, self.n1:]
        self.t += 1
        self.first.lerp_(a, .1)
        self.second.mul_(.999).addcmul_(a, a, value=.001)
        v[:, :self.n2 - self.n1].mul_(1 - rate * self.lr * self.decay)
        v.sub_(rate * self.lr / (1 - .9 ** self.t) * self.first / ((self.second / (1 - .999 ** self.t)).sqrt() + 1e-8))
        if self.n1:
            a, v = g[:, :self.n1], self.values[:, :self.n1]
            self.speed.mul_(self.momentum).add_(a)
            u = torch.nn.functional.pad(a + self.momentum * self.speed, (0, 1))
            out = []
            for where, scale in self.groups:
                x = u[:, where]
                out.append((orthogonal(x.flatten(0, 1)).view_as(x) * scale).flatten(1))
            v.mul_(1 - rate * self.muon * self.muon_decay).sub_(rate * self.muon * torch.cat(out, 1)[:, self.back])
        if self.mean is not None: self.mean.lerp_(self.values, 1 - keep)

    def finish(self):
        """The networks get the running mean of their parameters, if there is one."""
        if self.mean is not None: self.values.copy_(self.mean)
        for p in self.P: p.grad = None


class Step:
    """compute(*inputs): one complete training step (forward, backward, optimizer) for inputs of fixed shapes; returns a tensor for the log. The first calls run normally; then the step is recorded and repeated with new inputs."""
    def __init__(self, compute, start=6):
        self.compute, self.start, self.calls, self.graph, self.inputs = compute, start, 0, None, None

    def __call__(self, *inputs):
        if self.inputs is None: self.inputs = [t.clone() for t in inputs]
        for a, b in zip(self.inputs, inputs): a.copy_(b)
        self.calls += 1
        if self.graph is None and self.calls > self.start and self.inputs[0].is_cuda:
            self.graph = torch.cuda.CUDAGraph()
            with torch.cuda.graph(self.graph): self.result = self.compute(*self.inputs)         # only records
        if self.graph is None: self.result = self.compute(*self.inputs)
        else: self.graph.replay()
        return self.result
