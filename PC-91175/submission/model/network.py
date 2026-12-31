"""Network for the separation of HH -> 4b from four-jet background.

1. Attention between the jets of an event (up to 10 jets and one token for the whole event).
2. Explicit Higgs candidates: the six pairs of the four candidate jets, each also combined with every other jet (radiation).
3. The three possible pairings of the candidate jets in two Higgs bosons, combined with learned weights.
The transverse momentum of the jets must balance. This is used as a constraint: a small least-squares fit in closed form corrects the jet momenta, which sharpens the masses of the Higgs candidates. Its five constants are fitted to the training signal at the start of every run (calibration.py) and kept with the weights.

All inputs are calculated from pT, eta, phi and mass of the jets and from the number of selected jets. They do not change under a rotation around the beam or under phi -> -phi, and the candidate jets are treated alike.
Ensembles are trained side by side: every parameter has a leading dimension M. The M networks do not see each other."""
import copy, math
import torch, torch.nn as nn, torch.nn.functional as F

FIRST = torch.tensor([0, 2, 0, 1, 0, 1])        # the six pairs of candidate jets, in the order of the pairings (01)(23), (02)(13), (03)(12)
SECOND = torch.tensor([1, 3, 2, 3, 3, 2])
PAIRS = torch.triu_indices(10, 10, 1)           # the 45 pairs of 10 jets
PLACE = torch.full((10, 10), 45)                # number of the pair (i, j); 45: no pair
PLACE[PAIRS[0], PAIRS[1]] = torch.arange(45)
PLACE[PAIRS[1], PAIRS[0]] = torch.arange(45)
TABLES = {}


def tables(device):
    """The five tables above on this device, copied only once: a recorded training step (optimizer.py) cannot copy from the main memory."""
    k = (device.type, device.index)
    if k not in TABLES: TABLES[k] = [t.to(device) for t in (FIRST, SECOND, PAIRS[0], PAIRS[1], PLACE)]
    return TABLES[k]


# ---------------------------------------------------------------- kinematics
# jets x (..., 10, 4): pT, eta, phi, m. The first four are the Higgs decay candidates. pT = 0: no jet.
def wrap(a): return torch.remainder(a + math.pi, 2 * math.pi) - math.pi


def vectors(x):
    pt, eta, phi, m = x.unbind(-1)
    return torch.stack([torch.sqrt((pt * torch.cosh(eta)) ** 2 + m * m), pt * torch.cos(phi), pt * torch.sin(phi), pt * torch.sinh(eta)], -1)


def mass2(q): return (q[..., 0] ** 2 - (q[..., 1:] ** 2).sum(-1)).clamp(min=1.)


def log_mass(q): return .5 * torch.log(mass2(q))


def rapidity(q, largest=.9999): return torch.atanh((q[..., 3] / q[..., 0].clamp(min=1e-3)).clamp(-largest, largest))


def cos_decay(p, P):
    """Cosine of the angle between p in the rest frame of P and the flight direction of P."""
    b = P[..., 1:] / P[..., :1].clamp(min=1e-3)
    b2 = (b * b).sum(-1, keepdim=True).clamp(1e-6, 1 - 1e-6)
    g = 1 / torch.sqrt(1 - b2)
    q = p[..., 1:] + ((g - 1) / b2 * (b * p[..., 1:]).sum(-1, keepdim=True) - g * p[..., :1]) * b
    q = q / q.norm(dim=-1, keepdim=True).clamp(min=1e-3)
    return (q * b).sum(-1) / torch.sqrt(b2[..., 0])


