"""Batched Levenberg-Marquardt engine, version 3: Jacobian through the dipole identity
(d(B.m)/d gamma = I gamma' x B_dipole(m at the surface point)), block-symmetric normal matrix.

Batched Levenberg-Marquardt engine, version 2 (JAX, float64): as lm_engine.py plus separate curvature nodes,
speed floor, fourth-derivative budget, segment-type contact distances and per-node multiplier shifts.

Merit function for one design x = (coil coefficients, 3 free currents):

  F(x) = log J(x) + penalties(length, mean-square curvature, curvature, coil-coil, coil-surface, speed)

J is the area average of (B.n/|B|)^2 on a (nphi x ntheta) half-period grid with nq nodes per coil.
All penalty terms are squared hinges with optional multiplier shifts (augmented Lagrangian).
The Hessian model is Gauss-Newton for all squares plus the positive-semidefinite curvature of
length and bending energy.  Jacobian of the residual is analytic (kernel derivatives of
Biot-Savart), including the variation of |B|.
"""
import functools
import numpy as np
import jax
import jax.numpy as jnp
import coilbase as cb

jax.config.update("jax_enable_x64", True)


def cross(a, b):
    return jnp.stack([a[..., 1] * b[..., 2] - a[..., 2] * b[..., 1],
                      a[..., 2] * b[..., 0] - a[..., 0] * b[..., 2],
                      a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]], -1)


