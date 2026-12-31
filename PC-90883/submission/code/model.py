"""Flavour tagger: a transformer over the particles of one event, steered by physics features of every pair and of every triple of particles.

Tokens: the event (missing momentum), the tracks, the photon clusters, and candidates for pi0 -> gamma gamma and K_S -> pi+ pi-. Every pair of tokens has a
state, made from its invariant masses, angles and vertex, that is updated from layer to layer. The network sees charges only as products of two
charges, and its output is a sum over the tracks of charge times a weight: it changes its sign exactly when the ten charge columns are flipped."""
import math

import torch
import torch.nn as nn
import torch.nn.functional as F

RES = ((0.135, 0.4976, 0.548, 0.775, 1.8648, 3.0969), (0.892, 1.43, 1.8648, 1.8697), (0.892, 1.43, 1.8648, 1.8697), (1.0195, 1.8648, 1.9683),
       (1.1157, 2.2865), (1.1157, 2.2865), (0.0, 3.0969, 3.6861))       # known masses (GeV) near which each hypothesis of data.HYP is resolved finely


def knots(lines, lo=0.0, hi=5.4):
    """Knots of a piecewise-linear function of the mass: a coarse grid, and a fine one (4 MeV near the line) around known resonances."""
    k = [i * 0.15 for i in range(int(hi / 0.15) + 1)]
    for m in lines:
        k = [x for x in k if abs(x - m) > 0.05] + [m + s * d for d in (0, .004, .008, .014, .025, .05) for s in (-1, 1)]
    return torch.tensor(sorted({round(x, 4) for x in k if lo <= x <= hi}))


class Knots(nn.Module):
    """Learned piecewise-linear embedding of several numbers at once: hat functions on fixed knots, then one matrix product."""

    def __init__(self, at, dim):
        super().__init__()
        left, mid, right, which = [], [], [], []
        for i, a in enumerate(at):
            left.append(torch.cat([a[:1] - 1, a[:-1]]))
            mid.append(a)
            right.append(torch.cat([a[1:], a[-1:] + 1]))
            which.append(torch.full((len(a),), i))
        for n, x in (("left", left), ("mid", mid), ("right", right), ("which", which)):
            self.register_buffer(n, torch.cat(x), persistent=False)
        self.register_buffer("lo", torch.stack([a[0] for a in at]), persistent=False)
        self.register_buffer("hi", torch.stack([a[-1] for a in at]), persistent=False)
        self.lin = nn.Linear(len(self.mid), dim, bias=False)

    def forward(self, x):
        with torch.no_grad(), torch.autocast(x.device.type, enabled=False):
            x = torch.minimum(torch.maximum(x, self.lo), self.hi)[..., self.which]
            h = torch.minimum((x - self.left) / (self.mid - self.left), (self.right - x) / (self.right - self.mid)).clamp(min=0)
        return self.lin(h)


class PairEmbed(nn.Module):
    """First state of a pair, from its masses, its other features, the types of the two tokens and their embeddings. All of these meet in a space of
    w dimensions; a gated layer combines them (for example: this mass, a kaon, opposite charges) and the result is reduced to the cz numbers of the state."""

    def __init__(self, npair, kinds, w, cz):
        super().__init__()
        self.kinds = kinds
        self.mass = Knots([knots(r) for r in RES], w)
        self.cont = nn.Linear(npair, w)
        self.kindz = nn.Linear(kinds ** 2, w, bias=False)
        self.z1, self.z2, self.z3, self.zs, self.zn = nn.LayerNorm(w), nn.Linear(w, 2 * w), nn.Linear(w, cz), nn.Linear(w, cz), nn.LayerNorm(cz)

    def forward(self, fp, kind, M, xi, xj):
        pk = F.one_hot(kind[:, :, None] * self.kinds + kind[:, None], self.kinds ** 2).to(fp.dtype)
        u = self.z1(self.cont(fp) + self.kindz(pk) + self.mass(M) + xi[:, :, None] + xj[:, None])
        a, b = self.z2(u).chunk(2, -1)
        return self.zn(self.zs(u) + self.z3(F.silu(a) * b))


class Triples(nn.Module):
    """Three-body masses -> an update of the pair state: sum over k of gate(i, k) * gate(j, k) * f(m_ijk)."""

    def __init__(self, cz, ct, features=33):
        super().__init__()
        self.mass = nn.Linear(features, ct)
        self.n1, self.ab = nn.LayerNorm(cz), nn.Linear(cz, 2 * ct)
        self.n2, self.o1 = nn.LayerNorm(ct), nn.Linear(ct, cz)

    def forward(self, z, m3, real):
        """real (B, n): particles, not the event token and not padding."""
        n = z.shape[1]
        pair = (real[:, :, None] & real[:, None] & ~torch.eye(n, dtype=torch.bool, device=z.device))[..., None]
        a, b = (torch.sigmoid(self.ab(self.n1(z))) * pair).chunk(2, -1)
        t = (a[:, :, None] * b[:, None] * self.mass(m3)).sum(3)      # a[i, k] b[j, k]
        return z + self.o1(self.n2(t)) * pair


