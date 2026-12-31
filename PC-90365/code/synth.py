"""Generic synthetic anomalies, version 7: perturbed or mixed background events (plan.md sections 3 and 8).

No process, mass, decay chain or signal efficiency enters. Everything is drawn from background events and is democratic
over the visible object kinds of the data set (electron, muon, jet). Every synthetic event respects what any reconstructed
event of this data set respects, so that a classifier cannot win with impossible events:
  - transverse balance: MET is recomputed as -(vector sum of visible objects) - (soft term of the base event); the size of
    the soft term follows the total jet pT as in the background;
  - jets are anti-kT, R = 0.4, and are built from all particles including leptons, so no jet lies within dR = 0.4 of an
    object of another origin (leptons inside jets occur only as they occur in SM events; the structureless class V is an
    exception, there only jets keep dR > 0.4 from each other). Two leptons of different origin may be that close (their
    isolation ignores each other: in SM events the density of independent pairs is flat down to small dR); the event then
    contains the jet that is built from both;
  - a lepton that is placed into an event has the hadronic activity of a real prompt lepton around it (jet = lepton + activity),
    drawn from the harder lepton of Z candidates (SM events with 86 < m < 96 GeV; the only use of a mass), where it is found to be
    independent of the lepton pT; in 1-7 % of the cases the jet survives the overlap cleaning;
  - the data set does not store a jet within dR = 0.05 of the last lepton (slot order: electrons, then muons). About a fifth of
    the SM events hide a jet in this way, mostly one that contains a non-prompt lepton. Every SM event is therefore completed with
    the jet it may hide (measured on background, see `complete`) before it is edited, and the rule is applied to the edited event;
  - the data set stores every isolated lepton except the last one also as a jet; the synthetic events do the same, with rate and pT
    excess measured on the background;
  - the data set's own rules (a lepton above 23 GeV, thresholds, acceptance, capacity, pT order).
"""
import math

import torch

from data import ETA_MAX, LEPTON_FILTER, PT_MIN, SLOT_KIND, clean, lepton_jet_mask, pack, wrap

GROUPS = {"ADD": ["A1", "A2", "A3"], "OVERLAY": ["O2", "O3"], "SWAP": ["S"], "SCRAMBLE": ["K"]}
FAMILIES = [f for g in GROUPS.values() for f in g]
STRESS = ["E", "N", "I"]


def class_weights(classes, mode):
    """Weights of the classes in the score, sum 1. "class": all equal; "group": equal for every group (V is a group of its own),
    shared equally within a group."""
    g = [next((k for k, fs in GROUPS.items() if c in fs), c) for c in classes]
    w = [1.0 / (g.count(k) if mode == "group" else 1) for k in g]
    return [v / sum(w) for v in w]


PT_BINS = torch.tensor([12.0, 15.0, 17.0, 20.0, 25.0, 30.0, 40.0, 60.0, 100.0])
ACTIVITY_MAX, ACTIVITY_CORE = 0.45, 0.2        # activity above 0.45 pT within dR = 0.2: not found around prompt leptons
HT_BINS = torch.tensor([1.0, 20.0, 30.0, 45.0, 60.0, 80.0, 100.0, 130.0, 170.0, 230.0, 300.0, 400.0, 600.0])
HIDE2 = 0.05 ** 2                              # a jet closer than this to the last lepton is not stored
# bins of the hidden-jet model: lepton pT; for close leptons distance of their axis from the last one; excess / lepton pT; soft term along; mT
CONE_PT, CONE_AXIS = torch.tensor([12.0, 16.0, 20.0, 23.0, 26.0, 30.0, 35.0, 40.0, 50.0, 70.0]), torch.tensor([0.015, 0.03, 0.05, 0.07])
CONE_EX, CONE_MT = torch.tensor([0.35, 0.6, 1.0, 1.7, 3.0, 6.0]), torch.tensor([20.0, 40.0, 60.0, 80.0])
CONE_SOFT = torch.tensor([-30.0, -20.0, -10.0, -5.0, 0.0, 5.0, 10.0, 15.0, 20.0, 30.0, 45.0, 70.0])


def blocks(fn, *t, bs=500_000):
    """Applies fn to consecutive blocks of the tensors and concatenates the results (keeps memory bounded)."""
    out = [fn(*[a[i:i + bs] for a in t]) for i in range(0, len(t[0]), bs)]
    return tuple(torch.cat(o) for o in zip(*out)) if isinstance(out[0], tuple) else torch.cat(out)