def balance(x, constants):
    """Least-squares fit of factors f_j on the jet momenta: minimum of sum_j ((f_j - 1) / s_j)^2 + |sum_j f_j pT_j|^2 / soft^2.
    constants (from calibration.py): mass of the Higgs candidates; soft, the momentum in each direction that is not in the listed jets; two terms of the jet resolution, s_j^2 = constant + noise / pT_j^2; additional variance of the logarithm of a mass.
    Returns the corrected jets, the corrections in units of s_j, the unbalanced momentum along and across every jet, chi2 of the fit, and the terms of its covariance."""
    _, soft, constant, noise, _ = constants.unbind()
    pt, eta, phi, m = x.unbind(-1)
    have = (pt > 0).float()
    s = torch.sqrt(constant + noise / pt.clamp(min=15.) ** 2) * have       # 15 GeV: limit for missing jets and for a few candidates with very small momentum
    s2 = s ** 2
    P = torch.stack([pt * torch.cos(phi), pt * torch.sin(phi)], -2)
    a = (P[..., 0, :] ** 2 * s2).sum(-1) + soft ** 2       # covariance matrix (a, b; b, c) of the momentum sum
    c = (P[..., 1, :] ** 2 * s2).sum(-1) + soft ** 2
    b = (P[..., 0, :] * P[..., 1, :] * s2).sum(-1)
    det = a * c - b * b
    r = P.sum(-1)
    ix, iy = (c * r[..., 0] - b * r[..., 1]) / det, (a * r[..., 1] - b * r[..., 0]) / det
    d = -s2 * (P[..., 0, :] * ix[..., None] + P[..., 1, :] * iy[..., None])
    chi2 = r[..., 0] * ix + r[..., 1] * iy
    f = (1 + d).clamp(.4, 1.8)
    corrected = torch.stack([pt * f, eta, phi, m * f], -1)
    along = (r[..., 0, None] * torch.cos(phi) + r[..., 1, None] * torch.sin(phi)) / 50 * have
    across = (r[..., 1, None] * torch.cos(phi) - r[..., 0, None] * torch.sin(phi)).abs() / 50 * have
    return corrected, d / s.clamp(min=.03), along, across, chi2, (P, s2, a, b, c, det, d)


def mass_covariance(fit, constants):
    """Variance of the logarithm of the six pair masses after the fit (..., 6), and covariance of the two masses of each pairing (..., 3)."""
    P, s2, a, b, c, det, _ = fit
    i, j = tables(P.device)[:2]
    half = lambda v: .5 * (v[..., i] + v[..., j])
    G = P * s2[..., None, :]
    gx, gy = half(G[..., 0, :]), half(G[..., 1, :])
    form = lambda ux, uy, wx, wy: (ux * (c[..., None] * wx - b[..., None] * wy) + uy * (a[..., None] * wy - b[..., None] * wx)) / det[..., None]
    v = (.25 * (s2[..., i] + s2[..., j]) - form(gx, gy, gx, gy)).clamp(min=1e-4) + constants[4]
    return v, -form(gx[..., 0::2], gy[..., 0::2], gx[..., 1::2], gy[..., 1::2])


def higgs_pulls(y, fit, constants):
    """Deviation of the candidate masses from the Higgs mass after the fit, in units of the uncertainty that the fit leaves; for pairs (..., 6, 3) and, with the correlation, for pairings (..., 3, 5)."""
    v, cv = mass_covariance(fit, constants)
    i, j = tables(y.device)[:2]
    p = vectors(y)
    u = log_mass(p[..., i, :] + p[..., j, :]) - torch.log(constants[0])
    A, B, va, vb, sd = u[..., 0::2], u[..., 1::2], v[..., 0::2], v[..., 1::2], torch.sqrt(v)
    dt = (va * vb - cv ** 2).clamp(min=1e-8)
    chi2 = (A ** 2 * vb + B ** 2 * va - 2 * A * B * cv) / dt
    pairs = torch.stack([(u * 2).clamp(-3, 3), (u / sd).clamp(-6, 6) / 2, sd * 12 - 1], -1)
    pairings = torch.stack([
        torch.sqrt(chi2 + 1e-3).clamp(max=10.) / 2 - 1,
        .5 * torch.log(dt) + 5,
        cv / torch.sqrt(va * vb),
        ((A + B) / torch.sqrt(va + vb + 2 * cv).clamp(min=.02)).clamp(-8, 8) / 3,
        ((A - B).abs() / torch.sqrt(va + vb - 2 * cv).clamp(min=.02)).clamp(max=8.) / 3 - .5], -1)
    return pairs, pairings, p


