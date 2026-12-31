"""Generic synthetic anomalies, version 6: perturbed or mixed background events (plan.md sections 3 and 8).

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
    drawn from the harder lepton of Z candidates, where it is found to be independent of the lepton pT; in 1-7 % of the cases the
    jet survives the overlap cleaning;
  - the data set stores every isolated lepton except the last one (slot order: electrons, then muons) also as a jet; the
    synthetic events do the same, with rate and pT excess measured on the background;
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


def last_lepton(pt, kind):
    """Index of the last lepton in slot order (electrons, then muons, each by falling pT) of an object list."""
    sel = torch.where((kind == 2).any(1, keepdim=True), kind == 2, kind == 1)
    return torch.where(sel, pt, torch.tensor(math.inf)).argmin(1)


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
        self.src = None
        x = blocks(clean, raw)
        self.x = x
        soft = blocks(self._soft, x)
        self._fit_soft_scale(x[:, 27::3].sum(1).contiguous(), soft)
        self.soft = soft / self.soft_scale(x[:, 27::3].sum(1))[:, None]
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

    @staticmethod
    def _soft(x):
        """Soft term of events: -(MET + visible objects), [B,2]."""
        vx, vy = visible_sum(x)
        return torch.stack([-(x[:, 0] * torch.cos(x[:, 2]) + vx), -(x[:, 0] * torch.sin(x[:, 2]) + vy)], 1)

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

    def base(self, n):
        """n background events: soft term, objects (pt, eta, phi, kind) and `act`, which says what is unknown about the jets around
        an object: 2 = last lepton of its event without a jet or another lepton in dR < 0.4 (a jet closer than 0.05 is not stored), else 0."""
        if self.src is not None:                                        # chained edits: prepared events are the base
            e, self.src = clean(self.src[:n]), self.src[n:]
            soft = self._soft(e) / self.soft_scale(e[:, 27::3].sum(1))[:, None]
        else:
            i = self._i(len(self.x), n)
            e, soft = self.x[i], self.soft[i]
        pt, eta, phi = e[:, 3::3].clone(), e[:, 4::3].clone(), e[:, 5::3].clone()
        kind = torch.where(pt > 0, SLOT_KIND.expand(n, 18), torch.zeros((), dtype=torch.long))
        r, last = torch.arange(n), torch.where(pt[:, :8] > 0, torch.arange(8), -1).max(1).values
        d = (eta - eta[r, last][:, None]) ** 2 + wrap(phi - phi[r, last][:, None]) ** 2
        act = torch.zeros(n, 18, dtype=torch.long)
        act[r, last] = torch.where(((d < 0.16) & (kind > 0)).sum(1) == 1, 2, 0)                 # only the lepton itself
        return soft, pt, eta, phi, kind, act

    def finish(self, soft, pt, eta, phi, kind, origin, act, jets_only=False, veto=None):
        """Object list -> valid events in the raw format. soft: soft term in units of soft_scale. Objects of different origin
        closer than dR = 0.4: two leptons are kept together with the jet built from them; any other pair rejects the event
        (jets_only: only a pair of jets does). act: 1 = the lepton is new at its place and needs the activity of a prompt lepton,
        2 = see base, 0 = its jets are known. veto: [B] further events to reject."""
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
        soft, pt, eta, phi, kind, near, pair, act = (t[ok] for t in (soft, pt, eta, phi, kind, near, pair, act))
        last = last_lepton(pt, kind)
        alone = (kind > 0) & (kind < 3) & ~pair.any(2) & ~at_jet[ok]
        q, own = self.activity_jets(pt, eta, phi, act * alone, last)
        hit = torch.where(pair.any(2).any(1))[0]
        if len(hit):
            m = self.merged_jets(*(t[hit] for t in (pt, eta, phi, kind, near, pair, act, last)))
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
        return self.attach_lepton_jets(x)

    def _with_excess(self, pt, b):
        """pT of the jet that contains one isolated lepton (excess drawn in its pT bin b, below the cleaning cut of 1.2)."""
        i = self.lj_start[b] + torch.floor(self._u(*pt.shape).double() * self.lj_n[b]).long()
        return pt + torch.minimum(self.lj_dpt[i.clamp(max=len(self.lj_dpt) - 1)], 0.19 * pt)

    def activity_jets(self, pt, eta, phi, act, last, keep=4):
        """Jets of isolated leptons with act > 0 that survive the overlap cleaning, [B,keep,3] (pT 0 where there is none), and the
        index of their lepton. As in the data set, a jet within dR = 0.05 of the last lepton is not stored; for a lepton that was the
        last one of its own event (act = 2) only such a jet is unknown."""
        b, i = torch.where((act == 1) | ((act == 2) & (torch.arange(pt.shape[1])[None] != last[:, None])))
        p = pt[b, i]
        e, u, v = self._activity(p)
        d = u * u + v * v
        ok = ((e >= 0.2 * p) | (d >= 0.01)) & (p + e > PT_MIN[2])
        ok &= torch.where(act[b, i] == 2, d < 0.0025, (last[b] != i) | (d >= 0.0025))
        q = torch.zeros(*pt.shape, 3)
        q[b[ok], i[ok]] = torch.stack([(p + e)[ok], (eta[b, i] + u)[ok], wrap(phi[b, i] + v)[ok]], 1)
        own = torch.topk(q[..., 0], min(keep, pt.shape[1]), dim=1).indices
        return torch.gather(q, 1, own[..., None].expand(-1, -1, 3)), own

    def merged_jets(self, pt, eta, phi, kind, near, pair, act, last):
        """Jets built from leptons of different origin within dR < 0.4 (`pair`), [B,2,3]: the hardest such lepton collects all
        leptons within 0.4; pT = sum including the activity around them, pT-weighted axis; at most two per event. As in the data
        set, a jet within dR = 0.05 of the last lepton or below the jet threshold is not stored (pT 0)."""
        r = torch.arange(len(pt))
        full = self._with_excess(pt, torch.bucketize(pt.contiguous(), PT_BINS))
        full = torch.where(act == 1, pt + self._activity(pt.reshape(-1))[0].reshape(pt.shape), full)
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
            de, df = e - eta[r, last], wrap(f - phi[r, last])
            keep = has & (p > PT_MIN[2]) & (de * de + df * df >= 0.0025)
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
        kind = SLOT_KIND.expand(n, 18).clone()
        kind[x[:, 3::3] <= 0] = 0
        return pack(x[:, 0], x[:, 2], torch.cat([x[:, 3::3], p], 1), torch.cat([x[:, 4::3], x[:, 4:27:3]], 1),
                    torch.cat([x[:, 5::3], x[:, 5:27:3]], 1), torch.cat([kind, torch.where(add, 3, 0)], 1))

    # -- families ------------------------------------------------------------------------------------------------
    def add(self, n, k, kinds=(1, 2, 3), closed=0.5, scale=(0.5, 2.0), trials=8):
        """SM event + k extra visible objects. Half of the events: independent azimuths (the recoil is invisible, i.e. goes
        to MET); other half: of `trials` random azimuth sets the one with the smallest vector sum (closed system)."""
        soft, pt, eta, phi, kind, act = self.base(n)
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
        org = torch.cat([torch.zeros(n, 18), 1 + torch.arange(k).expand(n, k)], 1)
        return self.finish(soft, torch.cat([pt, ep], 1), torch.cat([eta, ee], 1), torch.cat([phi, ef], 1),
                           torch.cat([kind, ek], 1), org, torch.cat([act, torch.ones_like(ek)], 1))

    def overlay(self, n, m):
        """m SM events merged, each rotated in phi and reflected in eta at random; one soft term."""
        ps, es, fs, ks, ac, soft = [], [], [], [], [], None
        for j in range(m):
            sf, pt, eta, phi, kind, act = self.base(n)
            a = (2 * self._u(n) - 1) * math.pi
            r = torch.where(self._u(n) < 0.5, -1.0, 1.0)
            if j == 0:
                soft = torch.stack([sf[:, 0] * torch.cos(a) - sf[:, 1] * torch.sin(a),
                                    sf[:, 0] * torch.sin(a) + sf[:, 1] * torch.cos(a)], 1)
            ps.append(pt)
            es.append(eta * r[:, None])
            fs.append(wrap(phi + a[:, None]))
            ks.append(kind)
            ac.append(act)
        org = torch.arange(m).repeat_interleave(18).expand(n, 18 * m)
        return self.finish(soft, *(torch.cat(t, 1) for t in (ps, es, fs, ks)), org, torch.cat(ac, 1))

    def swap(self, n):
        """Every visible object has its kind re-drawn with probability 1/2; kinematics unchanged. Rejected: events without any
        change or with only the flavour of the only lepton changed (these are SM events), and events in which an object that shares a
        cone with another one changes between jet and lepton (the jet contains the lepton)."""
        soft, pt, eta, phi, kind, act = self.base(n)
        new = torch.where((self._u(n, 18) < 0.5) & (kind > 0), self._i(3, n, 18) + 1, kind)
        ok = torch.zeros(n, 18, dtype=torch.bool)
        for k in range(3):
            ok |= (new == k + 1) & (pt >= PT_MIN[k]) & (eta.abs() <= ETA_MAX[k])
        new = torch.where(ok, new, kind)
        ch = new != kind
        jl = ch & ((kind == 3) | (new == 3))
        v = (dr2(eta, phi, eta, phi) < 0.16) & (kind > 0)[:, None] & jl[:, :, None] & ~torch.eye(18, dtype=torch.bool)
        trivial = ~jl.any(1) & (~ch.any(1) | (((new == 1) | (new == 2)).sum(1) < 2))
        return self.finish(soft, pt, eta, phi, new, torch.where(jl, 1 + torch.arange(18), 0), torch.where(jl, 1, act),
                           veto=v.any(2).any(1) | trivial)

    def scramble(self, n):
        """Kinds and multiplicities of an SM event; all directions re-drawn, each pT times log-uniform [1/2, 2]."""
        soft, pt, eta, phi, kind, _ = self.base(n)
        for k in range(3):
            pool = self.eta_pool[k]
            eta = torch.where(kind == k + 1, pool[self._i(len(pool), n, 18)], eta)
        return self.finish(soft, self._scale(pt, kind), eta, (2 * self._u(n, 18) - 1) * math.pi, kind,
                           torch.arange(18).expand(n, 18), torch.ones_like(kind))

    def identity(self, n):
        """An SM event sent through the generator without any edit (closure check: must look like background)."""
        soft, pt, eta, phi, kind, act = self.base(n)
        return self.finish(soft, pt, eta, phi, kind, torch.zeros(n, 18), act)

    def scale_all(self, n, f=3.0):
        soft, pt, eta, phi, kind, act = self.base(n)
        return self.finish(soft, pt * f, eta, phi, kind, torch.zeros(n, 18), act)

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
            return self.finish(self.soft[self._i(len(self.x), n)], pt, eta, phi, kind, torch.arange(18).expand(n, 18),
                               torch.ones_like(kind), True)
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
        """n events of one family, float32 [n,57] in the data set's format. "X>Y": family Y applied to events of X."""
        out, have = [], 0
        while have < n:
            m = min(int((n - have) * 1.4) + 256, 40_000)              # small blocks bound the memory
            if ">" in fam:
                a, b = fam.split(">")
                self.src = self.make(a, m)
                e = self._gen(b, m)
                self.src = None
            else:
                e = self._gen(fam, m)
            out.append(e)
            have += len(e)
        return torch.cat(out)[:n]
