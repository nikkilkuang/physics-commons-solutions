"""Test version of the generator: new lepton pairs closer than dR 0.4 are kept, with the merged jet that the jet algorithm would build."""
import sys;sys.path.insert(0,'/workspace/code')
import torch, math, data, synth
from synth import *
class Synth5(synth.Synth):
    only_pairs=False      # keep only events with at least one new close pair (for tests)
    def finish(self, soft, pt, eta, phi, kind, origin, jets_only=False):
        n, m = pt.shape
        on, jet = kind > 0, kind == 3
        lep = on & ~jet
        d = dr2(eta, phi, eta, phi)
        new = (d < 0.16) & (origin[:, :, None] != origin[:, None]) & on[:, :, None] & on[:, None]
        if jets_only:
            clash = (new & jet[:, :, None] & jet[:, None]).any(2).any(1); pair = torch.zeros_like(new)
        else:
            ll = new & lep[:, :, None] & lep[:, None]
            inj = ((d < 0.16) & jet[:, None] & on[:, :, None]).any(2) & lep           # leptons with a jet in their cone
            pair = ll
            bad = (ll.sum(2) > 1) | (ll.any(2) & inj)                                   # clusters of three, or a pair at a jet: not modelled
            clash = (new & ~ll).any(2).any(1) | bad.any(1)
        lead = torch.where(lep, pt, torch.zeros(())).max(1).values
        ok = ~clash & (lead >= LEPTON_FILTER)
        if self.only_pairs: ok &= pair.any(2).any(1)
        soft, pt, eta, phi, kind, pair = soft[ok], pt[ok], eta[ok], phi[ok], kind[ok], pair[ok]
        n = len(pt)
        up = pair & torch.triu(torch.ones(m, m, dtype=torch.bool), 1)
        e, i, j = torch.where(up)
        if len(e):
            pi, pj = pt[e, i], pt[e, j]; s = pi + pj; w = pj / s
            jeta, jphi = eta[e, i] + w * (eta[e, j] - eta[e, i]), wrap(phi[e, i] + w * wrap(phi[e, j] - phi[e, i]))
            # last lepton in slot order (electrons then muons, each pT-ordered): jets within 0.05 of it are not stored
            key = torch.where(kind == 2, 2.0, torch.where(kind == 1, 1.0, 0.0)) * 1e6 - pt
            key = torch.where((kind == 1) | (kind == 2), key, torch.tensor(-1e12)); last = key.argmax(1)
            de, df = jeta - eta[e, last[e]], wrap(jphi - phi[e, last[e]])
            b = torch.bucketize(s.contiguous(), PT_BINS); r = self.lj_start[b] + torch.floor(self._u(len(e)).double() * self.lj_n[b]).long()
            jpt = s + torch.minimum(self.lj_dpt[r.clamp(max=len(self.lj_dpt) - 1)], 0.19 * s)
            keep = (de * de + df * df >= 0.0025) & (jpt > PT_MIN[2]) & (jeta.abs() < ETA_MAX[2])
            # at most two pairs per event: two extra jet columns
            col = torch.zeros(len(e), dtype=torch.long); col[1:] = (e[1:] == e[:-1]).long(); X = [torch.zeros(n, 2) for _ in range(3)]; K = torch.zeros(n, 2, dtype=torch.long)
            E, C = e[keep], col[keep]
            X[0][E, C], X[1][E, C], X[2][E, C], K[E, C] = jpt[keep], jeta[keep], jphi[keep], 3
            pt, eta, phi, kind = torch.cat([pt, X[0]], 1), torch.cat([eta, X[1]], 1), torch.cat([phi, X[2]], 1), torch.cat([kind, K], 1)
        x = pack(torch.ones(n), torch.zeros(n), pt, eta, phi, kind)
        vx, vy = visible_sum(x)
        soft = soft * self.soft_scale(x[:, 27::3].sum(1))[:, None]
        mx, my = -(vx + soft[:, 0]), -(vy + soft[:, 1])
        x[:, 0], x[:, 2] = torch.sqrt(mx * mx + my * my), torch.atan2(my, mx)
        return self.attach_lepton_jets(x)