def dr2(e1, f1, e2, f2):
    de, df = e1[:, :, None] - e2[:, None], wrap(f1[:, :, None] - f2[:, None])
    return de * de + df * df


def visible_sum(x):
    """Vector sum of jets and of the leptons that are not inside a harder jet (dR < 0.4). x: [B,57] -> (Vx, Vy)."""
    pt, eta, phi = x[:, 3::3], x[:, 4::3], x[:, 5::3]
    inside = ((dr2(eta[:, :8], phi[:, :8], eta[:, 8:], phi[:, 8:]) < 0.16) & (pt[:, None, 8:] > pt[:, :8, None])).any(2)
    w = torch.cat([pt[:, :8] * ~inside, pt[:, 8:]], 1)
    return (w * torch.cos(phi)).sum(1), (w * torch.sin(phi)).sum(1)


def isolated_not_last(x):
    """Leptons with no (true) jet and no other lepton within dR < 0.4, except the last lepton in slot order. x: cleaned."""
    pt, eta, phi = x[:, 3::3], x[:, 4::3], x[:, 5::3]
    on = pt[:, :8] > 0
    near = ((dr2(eta[:, :8], phi[:, :8], eta, phi) < 0.16) & (pt[:, None] > 0) & ~torch.eye(8, 18, dtype=torch.bool)).any(2)
    last = torch.where(on, torch.arange(8), -1).max(1).values
    return on & ~near & (torch.arange(8)[None] != last[:, None])


def last_lepton(pt):
    """Index of the last lepton in slot order. pt: [B,18]."""
    return torch.where(pt[:, :8] > 0, torch.arange(8), -1).max(1).values


def kinds(pt):
    """Kinds of the 18 visible slots, 0 where empty."""
    return torch.where(pt > 0, SLOT_KIND.expand(len(pt), 18), torch.zeros((), dtype=torch.long))


def storage_rule(x):
    """Drops the jets within dR = 0.05 of the last lepton, as the data set does. x: [B,57]."""
    pt, eta, phi = x[:, 3::3], x[:, 4::3], x[:, 5::3]
    n, last, kind = torch.arange(len(x)), last_lepton(pt), kinds(pt)
    d = (eta[:, 8:] - eta[n, last][:, None]) ** 2 + wrap(phi[:, 8:] - phi[n, last][:, None]) ** 2
    kind[:, 8:][d < HIDE2] = 0
    return pack(x[:, 0], x[:, 2], pt, eta, phi, kind)


def soft_term(x):
    """Soft term of events: -(MET + visible objects), [B,2]."""
    vx, vy = visible_sum(x)
    return torch.stack([-(x[:, 0] * torch.cos(x[:, 2]) + vx), -(x[:, 0] * torch.sin(x[:, 2]) + vy)], 1)


