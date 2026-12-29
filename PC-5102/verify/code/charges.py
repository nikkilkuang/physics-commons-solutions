"""Mass and angular-momentum content (Abbott-Deser / Iyer-Wald surface integrals) of an m=0 field on a sphere r=const."""

import numpy as np
from coeffs import COMP, IDX, EC, geometry


class Charges:
    def __init__(self, mode, nodes):
        """nodes: indices of radial collocation points"""
        self.mode, self.nodes = mode, list(nodes)
        M, a = mode.M, mode.a
        ct = mode.tab.ct
        self.L = []
        for ix in self.nodes:
            r = 1 / mode.x[ix]
            ge = geometry(np.full(len(ct), r), ct, M, a)
            gd = {k: np.array(ge[k], float) for k in ("g", "gi", "G", "dy", "Sigma")}
            self.L.append((r, gd))

    def fields(self, u, ut, ix, gd, J=None):
        """h_ab and d_c h_ab (Cartesian harmonic components) at phit=0"""
        md = self.mode
        U = md.expand(u)
        V = md.expand(ut)
        x = md.x[ix]
        ux = U @ md.Dx[ix] + (0 if J is None else J * md.d1[ix])
        nth = len(md.tab.ct)
        h = np.zeros((4, 4, nth), complex)
        dh = np.zeros((4, 4, 4, nth), complex)
        for (i0, i1, mu, ls), (A, B), b, db in zip(md.blk, md.comps, md.B, md.dB):
            if not ls:
                continue
            f, fx, fth, ft = [c @ B_ for c, B_ in ((U[i0:i1, ix], b), (ux[i0:i1], b), (U[i0:i1, ix], db), (V[i0:i1, ix], b))]
            d = x * (gd["dy"][0] * ft + gd["dy"][1] * fx + gd["dy"][2] * fth + gd["dy"][3] * 1j * mu * f) + gd["dy"][1] * f
            e = np.outer(EC[IDX[A]], EC[IDX[B]]).astype(complex)
            e = e if A == B else e + e.T
            h += e[:, :, None] * (x * f)
            dh += e[:, :, None, None] * d
        return h, dh

    def __call__(self, u, ut=None, J=None):
        md = self.mode
        out = []
        ut = np.zeros_like(u) if ut is None else ut
        M, a = md.M, md.a
        ct, w = md.tab.ct, md.tab.w
        es = np.einsum
        for ix, (r, gd) in zip(self.nodes, self.L):
            g, gi, G = gd["g"], gd["gi"], gd["G"]
            h, dh = self.fields(u, ut, ix, gd, J)
            Dh = dh - es("ecap,ebp->abcp", G, h) - es("ecbp,aep->abcp", G, h)  # Dh[a,b,c]=nabla_c h_ab
            tr = es("abp,abp->p", gi, h)
            dtr = es("abp,abcp->cp", gi, Dh)
            div = es("bcp,abcp->ap", gi, Dh)
            st = np.sqrt(1 - ct**2)
            res = []
            for K, dK in ((np.array([1, 0, 0, 0.0]), np.zeros((4, 4))), (None, None)):
                if K is None:  # d/dphi
                    Kv = np.array([0 * ct, -a * st, (r - M) * st, 0 * ct])
                    dK = np.zeros((4, 4))
                    dK[1, 2] = -1
                    dK[2, 1] = 1
                else:
                    Kv = np.outer(K, np.ones_like(ct))
                NK = dK[:, :, None] + es("acep,ep->acp", G, Kv)  # nabla_c K^a
                up = lambda T: es("abp,bp->ap", gi, T)
                hu = es("acp,bdp,cdp->abp", gi, gi, h)
                NKu = es("bcp,acp->abp", gi, NK)  # nabla^b K^a
                hac_b = es("acp,bdp,kefp,...->...", gi, gi, Dh, np.ones(())) if False else None
                Kl = es("abp,bp->ap", g, Kv)
                T = es("ap,bp->abp", up(dtr), Kv) - es("ap,bp->abp", up(div), Kv)
                T += es("aep,cp,ecdp,bdp->abp", gi, Kv, Dh, gi)  # K_c nabla^b h^{ac}
                T += tr * NKu / 2 - es("bcp,acp->abp", hu, NK)
                T = T - T.transpose(1, 0, 2)
                res.append(
                    (es("abp,ap,bp,p->", T, gd["dy"][0], -r * r * gd["dy"][1], gd["Sigma"] * w) * 2 * np.pi / (16 * np.pi))
                )
            out.append(res)
        return np.array(out) * np.array([1.0, -1.0])  # rows: nodes; columns: (energy, angular momentum)
