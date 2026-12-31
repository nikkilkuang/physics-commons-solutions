"""Small student network for the track budget10k (at most 10,000 stored numbers): regression of the ensemble's score.

The student sees the same inputs (nets.Pre) and the same kind of events (background of FIT, generic synthetic classes made from FIT);
its target is the score of the trained ensemble instead of a class label, which removes the label noise. Errors are measured
after a soft threshold, g(s) = softplus(s - c), so the capacity is spent on the part of the score that decides at 1e-5."""
import math
import time

import torch
import torch.nn.functional as TF

from store import build, cat_batches


@torch.no_grad()
def teacher_logratios(members, st, bs=32768):
    """Mean over the ensemble of logit_f - logit_0, [N, F] float32, for all events of a Store."""
    out = []
    for i in range(0, len(st), bs):
        b = st.batch(torch.arange(i, min(i + bs, len(st))))
        l = 0.0
        for m in members:
            o = m.sparse(b)
            l = l + (o[:, 1:] - o[:, :1]) / len(members)
        out.append(l)
    return torch.cat(out)


class ImportanceSampler:
    """Draws background events with probability ~ exp(power * score), limited to a range, so that the tail is learned."""

    def __init__(self, s, seed, power=0.5, lo=0.0, hi=10.0):
        w = torch.exp(power * torch.clamp(s.double(), lo, hi))
        self.c = torch.cumsum(w, 0)
        self.g = torch.Generator().manual_seed(seed)

    def draw(self, k):
        u = torch.rand(k, generator=self.g, dtype=torch.double) * self.c[-1]
        return torch.searchsorted(self.c, u).clamp(max=len(self.c) - 1)


def fit_student(net, T, members, combine, classes, steps=8000, bs=8192, lr=5e-3, wd=1e-5, seed=1000, rounds=4, pool=200_000,
                ema=0.999, evals=8, q_soft=1e-3, log=print, lb=None):
    """net: network with one output. T: trainlib.Trainer (background features, pools). combine: composite of the class ratios.
    classes: the classes that enter the target and the synthetic events (all of T.classes, or fewer for leave-one-group-out).
    lb: teacher_logratios(members, T.sb) if already computed. Returns the history."""
    t0 = time.time()
    torch.manual_seed(seed)
    T.S.g.manual_seed(seed + 17)
    g = torch.Generator().manual_seed(seed + 41)
    sb = T.sb
    cols = [T.classes.index(f) for f in classes]
    tb = combine((teacher_logratios(members, sb) if lb is None else lb)[:, cols])
    top = torch.sort(tb, descending=True).values
    c = float(top[int(q_soft * len(tb))])
    log(f"  teacher scores ready ({time.time() - t0:.0f}s): 1e-3 / 1e-4 / 1e-5 quantiles "
        + " ".join(f"{float(top[int(q * len(tb))]):.2f}" for q in (1e-3, 1e-4, 1e-5)))
    B = ImportanceSampler(tb - c, seed + 29, lo=-6.0, hi=6.0)
    nb, F = bs // 2, len(classes)
    ns = (bs - nb) // F
    soft = lambda s: TF.softplus(s - c)
    opt = torch.optim.AdamW(net.parameters(), lr=lr, weight_decay=wd, betas=(0.9, 0.99))
    warm = max(1, steps // 20)
    sched = torch.optim.lr_scheduler.LambdaLR(
        opt, lambda s: min((s + 1) / warm, 1.0) * 0.5 * (1 + math.cos(math.pi * min(s / steps, 1.0))) + 1e-3)
    step, avg, hist, tl, nl = 0, None, [], 0.0, 0
    per_round, every = math.ceil(steps / rounds), max(1, steps // evals)
    for r in range(rounds):
        sq = build(T.pre, torch.cat([T.S.make(f, pool) for f in classes]), keys=T.keys)
        tq = combine(teacher_logratios(members, sq)[:, cols])
        if r == 0:
            i, j = B.draw(60_000), torch.randint(0, len(sq), (60_000,), generator=g)
            fa, ea = cat_batches(sb.batch(i), sq.batch(j))
            for k in net.keys:
                net.norm[k].fit(fa[k][0])
            net.nete.fit(ea)
            with torch.no_grad():
                net.rho[-1].bias.fill_(c)
            avg = {k: v.detach().clone() for k, v in net.state_dict().items()}
        perm = [torch.randperm(pool, generator=g) for _ in range(F)]
        p0 = 0
        for _ in range(min(per_round, steps - step)):
            if p0 + ns > pool:
                perm = [torch.randperm(pool, generator=g) for _ in range(F)]
                p0 = 0
            jq = torch.cat([perm[f][p0:p0 + ns] + f * pool for f in range(F)])
            p0 += ns
            ib = B.draw(nb)
            z = net.sparse(cat_batches(sb.batch(ib), sq.batch(jq)))[:, 0]
            l = TF.smooth_l1_loss(soft(z), soft(torch.cat([tb[ib], tq[jq]])), beta=0.5)
            opt.zero_grad(set_to_none=True)
            l.backward()
            torch.nn.utils.clip_grad_norm_(net.parameters(), 1.0)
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
                hist.append((step, tl / nl))
                log(f"  step {step} distillation loss {tl / nl:.5f} ({time.time() - t0:.0f}s)")
                tl, nl = 0.0, 0
        del sq
    net.load_state_dict(avg)
    return hist
