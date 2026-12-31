"""Generic synthetic anomalies: perturbed or mixed background events (plan.md section 3).

No process, mass, decay chain or signal efficiency enters. Everything is drawn from background events and is
democratic over the four object kinds of the data set (electron, muon, jet, missing momentum).
"""
import math

import torch

from data import ETA_MAX, LEPTON_FILTER, PT_MIN, SLOT_KIND, clean, pack, wrap

GROUPS = {"ADD": ["A1", "A2", "A3"], "OVERLAY": ["O2", "O3"], "SWAP": ["S"], "SCRAMBLE": ["K"]}
FAMILIES = [f for g in GROUPS.values() for f in g]
STRESS = ["E", "N"]
_LN2 = math.log(2.0)


class Synth:
    def __init__(self, x, seed):
        """x: float32 [N,57] background events (raw). Pools are built from the cleaned events."""
        self.g = torch.Generator().manual_seed(seed)
        x = torch.cat([clean(x[i:i + 500_000]) for i in range(0, len(x), 500_000)])
        self.x = x
        pt, eta = x[:, 3::3], x[:, 4::3]
        lead = pt[:, :8].argmax(1)
        self.extra, self.eta_pool = [], []
        for k, (a, b) in enumerate(((0, 4), (4, 8), (8, 18))):
            on = pt[:, a:b] > 0
            self.eta_pool.append(eta[:, a:b][on])
            if k < 2:  # extra leptons: all but the leading lepton of the event (which carries the filter bias)
                on = on & (torch.arange(a, b)[None] != lead[:, None])
            self.extra.append(torch.stack([pt[:, a:b][on], eta[:, a:b][on]], 1))
        self.met = x[:, 0].clone()

    # -- helpers -------------------------------------------------------------------------------------------------
    def _u(self, *shape):
        return torch.rand(*shape, generator=self.g)

    def _i(self, n, *shape):
        return torch.randint(0, n, shape, generator=self.g)

    def _scale(self, pt, kind):
        """pT times a log-uniform factor in [1/2, 2]; if that falls below the threshold of the kind, divide instead."""
        f = torch.exp((2 * self._u(*pt.shape) - 1) * _LN2)
        thr = torch.zeros(pt.shape)
        for k in range(3):
            thr = torch.where(kind == k + 1, torch.tensor(PT_MIN[k]), thr)
        p = pt * f
        return torch.where(p >= thr, p, pt / f)

    def base(self, n):
        e = self.x[self._i(len(self.x), n)]
        kind = torch.where(e[:, 3::3] > 0, SLOT_KIND.expand(n, 18), torch.zeros((), dtype=torch.long))
        return e[:, 0].clone(), e[:, 2].clone(), e[:, 3::3].clone(), e[:, 4::3].clone(), e[:, 5::3].clone(), kind

    @staticmethod
    def _addmet(met, mphi, p, phi):
        px, py = met * torch.cos(mphi) + p * torch.cos(phi), met * torch.sin(mphi) + p * torch.sin(phi)
        return torch.sqrt(px * px + py * py), torch.atan2(py, px)

    # -- families ------------------------------------------------------------------------------------------------
    def add(self, n, k, kinds=4):
        met, mphi, pt, eta, phi, kind = self.base(n)
        ek = self._i(kinds, n, k) + 1 if kinds == 4 else torch.full((n, k), 4)   # 1 e, 2 mu, 3 jet, 4 invisible
        ep, ee = torch.zeros(n, k), torch.zeros(n, k)
        for t in range(3):
            pool = self.extra[t]
            d = pool[self._i(len(pool), n, k)]
            on = ek == t + 1
            ep = torch.where(on, d[..., 0], ep)
            ee = torch.where(on, d[..., 1], ee)
        inv = ek == 4
        ep = torch.where(inv, self.met[self._i(len(self.met), n, k)], ep)
        ep = self._scale(ep, ek)
        ef = (2 * self._u(n, k) - 1) * math.pi
        balance = (self._u(n, 1) < 0.5).float()          # half of the events: MET also balances the added visible pT
        c = torch.where(inv, torch.ones(()), -balance)
        px = met * torch.cos(mphi) + (c * ep * torch.cos(ef)).sum(1)
        py = met * torch.sin(mphi) + (c * ep * torch.sin(ef)).sum(1)
        met, mphi = torch.sqrt(px * px + py * py), torch.atan2(py, px)
        ek = torch.where(inv, 0, ek)
        return pack(met, mphi, torch.cat([pt, ep], 1), torch.cat([eta, ee], 1), torch.cat([phi, ef], 1),
                    torch.cat([kind, ek], 1))

    def overlay(self, n, m):
        px, py, ps, es, fs, ks = 0.0, 0.0, [], [], [], []
        for _ in range(m):
            met, mphi, pt, eta, phi, kind = self.base(n)
            a = (2 * self._u(n) - 1) * math.pi
            s = torch.where(self._u(n) < 0.5, -1.0, 1.0)
            px = px + met * torch.cos(mphi + a)
            py = py + met * torch.sin(mphi + a)
            ps.append(pt); es.append(eta * s[:, None]); fs.append(wrap(phi + a[:, None])); ks.append(kind)
        return pack(torch.sqrt(px * px + py * py), torch.atan2(py, px), torch.cat(ps, 1), torch.cat(es, 1),
                    torch.cat(fs, 1), torch.cat(ks, 1))

    def swap(self, n):
        met, mphi, pt, eta, phi, kind = self.base(n)
        new = torch.where((self._u(n, 18) < 0.5) & (kind > 0), self._i(3, n, 18) + 1, kind)
        ok = torch.zeros(n, 18, dtype=torch.bool)
        for k in range(3):
            ok |= (new == k + 1) & (pt >= PT_MIN[k]) & (eta.abs() <= ETA_MAX[k])
        return pack(met, mphi, pt, eta, phi, torch.where(ok, new, kind))

    def scramble(self, n):
        met, mphi, pt, eta, phi, kind = self.base(n)
        for k in range(3):
            pool = self.eta_pool[k]
            eta = torch.where(kind == k + 1, pool[self._i(len(pool), n, 18)], eta)
        phi = (2 * self._u(n, 18) - 1) * math.pi
        pt = self._scale(pt, kind)
        met = self._scale(met, torch.zeros(n, dtype=torch.long))
        return pack(met, (2 * self._u(n) - 1) * math.pi, pt, eta, phi, kind)

    def scale_all(self, n, f=3.0):
        met, mphi, pt, eta, phi, kind = self.base(n)
        return pack(met * f, mphi, pt * f, eta, phi, kind)

    def uniform(self, n):
        """Structureless noise for density estimation (family B): flat multiplicities, flat ln pT in [threshold, 500],
        flat eta in acceptance, flat phi, flat ln MET in [1, 500]."""
        nk = [self._i(m + 1, n) for m in (4, 4, 10)]
        kind = torch.where(torch.arange(4)[None] < nk[0][:, None], 1, 0), \
            torch.where(torch.arange(4)[None] < nk[1][:, None], 2, 0), torch.where(torch.arange(10)[None] < nk[2][:, None], 3, 0)
        kind = torch.cat(kind, 1)
        lo = torch.tensor([PT_MIN[0]] * 4 + [PT_MIN[1]] * 4 + [PT_MIN[2]] * 10)
        em = torch.tensor([ETA_MAX[0]] * 4 + [ETA_MAX[1]] * 4 + [ETA_MAX[2]] * 10)
        pt = lo * torch.exp(self._u(n, 18) * torch.log(500.0 / lo))
        return pack(torch.exp(self._u(n) * math.log(500.0)), (2 * self._u(n) - 1) * math.pi, pt,
                    (2 * self._u(n, 18) - 1) * em, (2 * self._u(n, 18) - 1) * math.pi, kind)

    def _filtered(self, fn, n):
        out, have = [], 0
        while have < n:
            e = fn(max(int((n - have) * 1.5), 256))
            e = e[e[:, 3:27:3].max(1).values >= LEPTON_FILTER]
            out.append(e)
            have += len(e)
        return torch.cat(out)[:n]

    def make(self, fam, n):
        """n events of one family, float32 [n,57] in the data set's format."""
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
        if fam == "E":
            return self.scale_all(n)
        if fam == "N":
            return self.add(n, 1, kinds=1)
        raise ValueError(fam)