def features(x, njet, constants):
    """All inputs of the network: jets (10, 8), pairs of jets (45, 9), event (9), Higgs candidates (6, 12), pairings (3, 15), Higgs candidate with one other jet (6, 6, 11), mask of the jets. Constants only shift and scale the inputs to values around 0 to 1."""
    pt, eta, phi, m = x.unbind(-1)
    d, mask = x.device, pt > 0
    have = mask.float()
    p = vectors(x)
    y, correction, along, across, chi2, fit = balance(x, constants)
    pair_pulls, pairing_pulls, py = higgs_pulls(y, fit, constants)

    candidate = torch.zeros_like(pt)
    candidate[..., :4] = 1
    r = torch.log((m / pt.clamp(min=1.)).clamp(min=1e-3))
    jets = torch.stack([(torch.log(pt.clamp(min=1.)) - 4.2) * have, eta / 1.5 * have, (r + 2) * have, candidate, have, correction, along, across], -1)

    i, j = tables(d)[2:4]
    de, dp = eta[..., i] - eta[..., j], wrap(phi[..., i] - phi[..., j])
    dr = torch.sqrt(de * de + dp * dp + 1e-6)
    low, total = torch.minimum(pt[..., i], pt[..., j]), pt[..., i] + pt[..., j]
    q = p[..., i, :] + p[..., j, :]
    mb = log_mass(py[..., i, :] + py[..., j, :]) - torch.log(constants[0])
    pairs = torch.stack([
        torch.log(dr), torch.log(low * dr + 1e-3) - 4, torch.log(low / (total + 1e-3) + 1e-3) + 1,
        log_mass(q) - 4.8, de.abs() - 1, torch.cos(dp), torch.log(torch.sqrt(q[..., 1] ** 2 + q[..., 2] ** 2 + 1e-3)) - 4.8,
        mb, (mb * 8).clamp(-4, 4) / 2], -1) * (mask[..., i] & mask[..., j]).float()[..., None]

    q = p[..., :4, :].sum(-2)
    m4 = torch.sqrt(mass2(q))
    event = torch.stack([
        torch.log(m4) - 6.1, torch.log(torch.sqrt(q[..., 1] ** 2 + q[..., 2] ** 2 + 1e-3) + 5) - 4,
        torch.log(pt[..., :4].sum(-1).clamp(min=1.)) - 5.7, torch.log(pt.sum(-1).clamp(min=1.)) - 5.9, rapidity(q, .999),
        (njet.float() - 5) / 1.5, (have.sum(-1) - 6) / 2, torch.sqrt(chi2 + 1e-3).clamp(max=6.) - 1, log_mass(py[..., :4, :].sum(-2)) - 6.1], -1)

    a, b = tables(d)[:2]
    D = p[..., a, :] + p[..., b, :]
    md, ptd, yd = torch.sqrt(mass2(D)), torch.hypot(D[..., 1], D[..., 2]), rapidity(D)
    de, dp = eta[..., a] - eta[..., b], wrap(phi[..., a] - phi[..., b])
    dr = torch.sqrt(de * de + dp * dp + 1e-6)
    higgs = torch.stack([
        (torch.log(md) - 4.8) * 2, torch.log(ptd + 5) - 4.8, torch.log(dr) - .5, de.abs() - 1, torch.cos(dp),
        torch.minimum(pt[..., a], pt[..., b]) / (pt[..., a] + pt[..., b]).clamp(min=1.) * 4 - 1.4,
        cos_decay(p[..., a, :], D).abs() * 2 - 1, yd / 1.2, ((md / constants[0] - 1) / .12).clamp(-3, 3) / 1.5], -1)
    higgs = torch.cat([higgs, pair_pulls], -1)

    A, B, ma, mb, pa, pb = D[..., 0::2, :], D[..., 1::2, :], md[..., 0::2], md[..., 1::2], ptd[..., 0::2], ptd[..., 1::2]
    leading = pa >= pb
    m1, m2 = torch.where(leading, ma, mb), torch.where(leading, mb, ma)
    distance = lambda u, v: torch.sqrt(((m1 - 1.02 * u) / (.1 * m1)) ** 2 + ((m2 - .98 * v) / (.1 * m2)) ** 2 + 1e-4)       # as in the definition of the signal region (arXiv:2403.20241)
    pairing = torch.stack([
        distance(125, 125).clamp(max=6.) / 2 - 1, distance(91, 91).clamp(max=6.) / 2 - 1,
        (torch.log(m4[..., None] - ma - mb + 250) - 6.1) * 2,         # four-jet mass, corrected for the deviation of both candidates from a mass of 125 GeV
        cos_decay(A, q[..., None, :].expand(A.shape)).abs() * 2 - 1,
        (yd[..., 0::2] - yd[..., 1::2]).abs() - 1, torch.cos(torch.atan2(A[..., 2], A[..., 1]) - torch.atan2(B[..., 2], B[..., 1])),
        torch.log(torch.maximum(pa, pb).clamp(min=1e-3)) - 5, torch.log(torch.minimum(pa, pb) + 10) - 4.6, (m1 + m2) / 60 - 4, (m1 - m2).abs() / 20 - 1], -1)
    pairing = torch.cat([pairing, pairing_pulls], -1)

    e = p[..., 4:, :]
    angle = lambda k: torch.sqrt((eta[..., k, None] - eta[..., None, 4:]) ** 2 + wrap(phi[..., k, None] - phi[..., None, 4:]) ** 2 + 1e-4)
    mass3 = lambda k: torch.sqrt(mass2(p[..., k, None, :] + e[..., None, :, :]))
    ma, mb, da, db = mass3(a), mass3(b), angle(a), angle(b)
    other = torch.stack([
        log_mass(D[..., :, None, :] + e[..., None, :, :]) - 5.6,
        torch.log(torch.minimum(ma, mb)) - 4.5, torch.log(torch.maximum(ma, mb)) - 5.1,
        torch.log(torch.minimum(da, db)), torch.log(torch.maximum(da, db)) - .8,
        (torch.log(pt[..., None, 4:].clamp(min=1.)) - 3.5).expand(ma.shape), (eta[..., None, 4:].abs() / 2).expand(ma.shape)], -1) * mask[..., None, 4:, None].float()
    other = torch.cat([other, higgs[..., :, None, :4].expand(*other.shape[:-1], 4)], -1)
    return jets, pairs, event, higgs, pairing, other, mask


