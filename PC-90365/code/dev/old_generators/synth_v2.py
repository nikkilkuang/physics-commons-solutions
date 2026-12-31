"""Generic synthetic anomalies, version 2: perturbed or mixed background events (plan.md sections 3 and 8).

No process, mass, decay chain or signal efficiency enters. Everything is drawn from background events and is democratic
over the visible object kinds of the data set (electron, muon, jet). Every synthetic event respects what any physical event
respects, so that the classifier cannot win with impossible events:
  - transverse balance: MET is recomputed as -(vector sum of visible objects) - (soft term of the base event);
  - no two jets closer than dR = 0.4;
  - the data set's own rules (a lepton above 23 GeV, thresholds, acceptance, capacity, pT order).
"""
import math

import torch

from data import ETA_MAX, LEPTON_FILTER, PT_MIN, SLOT_KIND, clean, pack, wrap

GROUPS = {"ADD": ["A1", "A2", "A3"], "OVERLAY": ["O2", "O3"], "SWAP": ["S"], "SCRAMBLE": ["K"]}
FAMILIES = [f for g in GROUPS.values() for f in g]
STRESS = ["E", "N"]
_LN2 = math.log(2.0)


def visible_sum(x):
    """Vector sum of jets and of the leptons that are not inside a harder jet (dR < 0.4). x: [B,57] -> (Vx, Vy)."""
    pt, eta, phi = x[:, 3::3], x[:, 4::3], x[:, 5::3]
    de = eta[:, :8, None] - eta[:, None, 8:]
    dp = wrap(phi[:, :8, None] - phi[:, None, 8:])
    inside = (((de * de + dp * dp) < 0.16) & (pt[:, None, 8:] > pt[:, :8, None])).any(2)
    w = torch.cat([pt[:, :8] * ~inside, pt[:, 8:]], 1)
    return (w * torch.cos(phi)).sum(1), (w * torch.sin(phi)).sum(1)


def merge_jets(x):
    """Drops a jet that lies within dR < 0.4 of a harder one (such pairs do not exist in the data set)."""
    pt, eta, phi = x[:, 27::3], x[:, 28::3], x[:, 29::3]
    de = eta[:, :, None] - eta[:, None, :]
    dp = wrap(phi[:, :, None] - phi[:, None, :])
    later = torch.ones(10, 10).tril(-1).bool()                       # j (column) is harder than i (row)
    bad = (((de * de + dp * dp) < 0.16) & later & (pt[:, None, :] > 0)).any(2) & (pt > 0)
    if not bad.any():
        return x
    kind = SLOT_KIND.expand(len(x), 18).clone()
    kind[x[:, 3::3] <= 0] = 0
    kind[:, 8:][bad] = 0
    return pack(x[:, 0], x[:, 2], x[:, 3::3], x[:, 4::3], x[:, 5::3], kind)


