"""Networks for the anomaly score. Input: raw float32 [N,57]; everything (cleaning, features) is inside the graph.

Only relative azimuths enter (phi of an object minus phi of another object or of MET), so the absolute azimuth, a nuisance
variable of the task (section 6), cannot influence the score. Pseudorapidities enter as |eta| and |delta eta|.
Two evaluation modes with identical arithmetic: sparse (training: only occupied objects/pairs are computed) and dense
(ONNX export: masked tensors, whitelisted operators only).
"""
import math

import torch
import torch.nn as nn

LJ = 1.2      # overlap cleaning, see data.lepton_jet_mask
BIG = 6.0     # stands for "no such neighbour" in dR


def wrap(d):
    return d - 2 * math.pi * torch.round(d / (2 * math.pi))


def lsafe(x, lo=1e-6):
    return torch.log(torch.clamp(x, min=lo))


class Pre(nn.Module):
    """Raw event -> object, pair and event features (all invariant under rotation in phi and reflection in eta)."""

    def __init__(self, clean=True, graph=False):
        super().__init__()
        self.clean, self.graph = clean, graph
        iu = [(i, j) for i in range(8) for j in range(i + 1, 8)]
        self.register_buffer("pi", torch.tensor([p[0] for p in iu]), persistent=False)
        self.register_buffer("pj", torch.tensor([p[1] for p in iu]), persistent=False)
        ju = [(i, j) for i in range(6) for j in range(i + 1, 6)]          # first six jet slots (cleaned copies are masked)
        self.register_buffer("ji", torch.tensor([p[0] for p in ju]), persistent=False)
        self.register_buffer("jj", torch.tensor([p[1] for p in ju]), persistent=False)
        self.register_buffer("pij", self.pi * 8 + self.pj, persistent=False)
        self.register_buffer("jij", self.ji * 10 + self.jj, persistent=False)
        self.register_buffer("ismu", torch.tensor([0.0] * 4 + [1.0] * 4), persistent=False)
        self.register_buffer("eye", torch.eye(8), persistent=False)
        self.register_buffer("eyj", torch.eye(10), persistent=False)
        self.register_buffer("one8", torch.ones(1, 8), persistent=False)
        self.register_buffer("one10", torch.ones(1, 10), persistent=False)

    def forward(self, x):
        met, mphi = torch.clamp(x[:, 0], 0.5, 2000.0), x[:, 2]
        lp, le, lf = x[:, 3:27:3], x[:, 4:27:3], x[:, 5:27:3]
        jp, je, jf = x[:, 27::3], x[:, 28::3], x[:, 29::3]
        lm = (lp > 0).float()
        de, dp = le[:, :, None] - je[:, None, :], wrap(lf[:, :, None] - jf[:, None, :])
        r2 = de * de + dp * dp                                              # [B,8,10]
        jm = (jp > 0).float()
        if self.clean:
            near = ((r2 < 0.01).float()) * lm[:, :, None]
            lsum = (near * lp[:, :, None]).sum(1)
            jm = jm * (1.0 - (jp < LJ * lsum).float())
        lp, jp = torch.clamp(lp, 0.0, 1000.0), torch.clamp(jp, 0.0, 2000.0) * jm
        # lepton - jet
        ok = lm[:, :, None] * jm[:, None, :]
        dlj = torch.sqrt(r2 * ok + BIG * BIG * (1 - ok))                      # dR, BIG if the pair does not exist
        in4 = (dlj < 0.4).float()
        lj_min = dlj.amin(2)                                                # lepton -> nearest jet
        lj_pt = (in4 * jp[:, None, :]).sum(2)                               # jet pT around the lepton
        jl_n = in4.sum(1)                                                   # leptons inside the jet
        jl_pt = (in4 * lp[:, :, None]).sum(1)
        # lepton - lepton
        dell, dpll = le[:, :, None] - le[:, None, :], wrap(lf[:, :, None] - lf[:, None, :])
        r2l = dell * dell + dpll * dpll
        okl = lm[:, :, None] * lm[:, None, :] * (1 - self.eye)
        dll = torch.sqrt(r2l * okl + BIG * BIG * (1 - okl) + 1e-12)
        ll_min = dll.amin(2)
        ll_pt = ((dll < 0.4).float() * lp[:, None, :]).sum(2)
        # jet - jet (nearest)
        dejj, dpjj = je[:, :, None] - je[:, None, :], wrap(jf[:, :, None] - jf[:, None, :])
        okj = jm[:, :, None] * jm[:, None, :] * (1 - self.eyj)
        djj = torch.sqrt((dejj * dejj + dpjj * dpjj) * okj + BIG * BIG * (1 - okj) + 1e-12)
        jj_min = djj.amin(2)
        # MET relations
        cl, cj = torch.cos(lf - mphi[:, None]), torch.cos(jf - mphi[:, None])
        shl = torch.sin(0.5 * wrap(lf - mphi[:, None]))                      # 1 - cos(d) = 2 sin^2(d/2), stable for small d
        mtl = torch.sqrt(4 * lp * met[:, None] * shl * shl + 1e-6)
        lmet = torch.log(met / 20)
        l1 = lp.amax(1, keepdim=True)
        lt, ht = (lp * lm).sum(1), jp.sum(1)
        # vector sum of everything visible and of visible + MET (transverse balance)
        vx = (lp * lm * torch.cos(lf - mphi[:, None])).sum(1) + (jp * torch.cos(jf - mphi[:, None])).sum(1)
        vy = (lp * lm * torch.sin(lf - mphi[:, None])).sum(1) + (jp * torch.sin(jf - mphi[:, None])).sum(1)
        vis = torch.sqrt(vx * vx + vy * vy + 1e-6)
        bal = torch.sqrt((vx + met) * (vx + met) + vy * vy + 1e-6)
        ex = lambda t: t[:, None] * self.one8                              # broadcast without Expand/ConstantOfShape
        fl = torch.stack([lsafe(lp / 20, 0.05), le.abs(), self.ismu * (lp * 0 + 1), torch.log(lj_min + 0.02),
                          torch.log(1 + lj_pt / torch.clamp(lp, min=1.0)), torch.log(ll_min + 0.003),
                          torch.log(1 + ll_pt / torch.clamp(lp, min=1.0)), cl, torch.log(1 + mtl / 20), ex(lmet),
                          lsafe(lp / torch.clamp(l1, min=1.0), 1e-3), (lj_min < 0.4).float(), (ll_min < 0.4).float()], 2)
        ex = lambda t: t[:, None] * self.one10
        fj = torch.stack([lsafe(jp / 30, 0.05), je.abs(), torch.log(jj_min + 0.1), jl_n,
                          torch.log(1 + 10 * jl_pt / torch.clamp(jp, min=1.0)), cj, ex(lmet), ex(torch.log(1 + ht / 50)),
                          ex(torch.log(1 + lt / 50))], 2)
        # lepton pairs
        pi, pj = self.pi, self.pj
        a, b = lp[:, pi], lp[:, pj]
        dea, dpa = dell.flatten(1)[:, self.pij].abs(), dpll.flatten(1)[:, self.pij].abs()
        sh = 0.5 * (torch.exp(0.5 * dea.clamp(max=20.0)) - torch.exp(-0.5 * dea))   # clamp: finite for any input
        si = torch.sin(0.5 * dpa)
        m = torch.sqrt(4 * a * b * (sh * sh + si * si) + 1e-6)               # 2 pT pT (cosh - cos), stable at small angles
        mu, one = self.ismu, m * 0 + 1
        sf = (mu[pi] * mu[pj] + (1 - mu[pi]) * (1 - mu[pj])) * one
        mm = mu[pi] * mu[pj] * one
        drp = torch.log(torch.sqrt(dea * dea + dpa * dpa) + 0.003)
        ci = torch.cos(0.5 * dpa)
        ptll = torch.sqrt((a - b) * (a - b) + 4 * a * b * ci * ci + 1e-6)     # |pa + pb|; this form cannot become negative
        z = (m - 91.0)
        fp = torch.stack([torch.log(1 + m / 5), torch.exp(-z * z / 18), torch.exp(-z * z / 128), sf, mm, drp, dea, dpa,
                          lsafe(torch.maximum(a, b) / 20, 0.05), lsafe(torch.minimum(a, b) / 20, 0.05),
                          torch.log(1 + ptll / 20), torch.minimum(lj_min[:, pi], torch.tensor(1.0)),
                          torch.minimum(lj_min[:, pj], torch.tensor(1.0)), lmet[:, None] * one], 2)
        pm = lm[:, pi] * lm[:, pj]
        # jet pairs
        ji, jj = self.ji, self.jj
        a, b = jp[:, ji], jp[:, jj]
        dea, dpa = dejj.flatten(1)[:, self.jij].abs(), dpjj.flatten(1)[:, self.jij].abs()
        sh = 0.5 * (torch.exp(0.5 * dea.clamp(max=20.0)) - torch.exp(-0.5 * dea))   # clamp: finite for any input
        si = torch.sin(0.5 * dpa)
        mjj = torch.sqrt(4 * a * b * (sh * sh + si * si) + 1e-6)
        fjj = torch.stack([torch.log(1 + mjj / 20), dea, dpa, lsafe(a / 30, 0.05), lsafe(b / 30, 0.05), lmet[:, None] * (a * 0 + 1)], 2)
        jjm = jm[:, ji] * jm[:, jj]
        ne, nm, nj = lm[:, :4].sum(1), lm[:, 4:].sum(1), jm.sum(1)
        iso = lm * (lj_min > 0.4).float() * (ll_min > 0.2).float()
        nie, nim = iso[:, :4].sum(1), iso[:, 4:].sum(1)
        st = lambda n, ks: [(n > k - 0.5).float() for k in ks]              # thermometer codes
        fe = torch.stack([lmet, torch.log(1 + ht / 50), torch.log(1 + lt / 50), torch.log(1 + vis / 20), torch.log(1 + bal / 20),
                          torch.log(1 + jp.amax(1) / 30), torch.log(1 + l1[:, 0] / 20)] + st(ne, (1, 2, 3, 4)) + st(nm, (1, 2, 3, 4))
                         + st(nj, (1, 2, 3, 4, 5, 6, 7, 8)) + st(ne + nm, (2, 3, 4, 5)) + st(nie, (1, 2, 3)) + st(nim, (1, 2, 3))
                         + st(nie + nim, (2, 3, 4)), 1)
        out = {"l": (fl, lm), "j": (fj, jm), "p": (fp, pm), "q": (fjj, jjm)}
        if self.graph:
            def kin(pa, pb, d, f, m0):
                a, b = pa[:, :, None], pb[:, None, :]
                sh = 0.5 * (torch.exp(0.5 * d.abs().clamp(max=20.0)) - torch.exp(-0.5 * d.abs()))
                si = torch.sin(0.5 * f)
                m = torch.sqrt(4 * a * b * (sh * sh + si * si) + 1e-6)
                return m, [torch.log(1 + m / m0), torch.log(torch.sqrt(d * d + f * f + 1e-12) + 0.003), d.abs(), f.abs(),
                           lsafe(torch.clamp(b, min=1.0) / torch.clamp(a, min=1.0)), torch.log(1 + torch.sqrt(
                               torch.clamp(a * a + b * b + 2 * a * b * torch.cos(f), min=0.0) + 1e-6) / 20)]
            m, k = kin(lp, lp, dell, dpll, 5.0)
            z = m - 91.0
            sf2 = (mu[:, None] * mu[None] + (1 - mu[:, None]) * (1 - mu[None])) * (m * 0 + 1)
            out["ll"] = (torch.stack(k + [torch.exp(-z * z / 18), torch.exp(-z * z / 128), sf2,
                                          mu[:, None] * mu[None] * (m * 0 + 1)], 3), okl)
            out["lj"] = (torch.stack(kin(lp, jp, de, dp, 20.0)[1], 3), ok)
            out["jj"] = (torch.stack(kin(jp, jp, dejj, dpjj, 20.0)[1], 3), okj)
        return out, fe


