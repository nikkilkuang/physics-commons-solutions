"""Pointwise fields h_ab, d_c h_ab, gauge/constraint one-form Upsilon at chosen radial nodes, any m."""

import numpy as np
from coeffs import IDX, EC, EV, geometry
from discretize import legendre


class Pointwise:
    def __init__(self, mode, nodes):
        self.mode, self.nodes = mode, list(nodes)
        self.G = []
        for ix in self.nodes:
            r = 1 / mode.x[ix]
            ge = geometry(np.full(len(mode.tab.ct), r), mode.tab.ct, mode.M, mode.a)
            self.G.append({k: np.array(ge[k], float) for k in ("g", "gi", "G", "dy", "Sigma")})

    def fields(self, u, ut, k, J=None):
        md = self.mode
        ix, gd = self.nodes[k], self.G[k]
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
            f, fx, fth, ft = U[i0:i1, ix] @ b, ux[i0:i1] @ b, U[i0:i1, ix] @ db, V[i0:i1, ix] @ b
            d = x * (gd["dy"][0] * ft + gd["dy"][1] * fx + gd["dy"][2] * fth + gd["dy"][3] * 1j * mu * f) + gd["dy"][1] * f
            e = np.outer(EC[IDX[A]], EC[IDX[B]]).astype(complex)
            e = e if A == B else e + e.T
            h += e[:, :, None] * (x * f)
            dh += e[:, :, None, None] * d
        return h, dh

    def upsilon(self, u, ut, gauge, J=None):
        """max over theta of |Upsilon_a| (Cartesian components) at each node, and max |d h| for comparison"""
        out = []
        es = np.einsum
        for k in range(len(self.nodes)):
            h, dh = self.fields(u, ut, k, J)
            gd = self.G[k]
            g, gi, G = gd["g"], gd["gi"], gd["G"]
            Dh = dh - es("ecap,ebp->abcp", G, h) - es("ecbp,aep->abcp", G, h)
            V = es("acp,abcp->bp", gi, Dh) - es("acp,acbp->bp", gi, Dh) / 2
            if gauge == "HCG":
                V = V - es("bep,ecdp,cap,dfp,afp->bp", g, G, gi, gi, h, optimize=True)
            out.append((np.abs(V).max(), np.abs(dh).max()))
        return np.array(out)

    def upsilon_l(self, u, ut, gauge, k, J=None):
        """rms over components of the l-projections of Upsilon_A at node k, together with those of h_{AB,T} for scale: arrays (l, |Ups_l|, |dh_l|)"""
        md = self.mode
        h, dh = self.fields(u, ut, k, J)
        gd = self.G[k]
        g, gi, G = gd["g"], gd["gi"], gd["G"]
        es = np.einsum
        ct, w = md.tab.ct, md.tab.w
        Dh = dh - es("ecap,ebp->abcp", G, h) - es("ecbp,aep->abcp", G, h)
        V = es("acp,abcp->bp", gi, Dh) - es("acp,acbp->bp", gi, Dh) / 2
        if gauge == "HCG":
            V = V - es("bep,ecdp,cap,dfp,afp->bp", g, G, gi, gi, h, optimize=True)
        EVc = np.array(EV, complex)
        VA = EVc @ V
        dA = es("Aa,Bb,abp->ABp", EVc, EVc, dh[:, :, 0])
        L = md.lmax + 2
        a2, b2 = np.zeros(L + 1), np.zeros(L + 1)
        s = [0, 1, -1, 0]
        for A in range(4):
            mu = md.m - s[A]
            ls = list(range(abs(mu), L + 1))
            B = legendre(mu, ls, ct)[0] * w
            a2[ls] += abs(B @ VA[A]) ** 2
            for C in range(4):
                mu = md.m - s[A] - s[C]
                ls = list(range(abs(mu), L + 1))
                b2[ls] += abs((legendre(mu, ls, ct)[0] * w) @ dA[A, C]) ** 2
        return np.arange(L + 1), np.sqrt(a2), np.sqrt(b2)