def lepton_cones(x):
    """One row per lepton that is the last one (slot order) of all leptons within dR < 0.4 of it; the last lepton of the event always
    is, so its rows follow the order of the events. x: cleaned events. Returns
    last: is it the last lepton of the event; cell: bin of lepton pT, or for close leptons of the distance of their pT-weighted axis;
    ctx: bin of (cell, soft term along the axis, the rest of the event, mT), as if the nearest jet within 0.4 was not stored, where the
    rest is 0 = no further lepton (only here in bins of mT), 1 = a further lepton at a jet (dR < 0.4), 2 / 3 = further leptons, none at a
    jet, with / without one of the same flavour (Z pairs are in 2); p: summed lepton pT;
    ex: excess of that jet over p; d2: its squared distance (9 without jet); a, c: its position along and across the direction to the axis;
    rot: angle of that direction (single leptons: 0)."""
    pt, eta, phi = x[:, 3::3], x[:, 4::3], x[:, 5::3]
    on, s8 = pt[:, :8] > 0, torch.arange(8)
    mem = (dr2(eta[:, :8], phi[:, :8], eta[:, :8], phi[:, :8]) < 0.16) & on[:, :, None] & on[:, None]
    b, i = torch.where(on & ((mem * s8).max(2).values == s8))
    r, last = torch.arange(len(b)), last_lepton(pt)[b] == i
    w = pt[b, :8] * mem[b, i]
    p = w.sum(1)
    w = w / p[:, None]
    ae, af = (w * (eta[b, :8] - eta[b, i][:, None])).sum(1), (w * wrap(phi[b, :8] - phi[b, i][:, None])).sum(1)
    de, df = eta[b, 8:] - eta[b, i][:, None], wrap(phi[b, 8:] - phi[b, i][:, None])
    d2, j = torch.where(pt[b, 8:] > 0, de * de + df * df, 9.0).min(1)
    y = x[b]
    ex = y[r, 27 + 3 * j] - p
    y[r, 27 + 3 * j] = torch.where(d2 < 0.16, 0.0, y[r, 27 + 3 * j])
    s, f = soft_term(y), phi[b, i] + af
    along = s[:, 0] * torch.cos(f) + s[:, 1] * torch.sin(f)
    mt = torch.sqrt((2 * p * y[:, 0] * (1 - torch.cos(y[:, 2] - f))).clamp(min=0))
    pair = mem[b, i].sum(1) > 1
    cell = torch.where(pair, len(CONE_PT) + 1 + torch.bucketize(torch.sqrt(ae * ae + af * af), CONE_AXIS), torch.bucketize(p, CONE_PT))
    at_jet = ((dr2(eta[:, :8], phi[:, :8], eta[:, 8:], phi[:, 8:]) < 0.16) & (pt[:, None, 8:] > 0)).any(2)
    other = on[b] & ~mem[b, i]
    same = (other & ((s8 < 4)[None] == (i < 4)[:, None])).any(1)
    rest = torch.where(other.any(1), torch.where((other & at_jet[b]).any(1), 1, torch.where(same, 2, 3)), 0)
    ctx = (cell * (len(CONE_SOFT) + 1) + torch.bucketize(along, CONE_SOFT)) * 4 * (len(CONE_MT) + 1)
    ctx = torch.where(pair, ctx, ctx + rest * (len(CONE_MT) + 1) + torch.bucketize(mt, CONE_MT) * (rest == 0))   # (close leptons: too few)
    rot = torch.where(pair, torch.atan2(af, ae), 0.0)
    a, c = de[r, j] * torch.cos(rot) + df[r, j] * torch.sin(rot), df[r, j] * torch.cos(rot) - de[r, j] * torch.sin(rot)
    return last, cell, ctx, p, ex, d2, a, c, rot


def lepton_activity(raw):
    """Activity around prompt leptons, [N,3]: pT excess of the jet that contains the lepton, and position (d eta, d phi) of that
    activity relative to the lepton. From the harder lepton of Z candidates (not the last lepton, so all its jets are stored)."""
    raw = raw[(raw[:, 3:27:3] > 0).sum(1) == 2]
    pt, eta, phi = raw[:, 3::3], raw[:, 4::3], raw[:, 5::3]
    n, on = torch.arange(len(raw)), pt[:, :8] > 0
    a, b = torch.where(on, torch.arange(8), 9).min(1).values, torch.where(on, torch.arange(8), -1).max(1).values
    p, de, df = pt[n, a], eta[n, a] - eta[n, b], wrap(phi[n, a] - phi[n, b])
    m2 = 2 * p * pt[n, b] * (torch.cosh(de) - torch.cos(df))
    ok = ((a < 4) == (b < 4)) & (m2 > 86.0 ** 2) & (m2 < 96.0 ** 2) & (de * de + df * df > 0.64)
    de, df = eta[:, 8:] - eta[n, a][:, None], wrap(phi[:, 8:] - phi[n, a][:, None])
    v, j = torch.where(pt[:, 8:] > 0, de * de + df * df, 9.0).min(1)
    e = (pt[n, 8 + j] - p).clamp(min=0)
    s = torch.where(e > 0.3, (p + e) / e.clamp(min=0.3), 0.0)                  # the jet axis is the pT-weighted mean
    act = torch.stack([e, s * de[n, j], s * df[n, j]], 1)
    return act[ok & (v < 0.16) & ~((e > ACTIVITY_MAX * p) & ((act[:, 1:] ** 2).sum(1) < ACTIVITY_CORE ** 2))]


