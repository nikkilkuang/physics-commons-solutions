"""Additional background events: our own hemisphere mixing of the background TRAINING events (three-tag data and simulated top events), with a learned density ratio.
(The mixed sample of the task is forbidden for training. It is not present on the training machine and not used.)

An event is cut in two halves by its transverse thrust axis. Each half is replaced by a similar half of another training event of the same sample. The new half is turned around the beam and boosted along the beam, so that the direction and the rapidity of the half stay as they were. Only combinations that pass the selection of the task are used. The rest of the difference to the background sample is learned: networks that separate real from mixed events give the density ratio, which becomes the weight of a mixed event.
There are two recipes (setting `weighted`). With event weights: a combination counts in proportion to the weights of the event that is cut and of the two events that give the halves, and all accepted combinations of a cut event together have its weight. So the mixed events follow the weighted background sample closely before anything is learned, but events with a large weight are used very often. Without event weights: every event is cut equally often and every similar half is equally likely, so the sample is spread over more different events, and the density ratio has to describe the event weights as well. Both describe the same background, with different errors.
For the training of the ratio networks the mixed events are drawn at random, with 40 neighbours for each half (`draw`). For the final networks all combinations of 16 neighbours are gone through, so that none occurs twice (`next_mixed`).
Cross-fitting (setting `crossed`): the mixed events are built within one part of the training events, and their weights come from networks that were trained without this part. So no network weighs an event of which it knows a half. Without this setting one set of networks, trained on all events, gives the weights of all parts."""
import math
import torch, torch.nn.functional as F
import kinematics as kin
from network import PairingNet, members, tables
from optimizer import Optimizer, Step


# ---------------------------------------------------------------- mixing
def halves(x):
    """Cuts events (N, 10, 4) along their transverse thrust axis.
    jets: (N, 2, 10, 4), azimuth relative to the direction of the half, zeros where a jet belongs to the other half; v: momentum along and across the axis, mass and longitudinal momentum of each half; candidates, others: numbers of jets; axis: azimuth of the axis."""
    pt, eta, phi, m = x.unbind(-1)
    have = pt > 0
    grid = torch.arange(180, device=x.device) * math.pi / 180
    axis = grid[torch.cat([(p[:, :, None] * torch.cos(f[:, :, None] - grid).abs()).sum(1).argmax(1) for p, f in zip(pt.split(65536), phi.split(65536))])]
    r = kin.wrap(phi - axis[:, None])
    first = r.abs() < math.pi / 2
    jets, v, candidates, others = [], [], [], []
    for side, inside in ((0, first & have), (1, ~first & have)):
        a = kin.wrap(r - side * math.pi)
        p = (kin.vectors(pt, eta, a, m) * inside[..., None]).sum(1)
        jets.append(torch.stack([pt, eta, a, m], -1) * inside[..., None])
        v.append(torch.stack([p[:, 1], p[:, 2], kin.mass(p), p[:, 3]], -1))
        candidates.append(inside[:, :4].sum(1))
        others.append(inside[:, 4:].sum(1))
    return dict(jets=torch.stack(jets, 1), v=torch.stack(v, 1), candidates=torch.stack(candidates, 1), others=torch.stack(others, 1), axis=axis)


def direction(v):
    """Transverse momentum of a half, its angle to the axis, its rapidity."""
    t = torch.hypot(v[..., 0], v[..., 1])
    return t, torch.atan2(v[..., 1], v[..., 0]), torch.asinh(v[..., 3] / torch.sqrt(v[..., 2] ** 2 + t ** 2))


def nearest(H, k, chunk=1024):
    """The k most similar halves of every half, itself left out. Halves are numbered 2 * event + side. Similar halves come from the same sample (three-tag data or top) and have the same number of candidate jets and of other jets (four or more count as equal).
    The distance is Euclidean in four variables with fixed scales, ordinary settings of the method: transverse momentum and mass must agree closely; direction and rapidity are restored exactly by `combine` and count only little."""
    v = H['v'].flatten(0, 1)
    t, _, y = direction(v)
    v = torch.stack([torch.log(t + 20) / .35, torch.asinh(v[:, 1].abs() / 25) / 3, torch.log(v[:, 2] + 20) / .4, y.abs() / 2.5], -1)
    kind = (H['sample'][:, None] * 64 + H['candidates'] * 8 + H['others'].clamp(max=4)).flatten()
    out = torch.zeros(len(v), k, dtype=torch.long, device=v.device)
    for q in torch.unique(kind):
        i = (kind == q).nonzero()[:, 0]
        n = min(k, len(i) - 1)
        if n < 1:                                          # the only half of its kind stays as it is
            out[i] = i[:, None]
            continue
        L = v[i] - v[i].mean(0)
        square = (L * L).sum(1)
        for s in range(0, len(i), chunk):
            distance = torch.addmm(square[None], L[s:s + chunk], L.T, alpha=-2) + square[s:s + chunk, None]
            j = distance.topk(n + 1, 1, largest=False)[1]
            own = j == torch.arange(s, s + len(j), device=v.device)[:, None]
            own[~own.any(1), -1] = True
            j = i[j[~own].view(len(j), n)]
            out[i[s:s + chunk]] = torch.cat([j, j[:, :1].expand(-1, k - n)], 1)
    return out