class PairUpdate(nn.Module):
    """New state of the pair (i, j) from the products over a third token k (a decay to three particles needs all its pairs), and a feed-forward
    step that also sees the current states of both tokens."""

    def __init__(self, d, cz, ct, drop):
        super().__init__()
        self.n1, self.n2, self.n3 = nn.LayerNorm(cz), nn.LayerNorm(ct), nn.LayerNorm(cz)
        self.ab, self.gate, self.o1 = nn.Linear(cz, 2 * ct), nn.Linear(cz, ct), nn.Linear(ct, cz)
        self.nx, self.xi, self.xj = nn.LayerNorm(d), nn.Linear(d, 2 * cz, bias=False), nn.Linear(d, 2 * cz, bias=False)
        self.f1, self.f2 = nn.Linear(cz, 2 * cz), nn.Linear(2 * cz, cz)
        self.p = drop

    def forward(self, x, z, pair):
        """pair (B, n, n, 1): 1 where both tokens are real."""
        u = self.n1(z)
        n = z.shape[1]
        a, b = F.pad((self.ab(u) * pair).permute(0, 3, 1, 2), (0, n % 2, 0, n % 2)).chunk(2, 1)       # a row and a column of zeros: products of odd size are several times slower
        t = (a @ b)[..., :n, :n].permute(0, 2, 3, 1) / 3
        z = z + F.dropout(self.o1(self.n2(t) * torch.sigmoid(self.gate(u))), self.p, self.training)
        h = self.nx(x)
        t = self.f1(self.n3(z)) + self.xi(h)[:, :, None] + self.xj(h)[:, None]
        return z + F.dropout(self.f2(F.silu(t)), self.p, self.training)