def mlp(d, act=nn.SiLU):
    m = []
    for i, (a, b) in enumerate(zip(d[:-1], d[1:])):
        m.append(nn.Linear(a, b))
        if i < len(d) - 2:
            m.append(act())
    return nn.Sequential(*m)


class Norm(nn.Module):
    """Fixed standardisation, fitted once on a training sample."""

    def __init__(self, n):
        super().__init__()
        self.register_buffer("m", torch.zeros(n))
        self.register_buffer("s", torch.ones(n))

    def fit(self, x):
        self.m.copy_(x.mean(0))
        self.s.copy_(x.std(0) + 1e-2)

    def forward(self, x):
        return torch.clamp((x - self.m) / self.s, -8.0, 8.0)


# inputs kept in the "composition" view: kinds, counts, pT, |eta|, scalar sums and |MET|, but no relation between objects
COMP = {"l": (0, 1, 2, 9, 10), "j": (0, 1, 6, 7, 8), "e": (0, 1, 2, 5, 6) + tuple(range(7, 27))}


class SetNet(nn.Module):
    """C1: deep sets over leptons, jets, lepton pairs and jet pairs (engineered neighbourhood features) + event MLP."""

    def __init__(self, n_out, d=32, h=48, top=(128, 64), clean=True, view="full", use="ljpq", **kw):
        super().__init__()
        self.pre = Pre(clean)
        with torch.no_grad():
            f, fe = self.pre(torch.zeros(2, 57))
        self.view = view
        self.keys = [k for k in f if k in use and (view == "full" or k in "lj")]
        if view == "comp":
            for k in ("l", "j", "e"):
                n = fe.shape[1] if k == "e" else f[k][0].shape[-1]
                self.register_buffer("use_" + k, torch.tensor([1.0 if i in COMP[k] else 0.0 for i in range(n)]))
        self.norm = nn.ModuleDict({k: Norm(f[k][0].shape[-1]) for k in self.keys})
        self.nete = Norm(fe.shape[1])
        self.phi = nn.ModuleDict({k: mlp([f[k][0].shape[-1], h, h, d]) for k in self.keys})
        self.rho = mlp([fe.shape[1] + d * len(self.keys), *top, n_out])

    def fit_norm(self, store):
        for k in self.keys:
            self.norm[k].fit(store.v[k])
        self.nete.fit(store.fe)

    def _in(self, k, z):
        z = self.nete(z) if k == "e" else self.norm[k](z)
        return z * getattr(self, "use_" + k) if self.view == "comp" else z

    def sparse(self, batch):
        f, fe = batch
        out = [self._in("e", fe)]
        for k in self.keys:
            z, own = f[k]
            h = self.phi[k](self._in(k, z))
            out.append(torch.zeros(len(fe), h.shape[1]).index_add(0, own, h))
        return self.rho(torch.cat(out, 1))

    def forward(self, x):
        """Dense evaluation from raw events (this is what is exported to ONNX)."""
        return self.dense(*self.pre(x))

    def dense(self, f, fe):
        out = [self._in("e", fe)]
        for k in self.keys:
            z, m = f[k]
            out.append((self.phi[k](self._in(k, z)) * m[..., None]).sum(1))
        return self.rho(torch.cat(out, 1))