class Synth:
    def __init__(self, x, seed):
        """x: float32 [N,57] background events (raw). Pools are built from the cleaned events."""
        self.g = torch.Generator().manual_seed(seed)
        self.src = None
        x = torch.cat([clean(x[i:i + 500_000]) for i in range(0, len(x), 500_000)])
        self.x = x
        v = [visible_sum(x[i:i + 500_000]) for i in range(0, len(x), 500_000)]
        vx, vy = torch.cat([a for a, _ in v]), torch.cat([b for _, b in v])
        self.vis = torch.stack([vx, vy], 1)
        self.soft = torch.stack([-(x[:, 0] * torch.cos(x[:, 2]) + vx), -(x[:, 0] * torch.sin(x[:, 2]) + vy)], 1)
        pt, eta = x[:, 3::3], x[:, 4::3]
        lead = pt[:, :8].argmax(1)
        self.extra, self.eta_pool = [], []
        for k, (a, b) in enumerate(((0, 4), (4, 8), (8, 18))):
            on = pt[:, a:b] > 0
            self.eta_pool.append(eta[:, a:b][on])
            if k < 2:  # extra leptons: all but the leading lepton of the event (which carries the filter bias)
                on = on & (torch.arange(a, b)[None] != lead[:, None])
            self.extra.append(torch.stack([pt[:, a:b][on], eta[:, a:b][on]], 1))

    # -- helpers -------------------------------------------------------------------------------------------------
    def _u(self, *shape):
        return torch.rand(*shape, generator=self.g)

    def _i(self, n, *shape):
        return torch.randint(0, n, shape, generator=self.g)

    def _scale(self, pt, kind, lo=0.5, hi=2.0):
        """pT times a log-uniform factor in [lo, hi]; if that falls below the threshold of the kind, divide instead."""
        f = lo * torch.exp(self._u(*pt.shape) * math.log(hi / lo))
        thr = torch.zeros(pt.shape)
        for k in range(3):
            thr = torch.where(kind == k + 1, torch.tensor(PT_MIN[k]), thr)
        p = pt * f
        return torch.where(p >= thr, p, pt / f)

    def base(self, n):
        if self.src is not None:                       # chained edits: take the prepared events instead of SM events
            e, self.src = self.src[:n], self.src[n:]
            e = clean(e)
            vx, vy = visible_sum(e)
            soft = torch.stack([-(e[:, 0] * torch.cos(e[:, 2]) + vx), -(e[:, 0] * torch.sin(e[:, 2]) + vy)], 1)
        else:
            i = self._i(len(self.x), n)
            e, soft = self.x[i], self.soft[i]
        kind = torch.where(e[:, 3::3] > 0, SLOT_KIND.expand(n, 18), torch.zeros((), dtype=torch.long))
        return soft, e[:, 3::3].clone(), e[:, 4::3].clone(), e[:, 5::3].clone(), kind

    @staticmethod
    def finish(soft, pt, eta, phi, kind):
        """Packs the object list, removes overlapping jets and recomputes MET from transverse balance."""
        n = len(pt)
        x = merge_jets(pack(torch.ones(n), torch.zeros(n), pt, eta, phi, kind))
        vx, vy = visible_sum(x)
        mx, my = -(vx + soft[:, 0]), -(vy + soft[:, 1])
        x[:, 0], x[:, 2] = torch.sqrt(mx * mx + my * my), torch.atan2(my, mx)
        return x

    # -- families ------------------------------------------------------------------------------------------------
    def add(self, n, k, kinds=(1, 2, 3), closed=0.5, scale=(0.5, 2.0), trials=8):
        """SM event + k extra visible objects. Half of the events: independent azimuths (the recoil is invisible, i.e. goes
        to MET); other half: of `trials` random azimuth sets the one with the smallest vector sum (closed system)."""
        soft, pt, eta, phi, kind = self.base(n)
        ek = torch.tensor(kinds)[self._i(len(kinds), n, k)]
        ep, ee = torch.zeros(n, k), torch.zeros(n, k)
        for t in range(3):
            pool = self.extra[t]
            d = pool[self._i(len(pool), n, k)]
            ep, ee = torch.where(ek == t + 1, d[..., 0], ep), torch.where(ek == t + 1, d[..., 1], ee)
        ep = self._scale(ep, ek, *scale)
        f = (2 * self._u(n, trials, k) - 1) * math.pi
        s = (ep[:, None] * torch.cos(f)).sum(2) ** 2 + (ep[:, None] * torch.sin(f)).sum(2) ** 2
        best = torch.where(self._u(n) < closed, s.argmin(1), 0)
        ef = f[torch.arange(n), best]
        return self.finish(soft, torch.cat([pt, ep], 1), torch.cat([eta, ee], 1), torch.cat([phi, ef], 1),
                           torch.cat([kind, ek], 1))

    def overlay(self, n, m):
        """m SM events merged, each rotated in phi and reflected in eta at random; one soft term."""
        ps, es, fs, ks, soft = [], [], [], [], None
        for j in range(m):
            sf, pt, eta, phi, kind = self.base(n)
            a = (2 * self._u(n) - 1) * math.pi
            r = torch.where(self._u(n) < 0.5, -1.0, 1.0)
            if j == 0:
                soft = torch.stack([sf[:, 0] * torch.cos(a) - sf[:, 1] * torch.sin(a),
                                    sf[:, 0] * torch.sin(a) + sf[:, 1] * torch.cos(a)], 1)
            ps.append(pt)
            es.append(eta * r[:, None])
            fs.append(wrap(phi + a[:, None]))
            ks.append(kind)
        return self.finish(soft, torch.cat(ps, 1), torch.cat(es, 1), torch.cat(fs, 1), torch.cat(ks, 1))

    def swap(self, n):
        """Every visible object has its kind re-drawn with probability 1/2; kinematics unchanged."""
        soft, pt, eta, phi, kind = self.base(n)
        new = torch.where((self._u(n, 18) < 0.5) & (kind > 0), self._i(3, n, 18) + 1, kind)
        ok = torch.zeros(n, 18, dtype=torch.bool)
        for k in range(3):
            ok |= (new == k + 1) & (pt >= PT_MIN[k]) & (eta.abs() <= ETA_MAX[k])
        return self.finish(soft, pt, eta, phi, torch.where(ok, new, kind))

    def scramble(self, n):
        """Kinds and multiplicities of an SM event; all directions re-drawn, each pT times log-uniform [1/2, 2]."""
        soft, pt, eta, phi, kind = self.base(n)
        for k in range(3):
            pool = self.eta_pool[k]
            eta = torch.where(kind == k + 1, pool[self._i(len(pool), n, 18)], eta)
        return self.finish(soft, self._scale(pt, kind), eta, (2 * self._u(n, 18) - 1) * math.pi, kind)

    def scale_all(self, n, f=3.0):
        soft, pt, eta, phi, kind = self.base(n)
        return self.finish(soft, pt * f, eta, phi, kind)

    def uniform(self, n):
        """Structureless noise for density estimation (family B): flat multiplicities, flat ln pT in [threshold, 500],
        flat eta in acceptance, flat phi, flat ln MET in [1, 500]."""
        nk = [self._i(m + 1, n) for m in (4, 4, 10)]
        kind = torch.cat([torch.where(torch.arange(m)[None] < c[:, None], j + 1, 0)
                          for j, (m, c) in enumerate(zip((4, 4, 10), nk))], 1)
        lo = torch.tensor([PT_MIN[0]] * 4 + [PT_MIN[1]] * 4 + [PT_MIN[2]] * 10)
        em = torch.tensor([ETA_MAX[0]] * 4 + [ETA_MAX[1]] * 4 + [ETA_MAX[2]] * 10)
        pt = lo * torch.exp(self._u(n, 18) * torch.log(500.0 / lo))
        return pack(torch.exp(self._u(n) * math.log(500.0)), (2 * self._u(n) - 1) * math.pi, pt,
                    (2 * self._u(n, 18) - 1) * em, (2 * self._u(n, 18) - 1) * math.pi, kind)

    def uniform_balanced(self, n):
        """As `uniform`, but transverse balance is respected: the soft term is that of an SM event, MET follows."""
        x = self.uniform(n)
        i = self._i(len(self.x), n)
        kind = torch.where(x[:, 3::3] > 0, SLOT_KIND.expand(n, 18), torch.zeros((), dtype=torch.long))
        return self.finish(self.soft[i], x[:, 3::3], x[:, 4::3], x[:, 5::3], kind)

    def _filtered(self, fn, n):
        out, have = [], 0
        while have < n:
            e = fn(max(int((n - have) * 1.5), 256))
            e = e[e[:, 3:27:3].max(1).values >= LEPTON_FILTER]
            out.append(e)
            have += len(e)
        return torch.cat(out)[:n]

    def make(self, fam, n):
        """n events of one family, float32 [n,57] in the data set's format. "X>Y": family Y applied to events of family X."""
        if ">" in fam:
            a, b = fam.split(">")
            out, have = [], 0
            while have < n:
                m = int((n - have) * 1.3) + 256
                self.src = self.make(a, m)
                e = {"A": lambda: self.add(m, int(b[1:])), "S": lambda: self.swap(m), "K": lambda: self.scramble(m)}[b[0]]()
                self.src = None
                e = e[e[:, 3:27:3].max(1).values >= LEPTON_FILTER]
                out.append(e)
                have += len(e)
            return torch.cat(out)[:n]
        if fam[0] == "A":
            return self.add(n, int(fam[1:]))
        if fam[0] == "O":
            return self.overlay(n, int(fam[1:]))
        if fam == "S":
            return self._filtered(self.swap, n)
        if fam == "K":
            return self._filtered(self.scramble, n)
        if fam == "U":
            return self._filtered(self.uniform, n)
        if fam == "V":
            return self._filtered(self.uniform_balanced, n)
        if fam == "E":
            return self.scale_all(n)
        if fam == "N":                                       # stress test: one hard extra jet recoiling against MET
            return self.add(n, 1, kinds=(3,), closed=0.0, scale=(2.0, 4.0))
        raise ValueError(fam)