class Synth:
    def __init__(self, raw, seed, activity=None):
        """raw: float32 [N,57] background events. Pools are built from the events after overlap cleaning. activity: result of
        lepton_activity for another sample (only for validation runs without Z events)."""
        self.g = torch.Generator().manual_seed(seed)
        x = blocks(clean, raw)
        pt, eta = x[:, 3::3], x[:, 4::3]
        lead = pt[:, :8].argmax(1)
        self.extra, self.eta_pool = [], []
        for k, (a, b) in enumerate(((0, 4), (4, 8), (8, 18))):
            on = pt[:, a:b] > 0
            self.eta_pool.append(eta[:, a:b][on])
            if k < 2:  # extra leptons: all but the leading lepton of the event (which carries the filter bias)
                on = on & (torch.arange(a, b)[None] != lead[:, None])
            self.extra.append(torch.stack([pt[:, a:b][on], eta[:, a:b][on]], 1))
        self._fit_lepton_jets(raw[(pt[:, :8] > 0).sum(1) >= 2])
        self.activity = blocks(lepton_activity, raw) if activity is None else activity
        if len(self.activity) < 1000:
            raise ValueError("too few prompt leptons for the activity pool")
        self.x = self.complete(x)
        ht, soft = self.x[:, 27::3].sum(1).contiguous(), blocks(soft_term, self.x)
        self._fit_soft_scale(ht, soft)
        self.soft = soft / self.soft_scale(ht)[:, None]

    def complete(self, x):
        """Adds to cleaned SM events the jet that their last lepton may hide (dR < 0.05, not stored). Their number follows from the stored
        jets at 0.05 < dR < 0.1 (ring) of last leptons times the ratio core / ring of leptons that are not last (all jets stored), in bins of
        lepton pT and excess. Activity around prompt leptons, which is less collimated, also makes ring jets (small excess): their share is
        what exceeds the excess spectrum of leptons inside jets (low mT, or another lepton at a jet), scaled at large excess; for this share
        the ratio is that of the activity pool. The result is used in bins of lepton pT, soft term along the lepton (a hidden jet is missing
        there), mT and the rest of the event (see lepton_cones). Excess: from the ring jets of the same bin; position: from the core jets of
        leptons that are not last."""
        last, cell, ctx, p, ex, d2, a, c, rot = blocks(lepton_cones, x)
        nex, nmt, npt = len(CONE_EX) + 1, len(CONE_MT) + 1, len(CONE_PT) + 1
        ncell = npt + len(CONE_AXIS) + 1
        nctx, count = ncell * (len(CONE_SOFT) + 1) * 4 * nmt, lambda i, n, w=None: torch.bincount(i, w, minlength=n).double()
        kx, core, ring = cell * nex + torch.bucketize(ex / p, CONE_EX), d2 < HIDE2, (d2 >= HIDE2) & (d2 < 0.01)
        nc, nr = count(kx[core & ~last], ncell * nex), count(kx[ring & ~last], ncell * nex)
        ratio = torch.where(nc > 0, (nc + 0.5) / (nr + 0.5), 0.0)
        core, ring, free = torch.where(core & ~last)[0], torch.where(ring & last)[0], torch.where(last & (d2 > 0.16))[0]
        core, ring = core[torch.argsort(kx[core], stable=True)], ring[torch.argsort(ctx[ring], stable=True)]
        rate = torch.zeros(2, ncell * nex, dtype=torch.double)                # activity jets of prompt leptons: core, ring
        for k in range(npt):
            m = p[free][cell[free] == k]
            if len(m):
                m = m[self._i(len(m), 200_000)]
                e, u, v = self._activity(m)
                q, r2 = (e > 0.2 * m) & (m + e > PT_MIN[2]), u * u + v * v
                for j, g in enumerate((r2 < HIDE2, (r2 >= HIDE2) & (r2 < 0.01))):
                    rate[j] += count(k * nex + torch.bucketize((e / m)[q & g], CONE_EX), ncell * nex)
        g = 4 * nmt                                                           # (rest of the event, mT)
        n = count(kx[ring] * g + ctx[ring] % g, ncell * nex * g).view(ncell, nex, g)
        inside = n[:, :, 0] + n[:, :, nmt:2 * nmt].sum(2)                     # ring jets of leptons that are inside jets
        scale = n[:, 3:5].sum(1) / inside[:, 3:5].sum(1, keepdim=True).clamp(min=1)                                    # 1 < ex / p < 3
        prompt = (1 - scale[:, None] * inside[:, :, None] / n.clamp(min=1)).clamp(0, 1)
        prompt[:, :, 0] = prompt[:, :, nmt:2 * nmt] = 0                       # none in the reference itself
        prompt = prompt.reshape(-1)[kx[ring] * g + ctx[ring] % g]
        w = prompt * (rate[0] / rate[1].clamp(min=1))[kx[ring]] + (1 - prompt) * ratio[kx[ring]]
        want = count(ctx[ring], nctx, w)
        self.hidden_share = want / count(ctx[free], nctx).clamp(min=1)
        ev = torch.where(last)[0]
        ev = torch.searchsorted(ev, free)                                     # one row per event has `last`: position = event
        q = (self._u(len(ev)) < self.hidden_share[ctx[free]]) & (x[ev, 54] == 0)
        ev, t = ev[q], free[q]
        n, k = len(ev), ctx[t]
        i = torch.searchsorted(torch.cumsum(w, 0), (torch.cumsum(want, 0) - want)[k] + self._u(n).double() * want[k], right=True)
        i = ring[i.clamp(max=len(ring) - 1)]
        pj = p[t] + torch.maximum(ex[i], 0.201 * p[t])                        # (a jet below 1.2 p is a copy of the lepton)
        j = core[((torch.cumsum(nc, 0) - nc)[kx[i]] + torch.floor(self._u(n).double() * nc[kx[i]])).long().clamp(max=len(core) - 1)]
        f = torch.where(cell[t] >= npt, rot[t], 2 * math.pi * self._u(n))
        l = last_lepton(x[ev, 3::3])
        de, df = a[j] * torch.cos(f) - c[j] * torch.sin(f), a[j] * torch.sin(f) + c[j] * torch.cos(f)
        jet = torch.stack([pj, x[ev, 4 + 3 * l] + de, wrap(x[ev, 5 + 3 * l] + df)], 1)
        q = pj > PT_MIN[2]
        ev, jet = ev[q], jet[q]
        o = torch.cat([x[ev, 3:], jet], 1)
        x[ev] = pack(x[ev, 0], x[ev, 2], o[:, 0::3], o[:, 1::3], o[:, 2::3], torch.cat([kinds(x[ev, 3::3]), torch.full((len(ev), 1), 3)], 1))
        self.completed = ev
        return x

    def _fit_soft_scale(self, ht, soft):
        """Median size of the soft term in bins of the total jet pT (more jets: more radiation below threshold, resolution)."""
        b, a = torch.bucketize(ht, HT_BINS), torch.sqrt((soft * soft).sum(1))
        xs, ys = [], []
        for k in range(len(HT_BINS) + 1):
            q = b == k
            if int(q.sum()) >= 100:
                xs.append(ht[q].median())
                ys.append(a[q].median())
        self.ss_x, self.ss_y = torch.stack(xs), torch.stack(ys)

    def soft_scale(self, ht):
        """Linear interpolation of the medians, constant outside."""
        x, y = self.ss_x, self.ss_y
        h = torch.clamp(ht, x[0], x[-1]).contiguous()
        i = torch.clamp(torch.searchsorted(x, h), 1, len(x) - 1)
        return y[i - 1] + (y[i] - y[i - 1]) * (h - x[i - 1]) / (x[i] - x[i - 1])

    def _fit_lepton_jets(self, raw):
        """Rate (kind, pT bin) and pT excess of the jets that are copies of isolated leptons, from background events."""
        iso = blocks(lambda r: isolated_not_last(clean(r)), raw)
        def has(r):
            pt, eta, phi = r[:, 3::3], r[:, 4::3], r[:, 5::3]
            m = lepton_jet_mask(pt, eta, phi)
            d = dr2(eta[:, :8], phi[:, :8], eta[:, 8:], phi[:, 8:])
            d = torch.where(m[:, None] & (pt[:, :8, None] > 0) & (d < 0.01), d, 9.0)
            v, j = d.min(2)
            return v < 1.0, torch.gather(pt[:, 8:], 1, j) - pt[:, :8]
        h, dpt = blocks(has, raw)
        lp = raw[:, 3:27:3]
        b = torch.bucketize(lp.contiguous(), PT_BINS)
        self.lj_rate = torch.zeros(2, len(PT_BINS) + 1)
        for k in range(2):
            q = iso.clone()
            q[:, 4 * (1 - k):4 * (2 - k)] = False                       # keep only the leptons of kind k
            n = torch.bincount(b[q], minlength=len(PT_BINS) + 1).float()
            self.lj_rate[k] = torch.bincount(b[q & h], minlength=len(PT_BINS) + 1).float() / n.clamp(min=1)
        d, k = dpt[iso & h].clamp(min=0), b[iso & h]
        self.lj_dpt = d[torch.argsort(k, stable=True)]                    # pT excess, sorted by the pT bin of the lepton
        self.lj_n = torch.bincount(k, minlength=len(PT_BINS) + 1)
        self.lj_start = torch.cumsum(self.lj_n, 0) - self.lj_n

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

    def _activity(self, pt):
        """Activity of a random prompt lepton for leptons with transverse momenta pt [N]: pT excess of the jet over the lepton and
        offset of the jet axis from the lepton in eta and phi."""
        out, todo = torch.zeros(len(pt), 3), torch.ones(len(pt), dtype=torch.bool)
        for _ in range(4):
            a = self.activity[self._i(len(self.activity), len(pt))]
            ok = todo & ((a[:, 0] <= ACTIVITY_MAX * pt) | ((a[:, 1:] ** 2).sum(1) >= ACTIVITY_CORE ** 2))
            out, todo = torch.where(ok[:, None], a, out), todo & ~ok
        w = out[:, 0] / (pt + out[:, 0])
        return out[:, 0], w * out[:, 1], w * out[:, 2]

    def base(self, n, stored=False):
        """n SM events: soft term and objects (pt, eta, phi, kind). stored: without the jet that the last lepton hides."""
        i = self._i(len(self.x), n)
        e = storage_rule(self.x[i]) if stored else self.x[i]
        return self.soft[i], e[:, 3::3].clone(), e[:, 4::3].clone(), e[:, 5::3].clone(), kinds(e[:, 3::3])

    def finish(self, soft, pt, eta, phi, kind, origin, placed, jets_only=False, veto=None):
        """Object list -> valid events in the raw format. soft: soft term in units of soft_scale. Objects of different origin
        closer than dR = 0.4: two leptons are kept together with the jet built from them; any other pair rejects the event
        (jets_only: only a pair of jets does). placed: the lepton is new at its place and gets the activity of a prompt lepton.
        veto: [B] further events to reject. MET is computed with all jets, then the storage rule is applied."""
        on, jet = kind > 0, kind == 3
        near = (dr2(eta, phi, eta, phi) < 0.16) & on[:, :, None] & on[:, None]
        new = near & (origin[:, :, None] != origin[:, None])
        pair = new & ~jet[:, :, None] & ~jet[:, None]
        clash = new & jet[:, :, None] & jet[:, None] if jets_only else new & ~pair
        at_jet = (near & jet[:, None]).any(2)
        clash |= pair & (at_jet[:, :, None] | at_jet[:, None])            # new pair at a jet: rare, not modelled
        lead = torch.where(on & ~jet, pt, torch.zeros(())).max(1).values
        ok = ~clash.any(2).any(1) & (lead >= LEPTON_FILTER)
        if veto is not None:
            ok &= ~veto
        soft, pt, eta, phi, kind, near, pair, placed = (t[ok] for t in (soft, pt, eta, phi, kind, near, pair, placed))
        alone = (kind > 0) & (kind < 3) & ~pair.any(2) & ~at_jet[ok]
        q, own = self.activity_jets(pt, eta, phi, placed & alone)
        hit = torch.where(pair.any(2).any(1))[0]
        if len(hit):
            m = self.merged_jets(*(t[hit] for t in (pt, eta, phi, kind, near, pair, placed)))
            q = torch.cat([q, torch.zeros(len(pt), m.shape[1], 3)], 1)
            q[hit, -m.shape[1]:] = m
        k, M = q.shape[1], pt.shape[1]
        pt, eta, phi = torch.cat([pt, q[..., 0]], 1), torch.cat([eta, q[..., 1]], 1), torch.cat([phi, q[..., 2]], 1)
        kind = torch.cat([kind, torch.where(q[..., 0] > 0, 3, 0)], 1)
        d = (dr2(q[..., 1], q[..., 2], eta, phi) < 0.16) & (q[..., 0, None] > 0) & (kind > 0)[:, None]
        d &= ~torch.eye(k, k + M, dtype=torch.bool).roll(M, 1)
        n_own = own.shape[1]
        d[:, :n_own].scatter_(2, own[..., None], False)                    # the lepton in its own jet
        d[:, n_own:] &= (kind == 3)[:, None]                                # jets of close pairs contain their leptons
        ok = ~d.any(2).any(1)                                               # new jet at another object
        pt, eta, phi, kind, soft = pt[ok], eta[ok], phi[ok], kind[ok], soft[ok]
        n = len(pt)
        x = pack(torch.ones(n), torch.zeros(n), pt, eta, phi, kind)
        c = clean(x)
        vx, vy = visible_sum(c)
        soft = soft * self.soft_scale(c[:, 27::3].sum(1))[:, None]
        mx, my = -(vx + soft[:, 0]), -(vy + soft[:, 1])
        x[:, 0], x[:, 2] = torch.sqrt(mx * mx + my * my), torch.atan2(my, mx)
        return self.attach_lepton_jets(storage_rule(x))

    def _with_excess(self, pt, b):
        """pT of the jet that contains one isolated lepton (excess drawn in its pT bin b, below the cleaning cut of 1.2)."""
        i = self.lj_start[b] + torch.floor(self._u(*pt.shape).double() * self.lj_n[b]).long()
        return pt + torch.minimum(self.lj_dpt[i.clamp(max=len(self.lj_dpt) - 1)], 0.19 * pt)

    def activity_jets(self, pt, eta, phi, placed, keep=4):
        """Jets of the placed isolated leptons that survive the overlap cleaning, [B,keep,3] (pT 0 where there is none), and the index of
        their lepton."""
        b, i = torch.where(placed)
        p = pt[b, i]
        e, u, v = self._activity(p)
        ok = ((e >= 0.2 * p) | (u * u + v * v >= 0.01)) & (p + e > PT_MIN[2])
        q = torch.zeros(*pt.shape, 3)
        q[b[ok], i[ok]] = torch.stack([(p + e)[ok], (eta[b, i] + u)[ok], wrap(phi[b, i] + v)[ok]], 1)
        own = torch.topk(q[..., 0], min(keep, pt.shape[1]), dim=1).indices
        return torch.gather(q, 1, own[..., None].expand(-1, -1, 3)), own

    def merged_jets(self, pt, eta, phi, kind, near, pair, placed):
        """Jets built from leptons of different origin within dR < 0.4 (`pair`), [B,2,3]: the hardest such lepton collects all
        leptons within 0.4; pT = sum including the activity around them, pT-weighted axis; at most two per event; pT 0 below the jet
        threshold."""
        r = torch.arange(len(pt))
        full = self._with_excess(pt, torch.bucketize(pt.contiguous(), PT_BINS))
        full = torch.where(placed, pt + self._activity(pt.reshape(-1))[0].reshape(pt.shape), full)
        free, out = (kind == 1) | (kind == 2), []
        for _ in range(2):
            cand = (pair & free[:, :, None] & free[:, None]).any(2)
            has = cand.any(1)
            seed = torch.where(cand, pt, torch.zeros(())).argmax(1)
            mem = near[r, seed] & free & has[:, None]
            w = pt * mem
            w = w / w.sum(1, keepdim=True).clamp(min=1e-6)
            e = (w * eta).sum(1)
            f = wrap(phi[r, seed] + (w * wrap(phi - phi[r, seed][:, None])).sum(1))
            p = (full * mem).sum(1)
            keep = has & (p > PT_MIN[2])
            out.append(torch.stack([p * keep, e * keep, f * keep], 1))
            free = free & ~mem
        return torch.stack(out, 1)

    def attach_lepton_jets(self, x):
        n = len(x)
        lp = x[:, 3:27:3]
        b = torch.bucketize(lp.contiguous(), PT_BINS)
        rate = torch.cat([self.lj_rate[0][b[:, :4]], self.lj_rate[1][b[:, 4:]]], 1)
        p = self._with_excess(lp, b)
        add = isolated_not_last(x) & (self._u(n, 8) < rate) & (p > PT_MIN[2])
        return pack(x[:, 0], x[:, 2], torch.cat([x[:, 3::3], p], 1), torch.cat([x[:, 4::3], x[:, 4:27:3]], 1),
                    torch.cat([x[:, 5::3], x[:, 5:27:3]], 1), torch.cat([kinds(x[:, 3::3]), torch.where(add, 3, 0)], 1))

    # -- families ------------------------------------------------------------------------------------------------
    def add(self, n, k, only=(1, 2, 3), closed=0.5, scale=(0.5, 2.0), trials=8):
        """SM event + k extra visible objects. Half of the events: independent azimuths (the recoil is invisible, i.e. goes
        to MET); other half: of `trials` random azimuth sets the one with the smallest vector sum (closed system)."""
        soft, pt, eta, phi, kind = self.base(n)
        ek = torch.tensor(only)[self._i(len(only), n, k)]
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
        org = torch.cat([torch.zeros(n, 18), 1 + torch.arange(k).expand(n, k)], 1)
        return self.finish(soft, torch.cat([pt, ep], 1), torch.cat([eta, ee], 1), torch.cat([phi, ef], 1),
                           torch.cat([kind, ek], 1), org, org > 0)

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
        org = torch.arange(m).repeat_interleave(18).expand(n, 18 * m)
        return self.finish(soft, *(torch.cat(t, 1) for t in (ps, es, fs, ks)), org, torch.zeros_like(org, dtype=torch.bool))

    def swap(self, n):
        """Every visible object has its kind re-drawn with probability 1/2; kinematics unchanged. Rejected: events without any
        change or with only the flavour of the only lepton changed (these are SM events), and events in which an object that shares a
        cone with another one changes between jet and lepton (the jet contains the lepton)."""
        soft, pt, eta, phi, kind = self.base(n)
        new = torch.where((self._u(n, 18) < 0.5) & (kind > 0), self._i(3, n, 18) + 1, kind)
        ok = torch.zeros(n, 18, dtype=torch.bool)
        for k in range(3):
            ok |= (new == k + 1) & (pt >= PT_MIN[k]) & (eta.abs() <= ETA_MAX[k])
        new = torch.where(ok, new, kind)
        ch = new != kind
        jl = ch & ((kind == 3) | (new == 3))
        v = (dr2(eta, phi, eta, phi) < 0.16) & (kind > 0)[:, None] & jl[:, :, None] & ~torch.eye(18, dtype=torch.bool)
        trivial = ~jl.any(1) & (~ch.any(1) | (((new == 1) | (new == 2)).sum(1) < 2))
        return self.finish(soft, pt, eta, phi, new, torch.where(jl, 1 + torch.arange(18), 0), jl, veto=v.any(2).any(1) | trivial)

    def scramble(self, n):
        """Kinds and multiplicities of an SM event; all directions re-drawn, each pT times log-uniform [1/2, 2]."""
        soft, pt, eta, phi, kind = self.base(n, stored=True)
        for k in range(3):
            pool = self.eta_pool[k]
            eta = torch.where(kind == k + 1, pool[self._i(len(pool), n, 18)], eta)
        return self.finish(soft, self._scale(pt, kind), eta, (2 * self._u(n, 18) - 1) * math.pi, kind,
                           torch.arange(18).expand(n, 18), kind > 0)

    def identity(self, n):
        """An SM event sent through the generator without any edit (closure check: must look like background)."""
        soft, pt, eta, phi, kind = self.base(n)
        return self.finish(soft, pt, eta, phi, kind, torch.zeros(n, 18), torch.zeros(n, 18, dtype=torch.bool))

    def scale_all(self, n, f=3.0):
        soft, pt, eta, phi, kind = self.base(n)
        return self.finish(soft, pt * f, eta, phi, kind, torch.zeros(n, 18), torch.zeros(n, 18, dtype=torch.bool))

    def uniform(self, n, balanced=False):
        """Structureless noise for density estimation (family B): flat multiplicities, flat ln pT in [threshold, 500],
        flat eta in acceptance, flat phi. MET: flat in ln MET in [1, 500] with random azimuth ("U"), or from transverse
        balance with the soft term of an SM event ("V")."""
        nk = [self._i(m + 1, n) for m in (4, 4, 10)]
        kind = torch.cat([torch.where(torch.arange(m)[None] < c[:, None], j + 1, 0)
                          for j, (m, c) in enumerate(zip((4, 4, 10), nk))], 1)
        lo = torch.tensor([PT_MIN[0]] * 4 + [PT_MIN[1]] * 4 + [PT_MIN[2]] * 10)
        em = torch.tensor([ETA_MAX[0]] * 4 + [ETA_MAX[1]] * 4 + [ETA_MAX[2]] * 10)
        pt = lo * torch.exp(self._u(n, 18) * torch.log(500.0 / lo))
        eta, phi = (2 * self._u(n, 18) - 1) * em, (2 * self._u(n, 18) - 1) * math.pi
        if balanced:
            return self.finish(self.soft[self._i(len(self.x), n)], pt, eta, phi, kind, torch.arange(18).expand(n, 18), kind > 0, True)
        x = pack(torch.exp(self._u(n) * math.log(500.0)), (2 * self._u(n) - 1) * math.pi, pt, eta, phi, kind)
        return x[x[:, 3:27:3].max(1).values >= LEPTON_FILTER]

    def _gen(self, fam, n):
        if fam[0] == "A":
            return self.add(n, int(fam[1:]))
        if fam[0] == "O":
            return self.overlay(n, int(fam[1:]))
        return {"S": self.swap, "K": self.scramble, "I": self.identity, "E": self.scale_all, "U": self.uniform,
                "V": lambda m: self.uniform(m, True),
                "N": lambda m: self.add(m, 1, (3,), 0.0, (2.0, 4.0))}[fam](n)   # N: hard extra jet recoiling against MET

    def make(self, fam, n):
        """n events of one family, float32 [n,57] in the data set's format."""
        out, have = [], 0
        while have < n:
            e = self._gen(fam, min(int((n - have) * 1.4) + 256, 40_000))              # small blocks bound the memory
            out.append(e)
            have += len(e)
        return torch.cat(out)[:n]