class Block(nn.Module):
    """Pre-norm transformer block. The pair states add to the attention logits and, weighted by the attention, to the update."""

    def __init__(self, d, heads, cz, ff, drop, edge):
        super().__init__()
        self.h, self.dk, self.p = heads, d // heads, drop
        self.n1, self.n2 = nn.LayerNorm(d), nn.LayerNorm(d)
        self.qkv = nn.Linear(d, 3 * d, bias=False)
        self.out = nn.Linear(d, d)
        self.bias = nn.Linear(cz, heads) if cz else None
        self.ev = nn.Linear(cz, edge) if cz else None
        self.eo = nn.Linear(edge * heads, d) if cz else None
        self.f1, self.f2 = nn.Linear(d, 2 * ff), nn.Linear(ff, d)

    def forward(self, x, z, block, qq=None):
        """qq (B, 1, n, n): products of the two charges. With it, half of the heads carry messages with this relative sign."""
        B, n, d = x.shape
        q, k, v = self.qkv(self.n1(x)).view(B, n, 3, self.h, self.dk).permute(2, 0, 3, 1, 4)
        a = q @ k.transpose(-1, -2) / math.sqrt(self.dk)
        if z is not None:
            a = a + self.bias(z).permute(0, 3, 1, 2)
        a = F.dropout(a.masked_fill(block, -1e4).softmax(-1), self.p, self.training)
        if qq is not None:
            a = torch.cat([a[:, :self.h // 2], a[:, self.h // 2:] * qq], 1)
        o = self.out((a @ v).transpose(1, 2).reshape(B, n, d))
        if z is not None:                                   # sum over j of a[h, i, j] * e[i, j]
            o = o + self.eo((a.permute(0, 2, 1, 3) @ self.ev(z)).reshape(B, n, -1))
        x = x + F.dropout(o, self.p, self.training)
        g, h = self.f1(self.n2(x)).chunk(2, -1)
        return x + F.dropout(self.f2(F.silu(g) * h), self.p, self.training)


class Tagger(nn.Module):
    def __init__(self, cfg, nx, npair):
        """nx: number of token features, npair: number of pair features besides the masses. Settings: train.DEFAULT. The method has all parts; `pairs`, `three`,
        `tri`, `odd` and `aux` can be switched off for the ablation."""
        super().__init__()
        self.cfg = cfg
        d, L = cfg["d"], cfg["layers"]
        cz = cfg["cz"] if cfg["pairs"] else 0
        self.e1, self.en, self.e2 = nn.Linear(nx, 2 * d), nn.LayerNorm(2 * d), nn.Linear(2 * d, d)
        self.pe = PairEmbed(npair, 5 if cfg["comp"] else 3, cfg["wide"], cz) if cz else None
        self.xz = nn.ModuleList([nn.Linear(d, cfg["wide"], bias=False) for _ in range(2)]) if cz else None
        self.three = Triples(cz, cfg["three"]) if cz and cfg["three"] else None
        self.ups = nn.ModuleList([PairUpdate(d, cz, cfg["tri"], cfg["drop"]) for _ in range(L - 1)]) if cz and cfg["tri"] else None
        self.blocks = nn.ModuleList([Block(d, cfg["heads"], cz, int(d * 8 / 3) // 8 * 8, cfg["drop"], cfg["edge"]) for _ in range(L)])
        self.norm = nn.LayerNorm(d)
        self.h1, self.h2 = nn.Linear((3 if cfg["odd"] else 2) * d, d), nn.Linear(d, 1)
        if cfg["aux"]:                                      # training only: identification and charge of hidden tracks
            self.aid, self.au, self.av, self.az = nn.Linear(d, 5), nn.Linear(d, 32), nn.Linear(d, 32), nn.Linear(cz, 1) if cz else None
        for m in self.modules():
            if isinstance(m, nn.Linear):
                nn.init.trunc_normal_(m.weight, std=0.02)
                if m.bias is not None:
                    nn.init.zeros_(m.bias)
        small = 0.02 / math.sqrt(2 * L)                     # smaller residual updates in deep networks
        for b in self.blocks:
            for m in (b.out, b.f2):
                nn.init.trunc_normal_(m.weight, std=small)
        if self.three is not None:
            nn.init.trunc_normal_(self.three.mass.weight, std=0.3)
        for b in self.ups or []:
            for m in (b.o1, b.f2):
                nn.init.trunc_normal_(m.weight, std=small)
        nn.init.trunc_normal_(self.e1.weight, std=0.1)
        if cz:
            nn.init.trunc_normal_(self.pe.mass.lin.weight, std=0.3)
            nn.init.trunc_normal_(self.pe.cont.weight, std=0.1)
            nn.init.trunc_normal_(self.pe.kindz.weight, std=0.3)
        nn.init.zeros_(self.h2.weight)

    def readout(self, x, m, q):
        """Sum over the tracks of charge times a weight; the weight sees the track, the event token and the mean of all particles."""
        mean = x[:, 1:].sum(1) / m[:, 1:].sum(1).clamp(min=1)
        x = torch.cat([x, torch.cat([x[:, 0], mean], -1)[:, None].expand(-1, x.shape[1], -1)], -1)
        return (self.h2(F.dropout(F.silu(self.h1(x)), self.cfg["drop"], self.training))[..., 0].float() * q).sum(1)

    def hidden(self, x, z, q, target):
        """Loss for the hidden identifications (cross entropy) and charges (sum over the other tracks of their charge times a weight)."""
        hp, ids, hq, s = target
        lp = F.log_softmax(self.aid(x).float(), -1)
        l1 = -((ids * lp).sum(-1) * hp).sum() / hp.sum().clamp(min=1)
        w = (self.au(x) @ self.av(x).transpose(1, 2)).float() / 32 ** 0.5
        if z is not None:
            w = w + self.az(z)[..., 0].float()
        l2 = (F.softplus(-s * (w * q[:, None]).sum(-1)) * hq).sum() / hq.sum().clamp(min=1)
        return l1 + l2

    def forward(self, x, kind, mask, fp=None, M=None, m3=None, q=None, target=None):
        """Tokens x (B, n, nx) of the types kind, pair features fp and masses M, three-body features m3, charges q; target: what is hidden (training only).
        Returns the logit of the flavour, and with a target also the loss for the hidden quantities."""
        x = self.e2(self.en(F.silu(self.e1(x))))
        z = None
        if self.pe is not None:
            z = self.pe(fp, kind, M, *(f(x) for f in self.xz))
            if self.three is not None:
                z = self.three(z, m3, mask & (kind > 0))
        block = ~mask[:, None, None]
        pair = (mask[:, :, None] & mask[:, None])[..., None].to(x.dtype)
        qq = (q[:, None, :, None] * q[:, None, None]).to(x.dtype) if self.cfg["odd"] else None
        for i, b in enumerate(self.blocks):
            x = b(x, z, block, qq)
            if self.ups is not None and i < len(self.ups):
                z = self.ups[i](x, z, pair)
        m = mask[..., None]
        x = self.norm(x) * m
        if self.cfg["odd"]:
            out = self.readout(x, m, q)
        else:
            x0 = torch.cat([x[:, 0], x[:, 1:].sum(1) / m[:, 1:].sum(1).clamp(min=1)], -1)
            out = self.h2(F.dropout(F.silu(self.h1(x0)), self.cfg["drop"], self.training)).float()[:, 0]
        return out if target is None else (out, self.hidden(x, z, q, target))