def combine(H, near, gen, weight, base=None, forbidden=None, choice=None):
    """Mixed events: both halves of every base event are replaced by similar halves. Returns jets, number of selected jets, accepted or not.
    weight: a neighbour is drawn with a probability in proportion to this number of its event. base: numbers of the base events (default: every event once). forbidden: mask of events whose halves may not be used. choice: number of the neighbour for every half, instead of drawing it."""
    d = near.device
    base = torch.arange(len(H['jets']), device=d) if base is None else base
    half = (2 * base[:, None] + torch.arange(2, device=d)).flatten()
    near, N, n = near[half], len(base), torch.arange(len(half), device=d)
    if choice is None:
        p = weight[near // 2]
        if forbidden is not None: p = p * ~forbidden[near // 2]
        choice = torch.multinomial(p + 1e-12, 1, generator=gen)[:, 0]
    j = near[n, choice]
    ok = torch.ones(N, dtype=torch.bool, device=d) if forbidden is None else ~forbidden[j // 2].view(N, 2).any(1)
    jets, old, new = H['jets'].flatten(0, 1)[j], H['v'].flatten(0, 1)[half], H['v'].flatten(0, 1)[j]
    have = jets[..., 0] > 0
    sign = lambda a: torch.where(a >= 0, 1., -1.)
    fe, fp = sign(old[:, 3] * new[:, 3]), sign(old[:, 1] * new[:, 1])       # reflections, so that the new half points to the same side as the old one
    _, a0, y0 = direction(old)
    _, a1, y1 = direction(new)
    turn = H['axis'][base].repeat_interleave(2) + n % 2 * math.pi + a0 - fp * a1
    boost = y0 - fe * y1
    grid = lambda a: (torch.floor(512 * a) + .5) / 512     # the prepared angles lie on this grid (SCORING.md, section 2); without it the digits would differ between real and mixed events
    pt, eta, phi, m = jets.unbind(-1)
    safe = pt.clamp(min=1e-3)
    mt = torch.sqrt(safe ** 2 + m ** 2)
    eta = torch.asinh(mt / safe * torch.sinh(torch.asinh(safe * torch.sinh(eta * fe[:, None]) / mt) + boost[:, None]))
    y = (torch.stack([pt, grid(eta), grid(kin.wrap(phi * fp[:, None] + turn[:, None])), m], -1) * have[..., None]).view(N, 2, 10, 4)
    c, e = y[:, :, :4].flatten(1, 2), y[:, :, 4:].flatten(1, 2)
    e = torch.where((e[..., 1].abs() < 4.7)[..., None], e, 0.)              # range of the calorimeters
    largest = lambda a, k: torch.gather(a, 1, torch.argsort(-a[..., 0], 1)[:, :k, None].expand(-1, -1, 4))
    x = torch.cat([largest(c, 4), largest(e, 6)], 1)
    a, b = y[:, 0], y[:, 1]                                # jets of different halves must be separate, as after the jet algorithm
    dr = torch.hypot(a[:, :, None, 1] - b[:, None, :, 1], kin.wrap(a[:, :, None, 2] - b[:, None, :, 2]))
    dr = torch.where((a[:, :, None, 0] > 0) & (b[:, None, :, 0] > 0), dr, 9.)
    ok = ok & (dr.flatten(1).min(1)[0] > .4) & (x[:, :4, 0] > 0).all(1) & (x[:, :4, 1].abs() < 2.4).all(1) & kin.in_region(x)
    return x, 4 + ((e[..., 0] > 40) & (e[..., 1].abs() < 2.4)).sum(1), ok


def draw(H, near, gen, weight, base_weight, number, forbidden=None, tries=20):
    """Mixed events for randomly drawn base events, in proportion to base_weight. The halves are drawn again until the event is accepted, so that base events near the edges of the selection keep their weight."""
    base = torch.multinomial(base_weight, number, replacement=True, generator=gen)
    X = torch.zeros(number, 10, 4, device=near.device)
    N = torch.zeros(number, dtype=torch.long, device=near.device)
    todo = torch.arange(number, device=near.device)
    for _ in range(tries):
        x, n, ok = combine(H, near, gen, weight, base[todo], forbidden)
        X[todo[ok]], N[todo[ok]] = x[ok], n[ok]
        todo = todo[~ok]
        if len(todo) == 0: break
    keep = N > 0
    return X[keep], N[keep]


# ---------------------------------------------------------------- density ratio and bank of mixed events
class Mixing:
    def __init__(self, data, use, gen, settings, constants, log):
        """use: mask of the training events that may be used. constants: from calibration.py."""
        self.gen, self.c, self.constants, self.log = gen, settings, constants, log
        i = (use & (data.y <= settings['mixed_samples'] - 1)).nonzero()[:, 0]          # 1: only three-tag data (y = 0) is mixed; 2: top events (y = 1) as well
        self.x, self.n, self.w, self.part = data.x[i], data.n[i], data.w[i], data.part[i]
        self.parts = torch.unique(self.part).tolist()
        self.support = kin.in_region(self.x)               # mixed events exist only here
        self.drawing = self.w if settings['weighted'] else (self.w > 0).float()          # how often an event is cut or gives a half
        self.halves = {**halves(self.x), 'sample': data.y[i]}
        self.near = nearest(self.halves, self.c['neighbours'])
        self.within, self.order = {}, {}
        for g in self.parts:
            j = (self.part == g).nonzero()[:, 0]
            h = {k: t[j] for k, t in self.halves.items()}
            self.within[g] = (h, nearest(h, self.c['neighbours_part']), self.drawing[j], self.drawing[j] * self.support[j])
        log(f'mixing: {len(self.x)} background events in {len(self.parts)} parts, {self.support.float().mean().item():.4f} inside the reproduced signal region')

    def fit(self):
        """Trains networks real / mixed for every part on the other parts, or one set for all parts on all events (part None). Output of a network: log density ratio."""
        c, dev, gen, bs = self.c, self.x.device, self.gen, self.c['batch']
        todo = [g for _ in range(c['networks']) for g in (self.parts if c['crossed'] else [None])]          # crossed: one set of networks for every part
        out = {g: torch.zeros_like(self.support) if g is None else self.part == g for g in set(todo)}          # events that are not used for these networks
        nets = {g: [] for g in out}
        for first in range(0, len(todo), c['at_once']):
            gs = todo[first:first + c['at_once']]
            M = len(gs)
            net = PairingNet(M, **c['net'], constants=self.constants).to(dev)
            optimizer = Optimizer(net, c['lr'], c['decay'], c['muon'], c['muon_decay'])
            fast = compiled(net)

            def compute(x, n, w, rate, keep):              # the first half of every batch are real events, with weights w (mean 1)
                with torch.autocast(dev.type, dtype=torch.bfloat16, cache_enabled=False): o = fast(x, n)
                o = o.float()
                loss = ((w * F.softplus(-o[:, :bs])).mean(1) + F.softplus(o[:, bs:]).mean(1)).sum() / 2
                for p in optimizer.P: p.grad = None
                loss.backward()
                optimizer.step(rate, keep)
                return loss.detach()

            step = Step(compute)
            groups = list(dict.fromkeys(gs))
            real = {g: (~out[g] & self.support).nonzero()[:, 0] for g in groups}
            mean = torch.stack([self.w[real[g]].mean() for g in gs])[:, None]
            steps = min(map(len, real.values())) // bs
            T = c['epochs'] * steps
            for t in range(T):
                if t % steps == 0:                         # new mixed events in every epoch
                    pool = {g: draw(self.halves, self.near, gen, self.drawing, self.drawing * self.support * ~out[g], steps * bs, out[g]) for g in groups}
                rate = min(1., (t + 1) / 200) * .5 * (1 + math.cos(math.pi * t / T)) + 3e-4
                a = torch.stack([real[g][torch.randint(0, len(real[g]), (bs,), device=dev, generator=gen)] for g in gs])
                b = [torch.randint(0, len(pool[g][1]), (bs,), device=dev, generator=gen) for g in gs]
                x = torch.cat([self.x[a], torch.stack([pool[g][0][j] for g, j in zip(gs, b)])], 1)
                n = torch.cat([self.n[a], torch.stack([pool[g][1][j] for g, j in zip(gs, b)])], 1)
                x = reflect(x, gen)
                if c['soft']: x = remove_soft_jets(x, c['soft'], gen)
                step(x, n, self.w[a] / mean, *torch.tensor([rate, 0.], device=dev))
            net.eval()
            optimizer.finish()
            good = torch.stack([p.flatten(1).isfinite().all(1) for p in net.parameters()]).all(0).tolist()
            for k, g in enumerate(gs):
                if good[k]: nets[g].append(members(net, [k]))
                else: self.log(f'    WARNING: network {first + k + 1} is broken (parameters are not finite) and is left out')
            self.log(f'    density ratio: networks {first + 1} to {first + M} of {len(todo)} trained, {T} steps')
        if min(map(len, nets.values())) < c['networks'] / 2: raise RuntimeError('too many networks of the density ratio are broken')
        self.nets = {g: nets[g if c['crossed'] else None] for g in self.parts}
        loss = {g: self.loss(g) for g in self.parts}
        self.log(f'    density ratio: loss on events that the networks have {"not seen" if c["crossed"] else "seen in training"}, for each part: ' + ' '.join(f'{v:.4f}' for v in loss.values()) + ' (0.6931: no better than guessing)')
        if not max(loss.values()) < math.log(2): raise RuntimeError('the networks of the density ratio have learned nothing')

    def log_ratio(self, g, x, n):
        with torch.no_grad(): return torch.cat([torch.stack([net(x[j][None], n[j][None]).float()[0] for net in self.nets[g]]).mean(0) for j in torch.arange(len(n), device=x.device).split(65536)])

    def mixed(self, g):
        h, near, w, wb = self.within[g]
        return draw(h, near, self.gen, w, wb, len(w))

    def next_mixed(self, g):
        """Mixed events of part g in which every combination of two halves is used at most once, with weights; None when all are used. With k neighbours for each half a base event has k^2 combinations. They are taken in the order start + t * step modulo k^2, with start and odd step drawn for every event; for k = 2, 4, 8, 16 .. this meets each of them once.
        The weight of a combination is proportional to the weights of the two events that give the halves. All accepted combinations of a base event together have the weight of the base event. (In the recipe without event weights all these weights are equal.)"""
        h, near, w, wb = self.within[g]
        N, k, d = len(w), near.shape[1], near.device
        both = lambda c: torch.stack([c // k, c % k], 1).flatten()
        n = torch.arange(2 * N, device=d)
        if g not in self.order:
            p = w[near // 2] + 1e-12
            p = p / p.sum(1, keepdim=True)
            accepted = sum(combine(h, near, self.gen, w, choice=both(c))[2] * p[n, both(c)].view(N, 2).prod(1) for c in torch.arange(k * k, device=d)[:, None].expand(-1, N))
            self.order[g] = [0, p, accepted.clamp(min=.02), *(torch.randint(0, k * k, (N,), device=d, generator=self.gen) for _ in range(2))]
        t, p, accepted, start, step = self.order[g]
        if t == k * k: return None
        self.order[g][0] = t + 1
        choice = both((start + t * (step | 1)) % (k * k))
        x, n_jets, ok = combine(h, near, self.gen, w, choice=choice)
        v = k * k * p[n, choice].view(N, 2).prod(1) / accepted * wb / wb.mean()
        ok = ok & (wb > 0)
        return x[ok], n_jets[ok], v[ok].clamp(max=50.)                          # the limit keeps single events from getting very large weights; it changes 0.2% of the sum

    def loss(self, g):
        r = ((self.part == g) & self.support).nonzero()[:, 0]
        w = self.w[r] / self.w[r].sum()
        return ((w * F.softplus(-self.log_ratio(g, self.x[r], self.n[r]))).sum() + F.softplus(self.log_ratio(g, *self.mixed(g))).mean()).item() / 2

    def bank(self, signal_like):
        """Mixed events with weights (mean 1): jets, numbers of selected jets, weights. Every combination of halves occurs at most once: networks that see the same event often remember it.
        signal_like(x, n): rough signal probability. Events with a high value are kept more often and get a smaller weight in return (importance sampling): they matter most for the final networks and are rare. From a probability of 1/2 on every event is kept. Whatever function is used here, the weights undo its effect on the average."""
        c, gen, X, N, W, made, cut = self.c, self.gen, [], [], [], 0, 0
        for g in self.parts:
            kept, w = 0, []
            while kept < c['events'] / len(self.parts):
                new = self.next_mixed(g)
                if new is None: break                      # all combinations are used
                x, n, v = new
                made += len(n)
                k = torch.rand(len(v), device=v.device, generator=gen) < v / 4          # combinations with a small weight are kept less often, with weight 4 in return
                x, n, v = x[k], n[k], v[k].clamp(min=4.)
                a = (2 * signal_like(x, n).clamp(min=c['keep_min'])).clamp(max=1.)
                k = torch.rand(len(a), device=a.device, generator=gen) < a
                x, n, a, v = x[k], n[k], a[k], v[k]
                r = torch.exp(self.log_ratio(g, x, n))
                cut += int((r > 25).sum())
                r = r.clamp(max=25.)                       # so that no single event can get a very large weight; the number of such cases is printed
                b = r.clamp(max=1.)                        # events with a density ratio below 1 are kept less often, with weight 1 in return
                k = torch.rand(len(b), device=b.device, generator=gen) < b
                X.append(x[k])
                N.append(n[k])
                w.append((v * r / (a * b))[k])
                kept += int(k.sum())
            if kept == 0: raise RuntimeError('no mixed event is accepted')
            w = torch.cat(w)
            W.append(w / w.sum() * self.w[(self.part == g) & self.support].sum())          # every part has the weight of its real events
        X, W = torch.cat(X), torch.cat(W)
        different = len(torch.unique(X[:, :, 0].double() @ torch.rand(10, device=X.device, dtype=torch.float64, generator=gen)))
        self.log(f'    {made} mixed events made, {len(W)} kept, {different} of them different, effective number {(W.sum() ** 2 / (W * W).sum()).item():.0f}; density ratio above 25 cut: {cut} events')
        return X, torch.cat(N), W / W.mean()


# ---------------------------------------------------------------- small tools for training several networks side by side
def compiled(net):
    """Compiled version of a network, for speed only. On a GPU torch.compile needs a C compiler (gcc). Where the compilation of a small test function fails, the network is used as it is, with the same results up to rounding."""
    if not COMPILE:
        try:
            a = torch.ones(8, 8, device=next(net.parameters()).device, requires_grad=True)
            torch.compile(lambda t: torch.softmax(t @ t, -1).square().sum())(a).backward()
            COMPILE.append(True)
        except Exception as error:
            print('torch.compile does not work here, training without it:', str(error).strip().split('\n')[0][:200], flush=True)
            COMPILE.append(False)
    tables(next(net.parameters()).device)                  # before the compilation, so that it finds them
    return torch.compile(net) if COMPILE[0] else net


COMPILE = []                                               # result of the test, made once


def reflect(x, gen):
    """Random reflections eta -> -eta and phi -> -phi of whole events."""
    f = torch.randint(0, 2, (*x.shape[:2], 2), device=x.device, generator=gen).float() * 2 - 1
    return torch.stack([x[..., 0], x[..., 1] * f[..., :1], x[..., 2] * f[..., 1:], x[..., 3]], -1)


def remove_soft_jets(x, share, gen):
    """In a share of the events, all classes alike, every soft other jet (not counted in njet) is removed with probability 1/2. Makes the networks depend less on the modelling of soft jets. (task.md changes the simulation in the same way to test this.)"""
    e = x[:, :, 4:]
    soft = (e[..., 0] < 40) | (e[..., 1].abs() > 2.4)
    drop = soft & (torch.rand(soft.shape, device=x.device, generator=gen) < .5) & (torch.rand(soft.shape[:2], device=x.device, generator=gen) < share)[..., None]
    return torch.cat([x[:, :, :4], torch.where(drop[..., None], 0., e)], 2)


def jitter(x, k, gen):
    """Small random changes of every jet, far below the detector resolution, all classes alike: momentum by a factor exp(k e), direction by 0.6 k e (e: normal numbers)."""
    e = torch.randn((4, *x.shape[:3]), device=x.device, generator=gen)
    y = torch.stack([x[..., 0] * torch.exp(k * e[0]), x[..., 1] + .6 * k * e[1], x[..., 2] + .6 * k * e[2], x[..., 3] * torch.exp(k * (e[0] + e[3]))], -1)
    return torch.where((x[..., 0] > 0)[..., None], y, x)
