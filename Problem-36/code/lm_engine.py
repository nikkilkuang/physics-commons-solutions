"""Batched Levenberg-Marquardt engine for the coil problem (JAX, float64).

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
    def __init__(self, order=16, nq=96, nphi=20, nth=48, ng=192, sphi=16, sth=48, kcc=128,
                 L0=24.085, M0=5.34, K0=5.235, dcc=0.0955, dcs=0.2435, damp_pow=1.0):
        self.order, self.K = order, 2 * order + 1
        self.n = 12 * self.K + 3
        self.nq, self.ng, self.kcc = nq, ng, kcc
        b = cb.basis(nq, 0.0, order)
        self.B0, self.B1 = jnp.asarray(b[0]), jnp.asarray(b[1])
        bg = cb.basis(ng, 0.0, order)
        self.G0, self.G1, self.G2 = (jnp.asarray(v) for v in bg[:3])
        x, nn, w = cb.surface(nphi, nth, 0.0)
        self.P = len(x)
        self.sw = jnp.asarray(np.sqrt(w / w.sum()))
        T = cb.T_GROUP
        self.T = jnp.asarray(T); self.S = jnp.asarray(cb.S_GROUP)
        self.y = jnp.asarray(x[:, None, :] * T[None])          # [P,4,3]
        self.nn = jnp.asarray(nn)
        # full-torus surface points for the clearance
        xs, _, _ = cb.surface(sphi, sth, 0.5)
        self.ys = jnp.asarray((xs[None] * T[:, None, :]).reshape(-1, 3))
        self.lim = dict(L0=L0, M0=M0, K0=K0, dcc=dcc, dcs=dcs)
        k = np.arange(1, order + 1)
        d = np.ones(self.K)
        d[1::2] = 0.5 * (1 + k ** 2 / 4.0) ** damp_pow
        d[2::2] = d[1::2]
        self.D = jnp.asarray(np.concatenate([np.tile(d, 12), np.ones(3)]))
        # other coil copies: (i; j,g) for all i, excluding identity
        pairs = [(i, j, g) for i in range(4) for g in range(4) for j in range(4) if not (g == 0 and i == j)]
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

    def resid_jac(self, x):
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
        return R, jnp.concatenate([A, AI], 1)

    # ------------------------------------------------------------ geometry
    def curve_terms(self, x):
        c, _ = self.unpack(x)
        g = jnp.einsum('iak,qk->iqa', c, self.G0)
        v = jnp.einsum('iak,qk->iqa', c, self.G1)
        a = jnp.einsum('iak,qk->iqa', c, self.G2)
        return g, v, a

    def cs_dist(self, g):
        gg = g.reshape(-1, 3)
        def one(p):
            d2 = jnp.sum((p[None] - self.ys) ** 2, -1)
            j = jnp.argmin(d2)
            return jnp.sqrt(d2[j]), j
        d, j = jax.vmap(one)(gg)
        return d.reshape(4, self.ng), j.reshape(4, self.ng)

    def cc_dist(self, g, v):
        """distance node q of base coil i -> tangent line at the nearest node of copy (j,g)."""
        G = g[None] * self.T[:, None, None, :]     # [grp,j,q,3]
        V = v[None] * self.T[:, None, None, :]
        a = g[self.pi]                              # [np,ng,3]
        b = G[self.pg, self.pj]
        vb = V[self.pg, self.pj]
        d2 = (jnp.sum(a * a, -1)[:, :, None] + jnp.sum(b * b, -1)[:, None, :]
              - 2 * jnp.einsum('nqa,npa->nqp', a, b))
        j = jnp.argmin(d2, -1)                      # [np,ng]
        bb = jnp.take_along_axis(b, j[..., None], 1)
        tt = jnp.take_along_axis(vb, j[..., None], 1)
        spb = jnp.linalg.norm(tt, axis=-1)
        tt = tt / spb[..., None]
        de = a - bb
        s = jnp.sum(de * tt, -1)
        e = de - s[..., None] * tt
        dist = jnp.sqrt(jnp.sum(e * e, -1) + 1e-20)
        return dist, j, e / dist[..., None], s / spb

    def penalties(self, x, rho, lam):
        """value only. rho: dict-like vector [rL,rM,rK,rcc,rcs,rv]; lam: dict of shifts."""
        g, v, a = self.curve_terms(x)
        h = 2 * np.pi / self.ng
        sp = jnp.sqrt(jnp.sum(v * v, -1))
        L = jnp.sum(sp, 1) * h
        cr = cross(v, a)
        kap = jnp.sqrt(jnp.sum(cr * cr, -1) + 1e-30) / sp ** 3
        M = jnp.sum(kap ** 2 * sp, 1) * h / L
        lim = self.lim
        hin = lambda z: jnp.maximum(z, 0.0)
        ds, js = self.cs_dist(g)
        dc, jc, ec, _ = self.cc_dist(g, v)
        w = 1.0 / self.ng
        PL = 0.5 * rho[0] * hin(L.sum() - lim['L0'] + lam['L']) ** 2
        PM = 0.5 * rho[1] * jnp.sum(hin(M - lim['M0'] + lam['M']) ** 2)
        PK = 0.5 * rho[2] * w * jnp.sum(hin(kap - lim['K0'] + lam['K']) ** 2)
        PC = 0.5 * rho[3] * w * jnp.sum(hin(lim['dcc'] - dc + lam['cc']) ** 2)
        PS = 0.5 * rho[4] * w * jnp.sum(hin(lim['dcs'] - ds + lam['cs']) ** 2)
        sm = L / (2 * np.pi)
        PV = 0.5 * rho[5] * w * jnp.sum((sp / sm[:, None] - 1) ** 2)
        tot = PL + PM + PK + PC + PS + PV
        info = dict(L=L, M=M, kmax=jnp.max(kap, 1), dcc=jnp.min(dc), dcs=jnp.min(ds), pen=tot,
                    kap=kap, dc=dc, ds=ds)
        return tot, info

    def pen_model(self, x, rho, lam):
        """value, gradient, PSD Hessian model of the penalties."""
        K = self.K
        g, v, a = self.curve_terms(x)
        ng = self.ng
        h = 2 * np.pi / ng
        sp2 = jnp.sum(v * v, -1)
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
        w = 1.0 / ng
        eye = jnp.eye(3)
        # --- length
        zL = hin(L.sum() - lim['L0'] + lam['L'])
        lL = rho[0] * zL
        # --- msc
        zM = hin(M - lim['M0'] + lam['M'])
        lM = rho[1] * zM                                    # multipliers per coil
        # --- curvature derivative wrt v and a
        crh = cr / cn[..., None]
        # |v x a| derivative: d/dv = a x crh ; d/da = crh x v
        dkv = cross(a, crh) / (sp ** 3)[..., None] - 3 * kap[..., None] * v / sp2[..., None]
        dka = cross(crh, v) / (sp ** 3)[..., None]
        zK = hin(kap - lim['K0'] + lam['K'])
        # gradient wrt v,a at nodes
        coefL = lL - lM * M / L                              # d/dL_i at fixed E
        gv = coefL[:, None, None] * h * t
        # E gradient: d(kap^2 sp)
        dEv = (2 * kap * sp)[..., None] * dkv + (kap ** 2)[..., None] * t
        dEa = (2 * kap * sp)[..., None] * dka
        gv = gv + (lM / L)[:, None, None] * h * dEv
        ga = (lM / L)[:, None, None] * h * dEa
        gv = gv + (rho[2] * w * zK)[..., None] * dkv
        ga = ga + (rho[2] * w * zK)[..., None] * dka
        # speed uniformity
        sm = L / (2 * np.pi)
        us = sp / sm[:, None] - 1                            # treat sm variation too
        dsm = -jnp.sum(us * sp / sm[:, None] ** 2, 1) * w * rho[5] / (2 * np.pi)   # dP/dL_i
        gv = gv + (rho[5] * w * us / sm[:, None])[..., None] * t + dsm[:, None, None] * h * t
        # --- cs
        ds, js = self.cs_dist(g)
        es = (g - self.ys[js]) / ds[..., None]
        zS = hin(lim['dcs'] - ds + lam['cs'])
        gg = -(rho[4] * w * zS)[..., None] * es
        # ------------- block Hessian on (v,a)
        # length PSD part, coefficient clipped at zero
        cL = jnp.maximum(coefL, 0.0)
        Dvv = (cL[:, None] * h / sp)[..., None, None] * (eye - t[..., :, None] * t[..., None, :])
        # bending energy Gauss-Newton: e = cr * sp^-2.5
        s25 = sp ** -2.5
        def skew(z):   # matrix S(z) with S(z) y = z x y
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
        act = (zK > 0) * rho[2] * w
        Dvv = Dvv + act[..., None, None] * dkv[..., :, None] * dkv[..., None, :]
        Dva = Dva + act[..., None, None] * dkv[..., :, None] * dka[..., None, :]
        Daa = Daa + act[..., None, None] * dka[..., :, None] * dka[..., None, :]
        Dvv = Dvv + (rho[5] * w / sm ** 2)[:, None, None, None] * t[..., :, None] * t[..., None, :]
        acts = (zS > 0) * rho[4] * w
        Dgg = acts[..., None, None] * es[..., :, None] * es[..., None, :]
        G0, G1, G2 = self.G0, self.G1, self.G2
        def quad(PA, Dm, PB):
            return jnp.einsum('qk,iqab,ql->iakbl', PA, Dm, PB, optimize=[(0, 1), (0, 1)])
        Hc = quad(G1, Dvv, G1) + quad(G2, Daa, G2) + quad(G0, Dgg, G0)
        X = quad(G1, Dva, G2)
        Hc = Hc + X + jnp.transpose(X, (0, 3, 4, 1, 2))
        # --- cc: top-k most violated entries as explicit rows
        dc, jc, ec, sc = self.cc_dist(g, v)
        zC = hin(lim['dcc'] - dc + lam['cc'])                  # [np,ng]
        val, idx = jax.lax.top_k(zC.reshape(-1), self.kcc)
        ip = idx // ng; iq = idx % ng
        ci = jnp.asarray(self.pi)[ip]; cj = jnp.asarray(self.pj)[ip]; cg = jnp.asarray(self.pg)[ip]
        e = ec.reshape(-1, 3)[idx]
        jq = jc.reshape(-1)[idx]
        # contact point on the partner: node jq shifted along the tangent by dt
        dt = sc.reshape(-1)[idx]
        e2 = e * self.T[cg]
        # d(dist) = e.dgamma_i(q) - e2.dgamma_j(jq);   constraint z = dcc - dist
        rows = (jax.nn.one_hot(ci, 4)[:, :, None, None] * e[:, None, :, None] * G0[iq][:, None, None, :]
                - jax.nn.one_hot(cj, 4)[:, :, None, None] * e2[:, None, :, None]
                * (G0[jq] + dt[:, None] * G1[jq])[:, None, None, :])
        rows = rows.reshape(self.kcc, -1)
        wc = rho[3] * w
        gcc = -(wc * val) @ rows
        actc = (val > 0) * wc
        # ------------- gradient assembly
        gc = (jnp.einsum('iqa,qk->iak', gv, G1) + jnp.einsum('iqa,qk->iak', ga, G2)
              + jnp.einsum('iqa,qk->iak', gg, G0)).reshape(-1) + gcc
        nc = 12 * K
        H = jnp.zeros((4, 3 * K, 4, 3 * K))
        Hc = Hc.reshape(4, 3 * K, 3 * K)
        ii = jnp.arange(4)
        H = H.at[ii, :, ii, :].add(Hc)
        H = H.reshape(nc, nc)
        H = H + rows.T @ (actc[:, None] * rows)
        # rank-one parts: length, msc
        dL = jnp.einsum('iqa,qk->iak', h * t, G1).reshape(4, -1)         # per coil gradient
        dE = (jnp.einsum('iqa,qk->iak', h * dEv, G1) + jnp.einsum('iqa,qk->iak', h * dEa, G2)).reshape(4, -1)
        dM = dE / L[:, None] - (M / L)[:, None] * dL
        gl = dL.reshape(-1)
        H = H + (rho[0] * (zL > 0)) * gl[:, None] * gl[None, :]
        HM = jnp.einsum('i,ia,ib->iab', rho[1] * (zM > 0), dM, dM)
        H = H.reshape(4, 3 * K, 4, 3 * K).at[ii, :, ii, :].add(HM).reshape(nc, nc)
        PL = 0.5 * rho[0] * zL ** 2
        PM = 0.5 * rho[1] * jnp.sum(zM ** 2)
        PK = 0.5 * rho[2] * w * jnp.sum(zK ** 2)
        PC = 0.5 * wc * jnp.sum(zC ** 2)
        PS = 0.5 * rho[4] * w * jnp.sum(zS ** 2)
        PV = 0.5 * rho[5] * w * jnp.sum(us ** 2)
        info = dict(L=L, M=M, kmax=jnp.max(kap, 1), dcc=jnp.min(dc), dcs=jnp.min(ds),
                    parts=jnp.stack([PL, PM, PK, PC, PS, PV]))
        cons = dict(L=L.sum() - lim['L0'], M=M - lim['M0'], K=kap - lim['K0'], cc=lim['dcc'] - dc, cs=lim['dcs'] - ds)
        return PL + PM + PK + PC + PS + PV, gc, H, info, cons

    # ------------------------------------------------------------ full model
    def model(self, x, rho, lam):
        R, A = self.resid_jac(x)
        J = jnp.sum(R * R)
        gJ = 2 * (R @ A) / J
        HJ = 2 * (A.T @ A) / J
        P, gc, Hc, info, cons = self.pen_model(x, rho, lam)
        nc = 12 * self.K
        # currents kept inside [0.5,1.5] by a quadratic wall
        I = x[nc:]
        zu = jnp.maximum(I - 1.499, 0.0); zl = jnp.maximum(0.501 - I, 0.0)
        rI = 1e3
        P = P + 0.5 * rI * jnp.sum(zu ** 2 + zl ** 2)
        g = gJ.at[:nc].add(gc).at[nc:].add(rI * (zu - zl))
        H = HJ.at[:nc, :nc].add(Hc)
        H = H.at[jnp.arange(nc, nc + 3), jnp.arange(nc, nc + 3)].add(rI * ((zu > 0) | (zl > 0)))
        info['J'] = J
        return jnp.log(J) + P, g, H, info, cons

    def zero_lam(self):
        ng = self.ng
        return dict(L=jnp.zeros(()), M=jnp.zeros(4), K=jnp.zeros((4, ng)), cc=jnp.zeros((self.npair, ng)),
                    cs=jnp.zeros((4, ng)))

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
        nu = jnp.minimum(nu, 64.0)
        new = dict(x=xt, F=F, g=g, H=H, J=info['J'], info=info, cons=cons)
        old = {k: s[k] for k in new}
        out = jax.tree.map(lambda a, b: jnp.where(ok, a, b), new, old)
        out.update(mu=mu, nu=nu, nacc=s['nacc'] + ok)
        return out

    def run(self, s, rho, lam, niter):
        def body(i, s):
            return self.lm_step(s, rho, lam)
        return jax.lax.fori_loop(0, niter, body, s)