class MPNet(nn.Module):
    """C2: message passing between leptons and jets (heterogeneous, all ordered pairs) + event MLP."""

    def __init__(self, n_out, d=32, h=48, rounds=2, top=(128, 64), clean=True, **kw):
        super().__init__()
        self.pre = Pre(clean, graph=True)
        with torch.no_grad():
            f, fe = self.pre(torch.zeros(2, 57))
        self.keys = ["l", "j", "ll", "lj", "jj"]
        w = {k: f[k][0].shape[-1] for k in self.keys}
        self.norm = nn.ModuleDict({k: Norm(w[k]) for k in self.keys})
        self.nete = Norm(fe.shape[1])
        self.d, self.rounds = d, rounds
        self.enc = nn.ModuleDict({"l": mlp([w["l"], h, d]), "j": mlp([w["j"], h, d])})
        self.msg = nn.ModuleList([nn.ModuleDict({"ll": mlp([2 * d + w["ll"], h, d]), "lj": mlp([2 * d + w["lj"], h, 2 * d]),
                                                 "jj": mlp([2 * d + w["jj"], h, d])}) for _ in range(rounds)])
        self.upd = nn.ModuleList([nn.ModuleDict({"l": mlp([3 * d, h, d]), "j": mlp([3 * d, h, d])}) for _ in range(rounds)])
        self.rho = mlp([fe.shape[1] + 3 * d, *top, n_out])

    fit_norm = SetNet.fit_norm

    def sparse(self, batch):
        f, fe = batch
        n = len(fe)
        hl, hj = self.enc["l"](self.norm["l"](f["l"][0])), self.enc["j"](self.norm["j"](f["j"][0]))
        e = {k: self.norm[k](f[k][0]) for k in ("ll", "lj", "jj")}
        ix = {k: f[k][2:] for k in e}
        z = lambda m: torch.zeros(m, self.d)
        for t in range(self.rounds):
            M = self.msg[t]
            a, b = ix["ll"]
            ml = z(len(hl)).index_add(0, a, M["ll"](torch.cat([hl[a], hl[b], e["ll"]], 1)))
            a, b = ix["lj"]
            v = M["lj"](torch.cat([hl[a], hj[b], e["lj"]], 1))
            mlj = z(len(hl)).index_add(0, a, v[:, :self.d])
            mjl = z(len(hj)).index_add(0, b, v[:, self.d:])
            a, b = ix["jj"]
            mj = z(len(hj)).index_add(0, a, M["jj"](torch.cat([hj[a], hj[b], e["jj"]], 1)))
            hl = hl + self.upd[t]["l"](torch.cat([hl, ml, mlj], 1))
            hj = hj + self.upd[t]["j"](torch.cat([hj, mjl, mj], 1))
        mu = (f["l"][0][:, 2:3] > 0.5).float()                                # flavour flag of the lepton
        o = f["l"][1]
        out = [self.nete(fe), z(n).index_add(0, o, hl * (1 - mu)), z(n).index_add(0, o, hl * mu),
               z(n).index_add(0, f["j"][1], hj)]
        return self.rho(torch.cat(out, 1))

    def forward(self, x):
        f, fe = self.pre(x)
        hl, hj = self.enc["l"](self.norm["l"](f["l"][0])), self.enc["j"](self.norm["j"](f["j"][0]))
        e = {k: self.norm[k](f[k][0]) for k in ("ll", "lj", "jj")}
        d = self.d

        def pair(a, b, ek, na, nb):
            return torch.cat([a[:, :, None] * torch.ones(1, 1, nb, 1), b[:, None] * torch.ones(1, na, 1, 1), ek], 3)
        for t in range(self.rounds):
            M = self.msg[t]
            ml = (M["ll"](pair(hl, hl, e["ll"], 8, 8)) * f["ll"][1][..., None]).sum(2)
            v = M["lj"](pair(hl, hj, e["lj"], 8, 10)) * f["lj"][1][..., None]
            mlj, mjl = v[..., :d].sum(2), v[..., d:].sum(1)
            mj = (M["jj"](pair(hj, hj, e["jj"], 10, 10)) * f["jj"][1][..., None]).sum(2)
            hl = hl + self.upd[t]["l"](torch.cat([hl, ml, mlj], 2))
            hj = hj + self.upd[t]["j"](torch.cat([hj, mjl, mj], 2))
        lm = f["l"][1][..., None]
        out = [self.nete(fe), (hl * lm)[:, :4].sum(1), (hl * lm)[:, 4:].sum(1), (hj * f["j"][1][..., None]).sum(1)]
        return self.rho(torch.cat(out, 1))