# ---------------------------------------------------------------- layers; x (M, ..., channels)
class Linear(nn.Module):
    def __init__(self, M, i, o):
        super().__init__()
        self.w, self.b = nn.Parameter(torch.empty(M, i, o)), nn.Parameter(torch.zeros(M, 1, o))
        a = 1 / math.sqrt(i)
        with torch.no_grad(): self.w.normal_(0, 1).mul_(.9 * a).clamp_(-3 * a, 3 * a)

    def forward(self, x):
        y = x.reshape(x.shape[0], -1, x.shape[-1])
        return torch.baddbmm(self.b.to(y.dtype), y, self.w.to(y.dtype)).reshape(*x.shape[:-1], -1)


class Norm(nn.Module):
    def __init__(self, M, d):
        super().__init__()
        self.g, self.b = nn.Parameter(torch.ones(M, d)), nn.Parameter(torch.zeros(M, d))

    def forward(self, x):
        v = (self.g.shape[0],) + (1,) * (x.dim() - 2) + (-1,)
        return F.layer_norm(x, x.shape[-1:]) * self.g.view(v) + self.b.view(v)


class MLP(nn.Module):
    def __init__(self, M, dims, drop=0.):
        super().__init__()
        self.l, self.p = nn.ModuleList([Linear(M, a, b) for a, b in zip(dims, dims[1:])]), drop

    def forward(self, x):
        for layer in self.l[:-1]: x = F.dropout(F.gelu(layer(x)), self.p, self.training)
        return self.l[-1](x)