class Engine:
    def __init__(self, order=16, nq=128, nphi=20, nth=48, ng=192, ngk=384, sphi=14, sth=40, kcc=128, cstep=2,
                 L0=24.085, M0=5.342, K0=5.237, dcc=0.0953, dcs=0.2435, vmin=0.15, d4=0.98, damp_pow=1.0,
                 qshift=0.0, tshift=0.0, newton=False, ft=jnp.float64):
        self.ft = ft                       # precision of the coil-coil nearest-node search (indices only); FP32 ties make the tangent-line distance jump
        self.order, self.K, self.newton = order, 2 * order + 1, newton
        self.n = 12 * self.K + 3
        self.nq, self.ng, self.kcc = nq, ng, kcc
        b = cb.basis(nq, qshift, order)
        self.B0, self.B1 = jnp.asarray(b[0]), jnp.asarray(b[1])
        bg = cb.basis(ng, 0.0, order)
        self.G0, self.G1, self.G2 = (jnp.asarray(v) for v in bg[:3])
        bk = cb.basis(ngk, 0.0, order)
        self.K1, self.K2 = jnp.asarray(bk[1]), jnp.asarray(bk[2])
        self.ngk = ngk; self.cstep = cstep; self.ncs = ng // cstep
        self.S0 = self.G0[::cstep]
        self.k4 = jnp.asarray(np.arange(1, order + 1) ** 4.0 / 5000.0)
        x, nn, w = cb.surface(nphi, nth, tshift)
        self.P = len(x)
        self.sw = jnp.asarray(np.sqrt(w / w.sum()))
        T = cb.T_GROUP
        self.T = jnp.asarray(T); self.S = jnp.asarray(cb.S_GROUP)
        self.y = jnp.asarray(x[:, None, :] * T[None])          # [P,4,3]
        self.nn = jnp.asarray(nn)
        # Ampere: link_i = sum_p B_i . dx/dphi * dphi / nth / (4 pi 1e-2) over the half period (4 images, 4 half periods)
        ph = np.repeat((np.arange(nphi) + 0.5) * np.pi / 2 / nphi, nth); th = np.tile((np.arange(nth) + tshift) * 2 * np.pi / nth, nphi)
        r, z, rt, zt, rp, zp = cb.boundary(ph, th); cs, sn = np.cos(ph), np.sin(ph)
        self.amp = jnp.asarray(np.stack([rp * cs - r * sn, rp * sn + r * cs, zp], 1) * (np.pi / 2 / nphi / nth) / (4 * np.pi * 1e-2))
        self.grid = (np.repeat((np.arange(nphi) + 0.5) * np.pi / 2 / nphi, nth), np.tile((np.arange(nth) + tshift) * 2 * np.pi / nth, nphi))     # phi, theta
        # full-torus surface points for the clearance
        xs, _, _ = cb.surface(sphi, sth, 0.5)
        self.ys = jnp.asarray((xs[None] * T[:, None, :]).reshape(-1, 3))
        self.kappa = 1.4955                # exact value 1.49581 (check.py: 2 MA), small margin
        self.lim = dict(L0=L0, M0=M0, K0=K0, dcc=dcc, dcs=dcs, vmin=vmin, d4=d4)
        k = np.arange(1, order + 1)
        d = np.ones(self.K)
        d[1::2] = 0.5 * (1 + k ** 2 / 4.0) ** damp_pow
        d[2::2] = d[1::2]
        self.D = jnp.asarray(np.concatenate([np.tile(d, 12), np.ones(3)]))
        # other coil copies: (i; j,g) for all i, excluding identity
        pairs = [(i, j, g) for g in range(4) for i in range(4) for j in range(i + (g == 0), 4)]
        self.pi = np.array([p[0] for p in pairs]); self.pj = np.array([p[1] for p in pairs])
        self.pg = np.array([p[2] for p in pairs])
        self.npair = len(pairs)
        self.npen = 4 * ng + 4 * ng + self.npair * ng  # multipliers kappa, cs, cc

    # ------------------------------------------------------------ packing
    def unpack(self, x):
        c = x[:12 * self.K].reshape(4, 3, self.K)
        cur = jnp.concatenate([jnp.ones(1), x[12 * self.K:]])
        return c, cur

    def pack(self, c, cur):
        c = np.asarray(c)[:, :, :self.K]
        return np.concatenate([c.reshape(-1), np.asarray(cur)[1:]])

    def to_full(self, x):
        x = np.asarray(x)
        c = np.zeros((4, 3, 33)); c[:, :, :self.K] = x[:12 * self.K].reshape(4, 3, self.K)
        return c, np.concatenate([[1.0], x[12 * self.K:]])

    # ------------------------------------------------------------ field residual and Jacobian
    def field_parts(self, x):
        c, cur = self.unpack(x)
        g = jnp.einsum('iak,qk->iqa', c, self.B0)
        v = jnp.einsum('iak,qk->iqa', c, self.B1)
        d = self.y[:, :, None, None, :] - g[None, None]           # [P,4,4,nq,3]
        r2 = jnp.sum(d * d, -1)
        i3 = 1.0 / (r2 * jnp.sqrt(r2))
        bf = cross(v[None, None], d) * i3[..., None]
        fac = 1e-2 * 2 * np.pi / self.nq
        bc = jnp.sum(bf, 3) * fac                                   # [P,4(g),4(i),3] base-coil fields
        bc = jnp.einsum('pgia,ga,g->pia', bc, self.T, self.S)       # per-coil field at x_p
        B = jnp.einsum('pia,i->pa', bc, cur)
        return g, v, bc, B

    def J_only(self, x):
        g, v, bc, B = self.field_parts(x)
        bn = jnp.sum(B * self.nn, -1)
        r = self.sw * bn / jnp.sqrt(jnp.sum(B * B, -1))
        return jnp.sum(r * r)

    def resid_jac(self, x, second=False):
        """R = sqrt(W) B.n/|B| and its exact Jacobian; with second=True also the matrix of 2*sum R d2R
        (terms with the second derivatives of B, exact up to O(R^2) and products of first derivatives with |B| variation)"""
        c, cur = self.unpack(x)
        g, v, bc, B = self.field_parts(x)
        ib = 1.0 / jnp.sqrt(jnp.sum(B * B, -1))
        bn = jnp.sum(B * self.nn, -1)
        r = bn * ib
        nt = (self.nn - (r * ib)[:, None] * B) * (ib * self.sw)[:, None]     # effective normal * sqrt(W)
        R = self.sw * r
        AI = jnp.einsum('pia,pa->pi', bc, nt)[:, 1:]
        m = nt[:, None, :] * self.T[None] * self.S[None, :, None]              # [P,4,3]
        m = m[:, :, None, None, :]
        d = self.y[:, :, None, None, :] - g[None, None]
        r2 = jnp.sum(d * d, -1)
        ir2 = 1.0 / r2
        i3 = ir2 * jnp.sqrt(ir2)
        mv = cross(jnp.broadcast_to(m, d.shape), jnp.broadcast_to(v[None, None], d.shape))
        dm = jnp.sum(d * mv, -1) * 3.0 * ir2
        w = jnp.sum((dm[..., None] * d - mv) * i3[..., None], 1)              # [P,4,nq,3]
        u = jnp.sum(cross(d, jnp.broadcast_to(m, d.shape)) * i3[..., None], 1)
        fac = 1e-2 * 2 * np.pi / self.nq * cur
        A = jnp.einsum('piqa,qk->piak', w, self.B0) + jnp.einsum('piqa,qk->piak', u, self.B1)
        A = (A * fac[None, :, None, None]).reshape(self.P, -1)
        A = jnp.concatenate([A, AI], 1)
        if not second: return R, A
        # node-diagonal second derivatives of  sum_p 2 R_p nt_p . B(x_p)
        K = self.K
        q = 2.0 * R[:, None, None, None]
        i5 = i3 * ir2; dw = dm / (3.0 * ir2)                      # d.(m x v)
        dxm = cross(d, jnp.broadcast_to(m, d.shape))
        red = lambda z: jnp.sum(q * z, (0, 1))                      # -> [4,nq]
        Sgg = [[None] * 3 for _ in range(3)]
        for a_ in range(3):
            for b_ in range(a_, 3):
                z = (-3.0 * (mv[..., a_] * d[..., b_] + mv[..., b_] * d[..., a_]) + 15.0 * dw * ir2 * d[..., a_] * d[..., b_]) * i5
                if a_ == b_: z = z - 3.0 * dw * i5
                Sgg[a_][b_] = Sgg[b_][a_] = red(z)
        # eps_abc m_c
        o = jnp.zeros_like(r2); mb = [jnp.broadcast_to(m[..., k], r2.shape) for k in range(3)]
        eps = [[o, mb[2], -mb[1]], [-mb[2], o, mb[0]], [mb[1], -mb[0], o]]
        Svg = [[red(-eps[a_][b_] * i3 + 3.0 * dxm[..., a_] * d[..., b_] * i5) for b_ in range(3)] for a_ in range(3)]
        Sgg = jnp.stack([jnp.stack(t, -1) for t in Sgg], -2); Svg = jnp.stack([jnp.stack(t, -1) for t in Svg], -2)     # [4,nq,3,3]
        B0, B1 = self.B0, self.B1
        X = jnp.einsum('qk,iqab,ql->iakbl', B1, Svg, B0, optimize=[(0, 1), (0, 1)])
        H2 = jnp.einsum('qk,iqab,ql->iakbl', B0, Sgg, B0, optimize=[(0, 1), (0, 1)]) + X + jnp.transpose(X, (0, 3, 4, 1, 2))
        H2 = (H2 * fac[:, None, None, None, None]).reshape(4, 3 * K, 3 * K)
        # current-geometry coupling: gradient of coil i divided by its current
        gi = (2.0 * (R @ A[:, :12 * K])).reshape(4, 3 * K) / cur[:, None]
        return R, A, H2, gi

    def resid_jac_fast(self, x, lw=None):
        """as resid_jac, but the coil derivative uses  delta int F.dl = int (gamma' x curl F).delta gamma dt  with
        F = (y-gamma) x m/|y-gamma|^3, curl F = field of a dipole m at y (equal up to the exponentially small quadrature error)"""
        sw = self.sw if lw is None else self.sw * jnp.exp(lw)               # lw: temporary log-weights of the surface nodes (perturbation moves)
        c, cur = self.unpack(x)
        g, v, bc, B = self.field_parts(x)
        ib = 1.0 / jnp.sqrt(jnp.sum(B * B, -1)); bn = jnp.sum(B * self.nn, -1); r = bn * ib
        nt = (self.nn - (r * ib)[:, None] * B) * (ib * sw)[:, None]
        R = sw * r
        AI = jnp.einsum('pia,pa->pi', bc, nt)[:, 1:]
        lk = jnp.round(jnp.einsum('pia,pa->i', bc, self.amp))                  # linking numbers of the coils with the plasma (integers)
        m = nt[:, None, :] * self.T[None] * self.S[None, :, None]            # [P,4,3]
        gf = g.reshape(-1, 3)                                                   # [4nq,3]
        y = self.y
        d0 = y[:, :, None, 0] - gf[None, None, :, 0]; d1 = y[:, :, None, 1] - gf[None, None, :, 1]; d2 = y[:, :, None, 2] - gf[None, None, :, 2]
        ir2 = 1.0 / (d0 * d0 + d1 * d1 + d2 * d2); i3 = ir2 * jnp.sqrt(ir2)
        md = 3.0 * ir2 * (m[:, :, None, 0] * d0 + m[:, :, None, 1] * d1 + m[:, :, None, 2] * d2)
        b = jnp.stack([jnp.sum((md * dd - m[:, :, None, k]) * i3, 1) for k, dd in enumerate((d0, d1, d2))], -1)   # [P,4nq,3]
        vf = v.reshape(-1, 3)
        G = cross(jnp.broadcast_to(vf[None], b.shape), b).reshape(self.P, 4, self.nq, 3)
        fac = 1e-2 * 2 * np.pi / self.nq * cur
        A = jnp.einsum('piqa,qk->piak', G, self.B0) * fac[None, :, None, None]
        return R, A.reshape(self.P, 4, 3 * self.K), AI, lk

    def normal(self, x, lw=None):
        """J, gradient of J, 2 A^T A (block-wise, symmetric), linking numbers with the plasma"""
        R, A, AI, lk = self.resid_jac_fast(x, lw); n3 = 3 * self.K; nc = 12 * self.K
        I, Jx = np.triu_indices(4)
        Ab = jnp.moveaxis(A, 1, 0)                                              # [4,P,3K]
        H = jnp.zeros((nc + 3, nc + 3))
        for i in range(4):
            W = Ab[i].T @ A[:, i:].reshape(self.P, -1)                          # block row i, columns i..3
            H = H.at[i * n3:(i + 1) * n3, i * n3:nc].set(W)
        Af = A.reshape(self.P, nc)
        H = H.at[:nc, nc:].set(Af.T @ AI).at[nc:, nc:].set(AI.T @ AI)
        H = jnp.triu(H) + jnp.triu(H, 1).T
        return jnp.sum(R * R), 2 * jnp.concatenate([R @ Af, R @ AI]), 2 * H, lk

    def hess_J(self, x):
        """J, gradient and (nearly exact) Hessian of J"""
        R, A, H2, gi = self.resid_jac(x, True)
        K = self.K; nc = 12 * K; ii = jnp.arange(4)
        H = jnp.zeros((4, 3 * K, 4, 3 * K)).at[ii, :, ii, :].add(H2).reshape(nc, nc)
        Hf = jnp.zeros((nc + 3, nc + 3)).at[:nc, :nc].set(H)
        cr = jnp.zeros((4, 3 * K, 3)).at[jnp.arange(1, 4), :, jnp.arange(3)].set(gi[1:]).reshape(nc, 3)
        Hf = Hf.at[:nc, nc:].set(cr).at[nc:, :nc].set(cr.T)
        return jnp.sum(R * R), 2 * (R @ A), 2 * (A.T @ A) + Hf

    # ------------------------------------------------------------ geometry
    def curve_terms(self, x):
        c, _ = self.unpack(x)
        g = jnp.einsum('iak,qk->iqa', c, self.G0)
        v = jnp.einsum('iak,qk->iqa', c, self.G1)
        vk = jnp.einsum('iak,qk->iqa', c, self.K1)
        ak = jnp.einsum('iak,qk->iqa', c, self.K2)
        return c, g, v, vk, ak

    def cs_dist(self, g):
        gg = g[:, ::self.cstep].reshape(-1, 3)
        ys = self.ys
        f4 = jnp.float32                                                          # clearance is a point distance: continuous at ties
        d2 = (jnp.sum(gg * gg, -1)[:, None] + jnp.sum(ys * ys, -1)[None]).astype(f4) - 2 * gg.astype(f4) @ ys.T.astype(f4)
        j = jnp.argmin(d2, -1)
        d = jnp.sqrt(jnp.sum((gg - ys[j]) ** 2, -1))
        return d.reshape(4, -1), j.reshape(4, -1)

    def cc_dist(self, g, v):
        """distance between the short segment around node q of base coil i and the tangent line at the nearest node
        of the copy (j,g).  Returns dist, partner node, unit vector, parameter shifts of both contact points."""
        G = g[None] * self.T[:, None, None, :]     # [grp,j,q,3]
        V = v[None] * self.T[:, None, None, :]
        a = g[self.pi]; va = v[self.pi]             # [np,ng,3]
        b = G[self.pg, self.pj]; vb = V[self.pg, self.pj]
        a4, b4 = a.astype(self.ft), b.astype(self.ft)
        d2 = (jnp.sum(a4 * a4, -1)[:, :, None] + jnp.sum(b4 * b4, -1)[:, None, :]
              - 2 * jnp.einsum('nqa,npa->nqp', a4, b4))
        j = jnp.argmin(d2, -1)                      # [np,ng]
        bb = jnp.take_along_axis(b, j[..., None], 1)
        w2 = jnp.take_along_axis(vb, j[..., None], 1)
        de = a - bb
        # minimise |de + p va - r w2| over p in [-h/2,h/2], r free (parameters)
        h = np.pi / self.ng
        A = jnp.sum(va * va, -1); C = jnp.sum(w2 * w2, -1); Bm = jnp.sum(va * w2, -1)
        da = jnp.sum(de * va, -1); db = jnp.sum(de * w2, -1)
        det = A * C - Bm * Bm
        p = (Bm * db - C * da) / (det + 1e-6 * A * C)
        p = jnp.clip(p, -h, h)
        r = (db + p * Bm) / C
        p, r = jax.lax.stop_gradient(p), jax.lax.stop_gradient(r)
        e = de + p[..., None] * va - r[..., None] * w2
        dist = jnp.sqrt(jnp.sum(e * e, -1) + 1e-20)
        return dist, j, e / dist[..., None], p, r

    def pen_model(self, x, rho, lam):
        """value, gradient, PSD Hessian model of the penalties.
        rho = [L, M, K, cc, cs, uniform speed, speed floor, D4]; lam: shifts for L, M, K, cc, cs."""
        K = self.K
        c, g, vg, v, a = self.curve_terms(x)
        ng, nk = self.ng, self.ngk
        h = 2 * np.pi / nk
        sp2 = jnp.sum(v * v, -1) + 1e-12
        sp = jnp.sqrt(sp2)
        t = v / sp[..., None]
        L = jnp.sum(sp, 1) * h
        cr = cross(v, a)
        cn = jnp.sqrt(jnp.sum(cr * cr, -1) + 1e-30)
        kap = cn / sp ** 3
        E = jnp.sum(kap ** 2 * sp, 1) * h
        M = E / L
        lim = self.lim
        hin = lambda z: jnp.maximum(z, 0.0)
        w = 1.0 / ng; wk = 1.0 / nk
        eye = jnp.eye(3)
        zL = hin(L.sum() - lim['L0'] + lam['L']); lL = rho[0] * zL
        zM = hin(M - lim['M0'] + lam['M']); lM = rho[1] * zM
        crh = cr / cn[..., None]
        dkv = cross(a, crh) / (sp ** 3)[..., None] - 3 * kap[..., None] * v / sp2[..., None]
        dka = cross(crh, v) / (sp ** 3)[..., None]
        zK = hin(kap - lim['K0'] + lam['K'])
        coefL = lL - lM * M / L
        gv = coefL[:, None, None] * h * t
        dEv = (2 * kap * sp)[..., None] * dkv + (kap ** 2)[..., None] * t
        dEa = (2 * kap * sp)[..., None] * dka
        gv = gv + (lM / L)[:, None, None] * h * dEv
        ga = (lM / L)[:, None, None] * h * dEa
        gv = gv + (rho[2] * wk * zK)[..., None] * dkv
        ga = ga + (rho[2] * wk * zK)[..., None] * dka
        # speed uniformity and floor
        sm = L / (2 * np.pi)
        us = sp / sm[:, None] - 1
        dsm = -jnp.sum(us * sp / sm[:, None] ** 2, 1) * wk * rho[5] / (2 * np.pi)
        gv = gv + (rho[5] * wk * us / sm[:, None])[..., None] * t + dsm[:, None, None] * h * t
        zV = hin(lim['vmin'] - sp)
        gv = gv - (rho[6] * wk * zV)[..., None] * t
        # clearance
        ds, js = self.cs_dist(g)
        es = (g[:, ::self.cstep] - self.ys[js]) / ds[..., None]; wcs = w * self.cstep
        zS = hin(lim['dcs'] - ds + lam['cs'])
        gg = -(rho[4] * wcs * zS)[..., None] * es
        # block Hessian on (v,a)
        cL = jnp.maximum(coefL, 0.0)
        Dvv = (cL[:, None] * h / sp)[..., None, None] * (eye - t[..., :, None] * t[..., None, :])
        s25 = sp ** -2.5
        def skew(z):
            o = jnp.zeros_like(z[..., 0])
            return jnp.stack([jnp.stack([o, -z[..., 2], z[..., 1]], -1),
                              jnp.stack([z[..., 2], o, -z[..., 0]], -1),
                              jnp.stack([-z[..., 1], z[..., 0], o], -1)], -2)
        Ev = -skew(a) * s25[..., None, None] - 2.5 * (cr * (s25 / sp2)[..., None])[..., :, None] * v[..., None, :]
        Ea = skew(v) * s25[..., None, None]
        cE = (2 * lM / L)[:, None, None, None] * h
        Dvv = Dvv + cE * jnp.einsum('iqab,iqac->iqbc', Ev, Ev)
        Dva = cE * jnp.einsum('iqab,iqac->iqbc', Ev, Ea)
        Daa = cE * jnp.einsum('iqab,iqac->iqbc', Ea, Ea)
        act = (zK > 0) * rho[2] * wk
        Dvv = Dvv + act[..., None, None] * dkv[..., :, None] * dkv[..., None, :]
        Dva = Dva + act[..., None, None] * dkv[..., :, None] * dka[..., None, :]
        Daa = Daa + act[..., None, None] * dka[..., :, None] * dka[..., None, :]
        ctt = (rho[5] * wk / sm ** 2)[:, None] + (zV > 0) * rho[6] * wk
        Dvv = Dvv + ctt[..., None, None] * t[..., :, None] * t[..., None, :]
        acts = (zS > 0) * rho[4] * wcs
        Dgg = acts[..., None, None] * es[..., :, None] * es[..., None, :]
        G0, G1, K1, K2 = self.G0, self.G1, self.K1, self.K2
        ia, ib_ = np.array([0, 0, 0, 1, 1, 2]), np.array([0, 1, 2, 1, 2, 2])
        # upper (a<=b) component blocks:  sum_q K1 (Dvv K1 + Dva K2) + K2 (Dva^T K1 + Daa K2) + S0 Dgg S0
        X1 = Dvv[:, :, ia, ib_][..., None] * K1[None, :, None, :] + Dva[:, :, ia, ib_][..., None] * K2[None, :, None, :]
        X2 = Dva[:, :, ib_, ia][..., None] * K1[None, :, None, :] + Daa[:, :, ia, ib_][..., None] * K2[None, :, None, :]
        X0 = Dgg[:, :, ia, ib_][..., None] * self.S0[None, :, None, :]
        W = jnp.einsum('qk,iqml->ikml', jnp.concatenate([K1, K2, self.S0], 0), jnp.concatenate([X1, X2, X0], 1))   # [4,K,6,K]
        Hc = jnp.zeros((4, 3, K, 3, K))
        for m_ in range(6):
            a_, b_ = int(ia[m_]), int(ib_[m_]); Hc = Hc.at[:, a_, :, b_, :].set(W[:, :, m_, :])
            if a_ != b_: Hc = Hc.at[:, b_, :, a_, :].set(jnp.transpose(W[:, :, m_, :], (0, 2, 1)))
        # fourth-derivative budget  D4_i/5000 = sum_k k4 (|s_k|+|c_k|)
        cc = c[:, :, 1:].reshape(4, 3, self.order, 2)
        nr = jnp.sqrt(jnp.sum(cc * cc, 1) + 1e-14)              # [4,order,2]
        d4 = jnp.einsum('ikt,k->i', nr, self.k4)
        zD = hin(d4 - lim['d4'])
        uh = cc / nr[:, None]
        gD = uh * self.k4[None, None, :, None]                 # gradient of d4 wrt cc
        gDf = jnp.concatenate([jnp.zeros((4, 3, 1)), gD.reshape(4, 3, 2 * self.order)], 2)
        lD = rho[7] * zD
        Dk = (lD[:, None, None] * self.k4[None, :, None] / nr)[:, None, None] * (eye[None, :, :, None, None] - uh[:, :, None] * uh[:, None, :])  # [4,3,3,ord,2]
        Dk = Dk.reshape(4, 3, 3, 2 * self.order)
        ik = jnp.arange(1, K)
        Hc = Hc.at[:, :, ik, :, ik].add(jnp.transpose(Dk, (3, 0, 1, 2)))
        # coil-coil: top-k most violated entries as explicit rows
        dc, jc, ec, pc, rc = self.cc_dist(g, vg)
        zC = hin(lim['dcc'] - dc + lam['cc'])
        val, idx = jax.lax.top_k(zC.reshape(-1), self.kcc)
        ip = idx // ng; iq = idx % ng
        ci = jnp.asarray(self.pi)[ip]; cj = jnp.asarray(self.pj)[ip]; cg = jnp.asarray(self.pg)[ip]
        e = ec.reshape(-1, 3)[idx]
        jq = jc.reshape(-1)[idx]
        ps = pc.reshape(-1)[idx]; rs = rc.reshape(-1)[idx]
        e2 = e * self.T[cg]
        rows = (jax.nn.one_hot(ci, 4)[:, :, None, None] * e[:, None, :, None] * (G0[iq] + ps[:, None] * G1[iq])[:, None, None, :]
                - jax.nn.one_hot(cj, 4)[:, :, None, None] * e2[:, None, :, None] * (G0[jq] + rs[:, None] * G1[jq])[:, None, None, :])
        rows = rows.reshape(self.kcc, -1)
        wc = rho[3] * w
        gcc = -(wc * val) @ rows
        actc = (val > 0) * wc
        gc = (jnp.einsum('iqa,qk->iak', gv, K1) + jnp.einsum('iqa,qk->iak', ga, K2)
              + jnp.einsum('iqa,qk->iak', gg, self.S0) + lD[:, None, None] * gDf).reshape(-1) + gcc
        nc = 12 * K
        ii = jnp.arange(4)
        Hc = Hc.reshape(4, 3 * K, 3 * K)
        dL = jnp.einsum('iqa,qk->iak', h * t, K1).reshape(4, -1)
        dE = (jnp.einsum('iqa,qk->iak', h * dEv, K1) + jnp.einsum('iqa,qk->iak', h * dEa, K2)).reshape(4, -1)
        dM = dE / L[:, None] - (M / L)[:, None] * dL
        gDr = gDf.reshape(4, -1)
        Hc = Hc + jnp.einsum('i,ia,ib->iab', rho[1] * (zM > 0), dM, dM) + jnp.einsum('i,ia,ib->iab', rho[7] * (zD > 0), gDr, gDr)
        H = jnp.zeros((4, 3 * K, 4, 3 * K)).at[ii, :, ii, :].add(Hc).reshape(nc, nc)
        gl = dL.reshape(-1)
        R1 = jnp.concatenate([jnp.sqrt(actc)[:, None] * rows, jnp.sqrt(rho[0] * (zL > 0)) * gl[None]], 0)
        H = H + R1.T @ R1
        parts = jnp.stack([0.5 * rho[0] * zL ** 2, 0.5 * rho[1] * jnp.sum(zM ** 2), 0.5 * rho[2] * wk * jnp.sum(zK ** 2),
                           0.5 * wc * jnp.sum(zC ** 2), 0.5 * rho[4] * wcs * jnp.sum(zS ** 2), 0.5 * rho[5] * wk * jnp.sum(us ** 2),
                           0.5 * rho[6] * wk * jnp.sum(zV ** 2), 0.5 * rho[7] * jnp.sum(zD ** 2)])
        info = dict(L=L, M=M, kmax=jnp.max(kap, 1), dcc=jnp.min(dc), dcs=jnp.min(ds), vmin=jnp.min(sp, 1), d4=d4, parts=parts)
        cons = dict(L=L.sum() - lim['L0'], M=M - lim['M0'], K=kap - lim['K0'], cc=lim['dcc'] - dc, cs=lim['dcs'] - ds)
        return jnp.sum(parts), gc, H, info, cons

    # ------------------------------------------------------------ full model
    def model(self, x, rho, lam):
        if self.newton:
            J, gJ, HJ = self.hess_J(x); gJ = gJ / J; HJ = HJ / J; lk = jnp.round(jnp.einsum('pia,pa->i', self.field_parts(x)[2], self.amp))
        else:
            J, gJ, HJ, lk = self.normal(x, lam['lw']); gJ = gJ / J; HJ = HJ / J
        P, gc, Hc, info, cons = self.pen_model(x, rho, lam)
        nc = 12 * self.K
        # currents kept inside [0.5,1.5] by a quadratic wall
        I = x[nc:]
        zu = jnp.maximum(I - 1.499 - lam['I'], 0.0); zl = jnp.maximum(0.501 - 0.3 * lam['I'] - I, 0.0)          # lam['I']: temporary widening
        rI = 5e3
        P = P + 0.5 * rI * jnp.sum(zu ** 2 + zl ** 2)
        # normalised current <= 2 MA: cur_i <= KAPPA |sum link_j cur_j| (flux = 0.00627174 sum link_j cur_j for B.n ~ 0)
        Ia = jnp.concatenate([jnp.ones(1), I]); tot = lk @ Ia; dt = jnp.sign(tot) * lk; cN = Ia - self.kappa * jnp.abs(tot); zN = jnp.maximum(cN + lam['N'], 0.0)
        AN = jnp.eye(4) - self.kappa * dt[None]; P = P + 0.5 * rI * jnp.sum(zN ** 2); cons['N'] = cN
        g = gJ.at[:nc].add(gc).at[nc:].add(rI * (zu - zl) + rI * (AN.T @ zN)[1:])
        H = HJ.at[:nc, :nc].add(Hc)
        H = H.at[jnp.arange(nc, nc + 3), jnp.arange(nc, nc + 3)].add(rI * ((zu > 0) | (zl > 0)))
        H = H.at[nc:, nc:].add(rI * ((AN * (zN > 0)[:, None]).T @ AN)[1:, 1:])
        info['J'] = J
        return jnp.log(J) + P, g, H, info, cons

    def zero_lam(self):
        ng = self.ng
        return dict(L=jnp.zeros(()), M=jnp.zeros(4), K=jnp.zeros((4, self.ngk)), cc=jnp.zeros((self.npair, ng)),
                    cs=jnp.zeros((4, self.ncs)), I=jnp.zeros(()), lw=jnp.zeros(self.P), N=jnp.zeros(4))

    # ------------------------------------------------------------ LM iteration for one design
    def init_state(self, x, rho, lam, mu0=1e-1):
        F, g, H, info, cons = self.model(x, rho, lam)
        return dict(x=x, F=F, g=g, H=H, mu=jnp.asarray(mu0), nu=jnp.asarray(2.0), J=info['J'],
                    nacc=jnp.zeros((), int), info=info, cons=cons)

    def lm_step(self, s, rho, lam, dmax=0.15, mumin=1e-9):
        n = self.n
        Hm = s['H'] + jnp.diag(s['mu'] * self.D)
        Lc = jnp.linalg.cholesky(Hm)
        dx = -jax.scipy.linalg.cho_solve((Lc, True), s['g'])
        dx = jnp.where(jnp.all(jnp.isfinite(dx)), dx, 0.0)
        dn = jnp.einsum('iak,qk->iqa', dx[:12 * self.K].reshape(4, 3, self.K), self.B0)
        mx = jnp.sqrt(jnp.max(jnp.sum(dn * dn, -1)))
        mx = jnp.maximum(mx, jnp.max(jnp.abs(dx[12 * self.K:])) * 1.0)
        sc = jnp.minimum(1.0, dmax / (mx + 1e-300))
        dx = dx * sc
        pred = -(s['g'] @ dx + 0.5 * dx @ (s['H'] @ dx))
        xt = s['x'] + dx
        F, g, H, info, cons = self.model(xt, rho, lam)
        act = s['F'] - F
        ratio = act / (pred + 1e-300)
        ok = jnp.isfinite(F) & (act > 0) & (ratio > 1e-3)
        mu_ok = s['mu'] * jnp.maximum(0.2, 1 - (2 * jnp.minimum(ratio, 1.0) - 1) ** 3)
        mu_ok = jnp.where(sc < 1, s['mu'] * 1.0, mu_ok)
        mu = jnp.where(ok, jnp.maximum(mu_ok, mumin), s['mu'] * s['nu'])
        nu = jnp.where(ok, 2.0, s['nu'] * 2)
        nu = jnp.minimum(nu, 64.0); mu = jnp.minimum(mu, 1e7)
        new = dict(x=xt, F=F, g=g, H=H, J=info['J'], info=info, cons=cons)
        old = {k: s[k] for k in new}
        out = jax.tree.map(lambda a, b: jnp.where(ok, a, b), new, old)
        out.update(mu=mu, nu=nu, nacc=s['nacc'] + ok)
        return out

    def run(self, s, rho, lam, niter):
        def body(i, s):
            return self.lm_step(s, rho, lam)
        return jax.lax.fori_loop(0, niter, body, s)
