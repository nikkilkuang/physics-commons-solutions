"""Training of the multi-class ratio network: SM background vs. generic perturbation classes."""
import math
import time

import torch
import torch.nn.functional as TF

from store import build, cat_batches
from synth import Synth


class Stratified:
    """Unbiased importance sampling of background events: cells in (n_lepton, n_jet) are drawn with probability ~
    population^(1-power) and carry the compensating weight, so rare configurations enter with less gradient noise."""

    def __init__(self, x, seed, power=0.5):
        pt = x[:, 0::3]
        c = (pt[:, 1:9] > 0).sum(1).clamp(max=5) * 8 + (pt[:, 9:] > 0).sum(1).clamp(max=7)
        n = torch.bincount(c, minlength=48).double()
        self.order = torch.argsort(c, stable=True)
        self.start, self.n = torch.cumsum(n, 0) - n, n
        f = n / n.sum()
        s = torch.where(n > 0, f.clamp(min=1e-12) ** (1 - power), torch.zeros((), dtype=torch.double))
        self.share = s / s.sum()
        self.w = torch.where(n > 0, f / self.share.clamp(min=1e-300), torch.zeros((), dtype=torch.double)).float()
        self.g = torch.Generator().manual_seed(seed)

    def draw(self, k):
        c = torch.multinomial(self.share, k, replacement=True, generator=self.g)
        i = self.start[c] + torch.floor(torch.rand(k, generator=self.g, dtype=torch.double) * self.n[c])
        return self.order[i.long()], self.w[c]


class Trainer:
    """Trains ratio networks: class 0 = SM background (prior 1/2), class i = classes[i-1] (prior 1/(2F) each).

    The background features and the object pools are computed once and shared by all networks trained with this object;
    every network has its own random streams (initialisation, synthetic events, sampling), all derived from its seed."""

    def __init__(self, pre, keys, xfit, xva, classes, strat=0.5, log=print):
        t0 = time.time()
        self.pre, self.keys, self.classes, self.log = pre, keys, classes, log
        self.S, self.Sv = Synth(xfit, 0), Synth(xva, 0)
        self.P = Stratified(xfit, 0, strat)
        self.vb = build(pre, xva, keys=keys)
        self.sb = build(pre, xfit, keys=keys)
        log(f"  background features ready ({time.time() - t0:.0f}s)")

    def fit(self, net, steps, bs=8192, lr=3e-3, wd=1e-4, seed=1000, evals=8, ema=0.999, rounds=3, pool=500_000, nval=40_000,
            clip=1.0):
        """Synthetic events are generated in `rounds` independent pools of `pool` events per class. AdamW with warm-up and
        cosine decay; the result is the exponential moving average of the weights at the last step (no early stopping)."""
        t0 = time.time()
        S, P, Sv, keys, classes, sb, vb, log = self.S, self.P, self.Sv, self.keys, self.classes, self.sb, self.vb, self.log
        torch.manual_seed(seed)
        S.g.manual_seed(seed + 17)
        P.g.manual_seed(seed + 29)
        Sv.g.manual_seed(seed + 31)
        F = len(classes)
        nb = bs // 2
        ns = (bs - nb) // F
        vs = [build(self.pre, Sv.make(c, nval), keys=keys) for c in classes]
        g = torch.Generator().manual_seed(seed + 41)
        opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=wd, betas=(0.9, 0.99))
        warm = max(1, steps // 20)
        sched = torch.optim.lr_scheduler.LambdaLR(
            opt, lambda s: min((s + 1) / warm, 1.0) * 0.5 * (1 + math.cos(math.pi * min(s / steps, 1.0))) + 1e-3)
        y = torch.cat([torch.zeros(nb, dtype=torch.long)] + [torch.full((ns,), i + 1) for i in range(F)])
        wq = torch.full((ns * F,), 0.5 / (ns * F))
        avg, hist, tl, nl, step = None, [], 0.0, 0, 0
        per_round = math.ceil(steps / rounds)
        every = max(1, steps // evals)
        for r in range(rounds):
            sq = build(self.pre, torch.cat([S.make(c, pool) for c in classes]), keys=keys)
            if r == 0:
                # standardisation constants from an equal mixture of background and synthetic events
                i, _ = P.draw(60_000)
                j = torch.randint(0, len(sq), (60_000,), generator=g)
                fa, ea = cat_batches(sb.batch(i), sq.batch(j))
                for k in keys:
                    net.norm[k].fit(fa[k][0])
                net.nete.fit(ea)
                avg = {k: v.detach().clone() for k, v in net.state_dict().items()}
            perm = [torch.randperm(pool, generator=g) for _ in range(F)]
            p0 = 0
            for _ in range(min(per_round, steps - step)):
                if p0 + ns > pool:
                    perm = [torch.randperm(pool, generator=g) for _ in range(F)]
                    p0 = 0
                jq = torch.cat([perm[c][p0:p0 + ns] + c * pool for c in range(F)])
                p0 += ns
                ib, wb = P.draw(nb)
                out = net.sparse(cat_batches(sb.batch(ib), sq.batch(jq)))
                l = (TF.cross_entropy(out, y, reduction="none") * torch.cat([wb * (0.5 / nb), wq])).sum()
                opt.zero_grad(set_to_none=True)
                l.backward()
                torch.nn.utils.clip_grad_norm_(net.parameters(), clip)
                opt.step()
                sched.step()
                step += 1
                tl += float(l.detach())
                nl += 1
                d = min(ema, step / (step + 9))
                with torch.no_grad():
                    for k, v in net.state_dict().items():
                        if v.dtype.is_floating_point:
                            avg[k].lerp_(v, 1 - d)
                if step % every == 0 or step == steps:
                    cur = {k: v.clone() for k, v in net.state_dict().items()}
                    net.load_state_dict(avg)
                    vl = 0.5 * ce(net, vb, 0) + sum(0.5 / F * ce(net, v, i + 1) for i, v in enumerate(vs))
                    net.load_state_dict(cur)
                    hist.append((step, tl / nl, vl))
                    log(f"  step {step} train {tl / nl:.5f} val(ema) {vl:.5f} ({time.time() - t0:.0f}s)")
                    tl, nl = 0.0, 0
            del sq
        net.load_state_dict(avg)
        return hist


def fit(net, xfit, xva, classes, steps, strat=0.5, log=print, **kw):
    """One network from raw events (development runs)."""
    return Trainer(net.pre, net.keys, xfit, xva, classes, strat, log).fit(net, steps, **kw)


@torch.no_grad()
def store_logits(net, st, bs=65536):
    n = len(st)
    return torch.cat([net.sparse(st.batch(torch.arange(i, min(i + bs, n)))) for i in range(0, n, bs)])


def ce(net, st, label):
    l = store_logits(net, st)
    return float(TF.cross_entropy(l.double(), torch.full((len(l),), label)))


def to_ratio(l):
    """logits -> log r_f(x) = log q_f(x)/p(x), [N, F] float64 (prior 1/2 for background, 1/(2F) per class)."""
    l = l.double()
    return (l[:, 1:] - l[:, :1] + math.log(l.shape[1] - 1)).numpy()


@torch.no_grad()
def logratios(net, x, bs=16384):
    import numpy as np
    out = []
    for i in range(0, len(x), 524_288):
        xb = torch.from_numpy(np.array(x[i:i + 524_288]))
        out.append(to_ratio(store_logits(net, build(net.pre, xb, bs, keys=net.keys))))
    return np.concatenate(out)