class Block(nn.Module):
    """Self-attention with a bias for every pair of tokens, then a network with two layers. Options, all well-known variants of this layer:
    gated: the second part multiplies its input by a learned gate; cosine: queries and keys are normalised, with a learned scale for every head; quiet: both parts start with output zero;
    skip: probability with which a part is left out for a whole event in training; drop_attention: dropout of the attention weights; pair_values: number of quantities of a jet pair that enter the message between the two jets, besides the bias."""
    def __init__(self, M, d, H, ff, drop, gated=False, cosine=False, quiet=False, skip=0., drop_attention=0., pair_values=0):
        super().__init__()
        self.H, self.p, self.gated, self.skip, self.pa = H, drop, gated, skip, drop_attention
        k = 2 * ff // 3 if gated else ff
        self.n1, self.qkv, self.o = Norm(M, d), Linear(M, d, 3 * d), Linear(M, d, d)
        self.n2, self.f1, self.f2 = Norm(M, d), Linear(M, d, 2 * k if gated else k), Linear(M, k, d)
        self.scale = nn.Parameter(torch.ones(M, 1, H, 1, 1)) if cosine else None
        self.message = Linear(M, H * pair_values, d) if pair_values else None
        with torch.no_grad():
            if quiet: self.o.w.zero_(), self.f2.w.zero_()
            if pair_values: self.message.w.zero_()

    def drop(self, t):
        t = F.dropout(t, self.p, self.training)
        return t if not self.skip else t * F.dropout(torch.ones(*t.shape[:2], 1, 1, device=t.device, dtype=t.dtype), self.skip, self.training)

    def forward(self, x, bias, values=None):               # x (M, B, T, d), bias (M * B, H, T, T), values (M * B, T, T, pair_values)
        M, B, T, d = x.shape
        h, n = d // self.H, M * B * self.H
        q, k, v = self.qkv(self.n1(x)).reshape(M * B, T, 3, self.H, h).permute(2, 0, 3, 1, 4).reshape(3, n, T, h).unbind(0)
        if self.scale is not None:
            q = F.normalize(q.float(), dim=-1).to(v.dtype)
            k = ((F.normalize(k.float(), dim=-1) * h).view(M, B, self.H, T, h) * self.scale).view(n, T, h).to(v.dtype)
        a = torch.baddbmm(bias.reshape(n, T, T).to(q.dtype), q, k.transpose(1, 2), alpha=h ** -.5)
        a = F.dropout(torch.softmax(a.float(), -1).to(v.dtype), self.pa, self.training)
        y = self.o(torch.bmm(a, v).view(M * B, self.H, T, h).transpose(1, 2).reshape(M, B, T, d))
        if self.message is not None: y = y + self.message(torch.einsum('bhij,bijp->bihp', a.view(M * B, self.H, T, T), values.to(a.dtype)).reshape(M, B, T, -1))
        x = x + self.drop(y)
        y = self.f1(self.n2(x))
        if self.gated:
            y, g = y.chunk(2, -1)
            y = F.silu(g) * y
        else: y = F.gelu(y)
        return x + self.drop(self.f2(y))


class PairingNet(nn.Module):
    """Output: logarithm of (prior * density of signal / density of background).
    drop_head: dropout behind the attention (None: as drop); hide: probability with which a token is hidden from the attention in training; sum_pairings: the signal density is a sum over the three pairings, each with its own output (otherwise the pairings are averaged with learned weights before the last layers); scale: factor on all inputs except the seven that describe an other jet next to a Higgs candidate; options: see Block."""
    def __init__(self, M, d=96, H=6, L=4, ff=192, dp=48, h=128, dt=24, drop=.2, drop_head=None, hide=0., sum_pairings=False, scale=1., pair_values=0, constants=(1.,) * 5, **options):
        super().__init__()
        self.M, self.H, self.L, self.hide, self.sum_pairings, self.scale, self.pair_values = M, H, L, hide, sum_pairings, scale, pair_values
        self.register_buffer('constants', torch.tensor(constants).repeat(M, 1))              # result of calibration.py, the same for all networks; saved with the weights
        self.jet, self.event, self.pair = MLP(M, [8, d, d]), MLP(M, [9, d, d]), MLP(M, [9, dp, dp, H * L + pair_values])
        self.blocks = nn.ModuleList([Block(M, d, H, ff, drop, pair_values=pair_values, **options) for _ in range(L)])
        drop = drop if drop_head is None else drop_head
        self.n0 = Norm(M, d)
        self.extra = MLP(M, [11, dt, dt, dt])
        self.cand, self.nc = MLP(M, [12 + 2 * d + dt, h, d], drop), Norm(M, d)
        self.pairing, self.np = MLP(M, [15 + 3 * d + 9, h, d + (not sum_pairings)], drop), Norm(M, d)
        self.n, self.out = Norm(M, 2 * d), MLP(M, [2 * d, h, 1], drop)

    def forward(self, x, njet):                            # x (M, B, 10, 4) or (1, B, 10, 4), njet (M, B) or (1, B) -> (M, B)
        with torch.autocast(x.device.type, enabled=False): inputs = features(x, njet, self.constants[0])
        if len(x) == 1 < self.M: inputs = [t.expand(self.M, *t.shape[1:]) for t in inputs]   # the same events for all networks
        jets, pairs, event, higgs, pairing, other, mask = inputs
        M, B, T, d = self.M, x.shape[1], 11, x.device
        if self.scale != 1: jets, pairs, event, higgs, pairing, other = [self.scale * t for t in (jets, pairs, event, higgs, pairing)] + [torch.cat([other[..., :7], self.scale * other[..., 7:]], -1)]
        seen = mask & (torch.rand(mask.shape, device=d) >= self.hide) if self.hide and self.training else mask
        t = torch.cat([self.event(event)[:, :, None], self.jet(jets)], 2)                    # token 0: event, 1 to 10: jets
        pair = F.pad(self.pair(pairs), (0, 0, 0, 1))[:, :, tables(d)[4].view(-1)].view(M, B, 10, 10, -1)
        pair = F.pad(pair, (0, 0, 1, 0, 1, 0))
        bias = pair[..., :self.L * self.H].masked_fill(~F.pad(seen, (1, 0), value=True)[:, :, None, :, None], -1e4)
        bias = bias.reshape(M * B, T, T, self.L, self.H).permute(3, 0, 4, 1, 2)
        values = pair[..., self.L * self.H:].flatten(0, 1) if self.pair_values else None
        for k, block in enumerate(self.blocks): t = block(t, bias[k], values)
        t = self.n0(t)
        u, v = t[:, :, 1 + tables(d)[0]], t[:, :, 1 + tables(d)[1]]                          # the two jets of each Higgs candidate
        r = self.extra(other)
        r = (r * mask[:, :, None, 4:, None].to(r.dtype)).sum(3) / 2                         # sum over the other jets
        c = self.nc(self.cand(torch.cat([higgs, u + v, u * v, r], -1)))
        a, b = c[:, :, 0::2], c[:, :, 1::2]                                                 # the two Higgs candidates of each pairing
        q = self.pairing(torch.cat([pairing, a + b, a * b, (a - b).abs(), event[:, :, None].expand(-1, -1, 3, -1)], -1))
        if self.sum_pairings: return torch.logsumexp(self.out(self.n(torch.cat([t[:, :, :1].expand(-1, -1, 3, -1), self.np(q)], -1)))[..., 0].float(), 2)
        w = torch.softmax(q[..., -1:].float(), 2).to(q.dtype)
        return self.out(self.n(torch.cat([t[:, :, 0], (w * self.np(q[..., :-1])).sum(2)], -1)))[..., 0]


def members(net, which):
    """Copy of an ensemble that holds only the selected networks."""
    new = copy.deepcopy(net)
    for p in [*new.parameters(), *new.buffers()]: p.data, p.grad = p.data[which].clone(), None
    for m in new.modules():
        if hasattr(m, 'M'): m.M = len(which)
    return new
