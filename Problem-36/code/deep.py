"""Batched exact-type descents: many designs at once on one GPU (the method of polish7.py, reduced to what the ablation test of 1 Jan 2027, 00:00 UTC showed to matter).

Problem for one design x = (coil coefficients, three currents):   min log J(x)   subject to the bounds of check.py (guard terms included, sampled at NG nodes per coil with parabolic maxima).
One iteration = one SQP step
  * Hessian: Gauss-Newton for J, plus the positive parts of the curvature of the constraints, all of them written as sums of squares (length, bending energy, shift of a curvature peak along the
    coil, sliding of a contact point along both coils, soft maxima of |x'''| and |x''|), taken with the multipliers of the step before, plus damping mu D;
  * the quadratic programme is solved in its dual form (one unknown per selected constraint, Mehrotra interior point);
  * one correction step from the trial point (residual and constraints evaluated there, same matrices, damping MUC) removes the errors of second order;
  * exact penalty function with one weight per group of constraints, damping as in a trust-region method.
Everything is written for one design and mapped over the batch.  Results are for exploration: designs that matter are finished with polish7.py (bounds of check.py itself) and check.py."""
import os, sys
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine3 as l3
jax.config.update('jax_enable_x64', True); jax.config.update('jax_compilation_cache_dir', '/workspace/jax_cache')
cross = l3.cross
GN, PN = 32768, 1024; hG, STEP, g_ = np.pi / GN, 2 * np.pi / PN, 1e-9; CS = STEP ** 2 / 8; CE = np.pi ** 2 / GN; PP = 32.0; KAPPA = 1.49578
GROUPS = ['L', 'M', 'K', 'cc', 'v', 'd4', 'cur']; WEIGHT = jnp.array([1.6, 0.65, 0.08, 24.0, 1.0, 1.0, 5.0]);          # typical multipliers: price of a violation in units of log J
E3 = jnp.eye(3); k_ = jnp.arange(1, 17.0); K4 = jnp.asarray(np.arange(1, 17) ** 4.0); T = jnp.asarray(cb.T_GROUP)
PAIRS = [(i, j, g) for g in range(4) for i in range(4) for j in range(i + (g == 0), 4)]; PI, PJ, PG = (jnp.asarray([p[k] for p in PAIRS]) for k in range(3)); NPAIR = len(PAIRS)
nrm = lambda z: jnp.sqrt(jnp.sum(z * z, -1) + 1e-300)


def phi(t, d=0):
    a = t[..., None] * k_ + d * np.pi / 2; m = jnp.zeros(t.shape + (33,)); m = m.at[..., 1::2].set(jnp.sin(a) * k_ ** d).at[..., 2::2].set(jnp.cos(a) * k_ ** d); return m.at[..., 0].set(1.0) if d == 0 else m


def ptop(q):
    """largest value of a sampled periodic function, parabola through the three highest nodes"""
    i = jnp.argmax(q); n = q.shape[0]; a, b, c = q[i - 1], q[i], q[(i + 1) % n]; return b + (a - c) ** 2 / (8 * jnp.maximum(2 * b - a - c, 1e-12 * b + 1e-300))


def khi_(v, a, W, A): sp = jnp.sqrt(v @ v); up = sp + A * hG + g_; lo = sp - A * hG - g_; cr = cross(v, a); return (jnp.sqrt(cr @ cr + 1e-300) + up * W * hG + g_) / lo ** 3 + g_
def ks_(v, a, w): cr = cross(v, a); nc = jnp.sqrt(cr @ cr + 1e-300); sp = jnp.sqrt(v @ v); return (cr @ cross(v, w)) / nc / sp ** 3 - 3 * nc * (v @ a) / sp ** 5
def kb_(v, a, w, W, A): return jax.jvp(lambda v, a: khi_(v, a, W, A), (v, a), (a, w))[1]          # slope of the curvature bound along the coil (not of the plain curvature: on flat tops their maxima differ)
def fK(p, ir): v, a, w = p[:3], p[3:6], p[6:9]; return khi_(v, a, p[9], p[10])
def fN(p): sp = jnp.sqrt(p[:3] @ p[:3]); return khi_(p[:3], p[3:6], p[6], p[7]) ** 2 * (sp + p[7] * hG + g_)
gK, gN, gS = (jax.vmap(f) for f in (jax.value_and_grad(fK), jax.value_and_grad(fN), jax.grad(lambda p: kb_(p[:3], p[3:6], p[6:9], p[9], p[10]))))


def dualqp(Q, b, iters=40):
    """min 1/2 l'Ql - b'l, l >= 0  (Mehrotra); returns l and the final duality gap (units of log J)"""
    q = jnp.sqrt(jnp.diagonal(Q) + 1e-300); Q = Q / q[:, None] / q[None]; b = b / q; m = b.shape[0]; t = jnp.maximum(jnp.max(jnp.abs(b)), 1e-12); Qe = Q + 1e-11 * jnp.eye(m)
    def step(st):
        l, s, k, _ = st; rp = Q @ l - b - s; mu = l @ s / m; Lc = jnp.linalg.cholesky(Qe + jnp.diag(s / l)); sol = lambda r: jax.scipy.linalg.cho_solve((Lc, True), r)
        amax = lambda u, du: jnp.minimum(1.0, jnp.min(jnp.where(du < 0, -u / jnp.where(du < 0, du, -1.0), jnp.inf)))
        dl = sol(-s - rp); ds = Q @ dl + rp; a = jnp.minimum(amax(l, dl), amax(s, ds)); sg = ((l + a * dl) @ (s + a * ds) / m / mu) ** 3
        dl = sol(-s - rp - (dl * ds - sg * mu) / l); ds = Q @ dl + rp; a = jnp.minimum(1.0, 0.995 * jnp.minimum(amax(l, dl), amax(s, ds))); l, s = l + a * dl, s + a * ds; return l, s, k + 1, jnp.maximum(l @ s, jnp.max(jnp.abs(rp)) * (1 - a) / t)
    l, s, k, e = jax.lax.while_loop(lambda st: (st[2] < iters) & (st[3] > 1e-11) & jnp.isfinite(st[3]), step, (jnp.full(m, t), jnp.full(m, t), 0, jnp.asarray(1.0))); return l / q, e, k


class Deep:
    def __init__(self, nq=144, nphi=20, nth=40, NG=1024, NC=512, NT=256, KK=(12, 6), KC=96, KP=32, KH=48, tol=2e-5, mom=0.9, KR=6, muc=1000.0, dmax=0.05, mumin=1e-3, mumax=1e6, lim=None):
        self.F = l3.Engine(nq=nq, nphi=nphi, nth=nth); self.NT, self.tol, self.mom = NT, tol, mom; self.NG, self.NC, self.K1, self.K2, self.KC, self.KP, self.KH, self.KR, self.muc, self.dmax, self.mumin, self.mumax = NG, NC, KK[0], KK[1], KC, KP, KH, KR, muc, dmax, mumin, mumax
        b = cb.basis(NG, 0.0, 16); self.G = [jnp.asarray(v) for v in b[:4]]; self.sc = NG // NC; self.st = NG // NT; self.hT = 2 * np.pi / NT; self.sh = NG // 128; self.hC = 2 * np.pi / NC; self.hN = 2 * np.pi / NG; self.G4 = phi(jnp.arange(NT) * self.hT, 4); kk = KK[0] + KK[1]; self.kk = kk
        self.gid = np.concatenate([[0], [1] * 4, [2] * (4 * kk), [3] * (KC + KP), [4] * 12, [5] * 4, [6] * 10]); self.m = len(self.gid); self.onehot = jnp.asarray((self.gid[None] == np.arange(7)[:, None]) * 1.0)
        self.lim = dict(L=24.1 - 1e-8, M=5.35 - 1e-8, K=5.25 - 1e-8, cc=0.095 + 1e-10, vmin=0.1, vmax=4.0 - 1e-8, d4=5000.0); self.lim.update(lim or {})          # lim: other limits, e.g. dict(cc=-1.0) = coil-coil limit off
        self._run = jax.jit(self._loop, static_argnums=(1,)); self._ini = jax.jit(jax.vmap(self._init)); self.value = jax.jit(jax.vmap(lambda x: self.val(x)[:2]))

    def init(self, X, cc=None, dcc=0.0):
        """start of the descents; cc: coil-coil limit at the start (default: the final one), dcc: increase per accepted iteration up to the final limit (slow closing of the limit = homotopy)"""
        X = jnp.asarray(X); f = lambda v: jnp.broadcast_to(jnp.asarray(v, float), (len(X),)); return self._ini(X, f(self.lim['cc'] if cc is None else cc), f(dcc))

    # ---- geometry --------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    def nodes(self, c):
        z = [jnp.einsum('iak,qk->iqa', c, G) for G in self.G]; X, v, a, w = z; sp, na, nw = nrm(v), nrm(a), nrm(w); d4 = (nrm(jnp.swapaxes(c[..., 1::2], 1, 2)) + nrm(jnp.swapaxes(c[..., 2::2], 1, 2))) @ K4 + g_
        W = jax.vmap(ptop)(nw) + d4 * hG + g_; A = jax.vmap(ptop)(na) + W * hG + g_; lo, up = sp - (A * hG + g_)[:, None], sp + (A * hG + g_)[:, None]; kh = (nrm(cross(v, a)) + up * W[:, None] * hG + g_) / lo ** 3 + g_
        L = 2 * np.pi * jnp.mean(sp, 1); err = CE * A + g_; M = 2 * np.pi * jnp.mean(kh ** 2 * up, 1) / (L - err) + g_; return dict(X=X, v=v, a=a, w=w, sp=sp, na=na, nw=nw, d4=d4, W=W, A=A, kh=kh, L=L, err=err, M=M, **self.tops(c, kh, W, A, (v, a, w)), vlo=jnp.min(lo, 1), vup=jnp.max(up, 1), sag=A * CS + g_)

    def tops(self, c, kh, W, A, nd):
        """the K1 highest local maxima of the curvature bound of every coil, located exactly (Newton in the curve parameter), and the K2 highest samples (flat tops)"""
        hN = self.hN; sl = jax.vmap(jax.vmap(kb_, in_axes=(0, 0, 0, None, None)))(*nd, W, A); sn, kn = jnp.roll(sl, -1, 1), jnp.roll(kh, -1, 1); m = (sl > 0) & (sn <= 0); u = jnp.where(m, sl / jnp.where(m, sl - sn, 1.0), 0.0); v, i = jax.lax.top_k(jnp.where(m, jnp.maximum(kh, kn) + 0.5 * hN * jnp.minimum(sl * u, -sn * (1 - u)), -jnp.inf), self.K1); take = lambda q: jnp.take_along_axis(q, i, 1)          # a maximum lies where the slope changes its sign (two maxima in neighbouring intervals are found as well)
        b = jnp.maximum(take(kh), take(kn)); cu = jnp.maximum((take(sl) - take(sn)) / hN, 1e-9 * b); s0 = (i + take(u)) * hN; s, lo, hi = s0, (i - 0.25) * hN, (i + 1.25) * hN; at = lambda s, q: jnp.einsum('iax,ikx->ika', c, phi(s, q)); W_, A_ = (jnp.broadcast_to(z[:, None], s.shape) for z in (W, A)); sb = (i + (take(kn) > take(kh))) * hN
        fs = lambda *z: jax.vmap(jax.vmap(kb_))(*z, W_, A_); dk = lambda *z: jax.vmap(jax.vmap(lambda v, a, w, u, W, A: jax.jvp(lambda v, a, w: kb_(v, a, w, W, A), (v, a, w), (a, w, u))[1]))(*z, W_, A_)          # slope of the curvature and its derivative along the coil
        for _ in range(4): z = [at(s, q) for q in (1, 2, 3, 4)]; g, r = fs(*z[:3]), -dk(*z); s = jnp.clip(s + jnp.clip(g / jnp.maximum(r, 0.3 * cu), -hN / 2, hN / 2), lo, hi)
        z = [at(s, q) for q in (1, 2, 3, 4)]; kv = jax.vmap(jax.vmap(khi_))(z[0], z[1], W_, A_); r = -dk(*z); ok = jnp.isfinite(v); bad = ~(kv >= b) | ~ok; s = jnp.where(bad, sb, s); kv = jnp.where(ok, jnp.maximum(kv, b), 0.0); st = self.NG // 64; ks, j = jax.lax.top_k(kh[:, st // 2::st], self.K2)
        return dict(ps=jnp.concatenate([s, (j * st + st // 2) * hN], 1), pk=jnp.concatenate([kv, ks], 1), pi=jnp.concatenate([jnp.where(bad, 0.0, 1 / jnp.maximum(r, 2.0 * jnp.maximum(b, 1e-3))), jnp.zeros(j.shape)], 1), kmax=jnp.maximum(jnp.max(kv, 1), jnp.max(ks, 1)))

    def contacts(self, c, n):
        """distances of all pairs of coils: for every node of the first coil the nearest point of the second (samples), local minima refined in both parameters"""
        a = n['X'][PI][:, ::self.sc]; Z = [z[PJ] * T[PG][:, None] for z in [n[k][:, ::self.st] for k in ('X', 'v', 'a', 'w')] + [jnp.einsum('iak,qk->iqa', c, self.G4)]]; f4 = jnp.float32; a4, b4 = a.astype(f4), Z[0].astype(f4); j = jnp.argmin(sum((a4[:, :, None, k] - b4[:, None, :, k]) ** 2 for k in range(3)), -1); ia = jnp.arange(NPAIR)[:, None]          # elementwise on purpose: FP32 matrix products use TF32 (10-bit mantissa) on this GPU
        h, hT = self.hC, self.hT; Y = [z[ia, j] for z in Z]; d0, dp, dm = (jnp.sum((a - Z[0][ia, (j + o) % self.NT]) ** 2, -1) for o in (0, 1, -1)); cu = jnp.maximum(dp - 2 * d0 + dm, 1e-12); dt = jnp.clip(0.5 * hT * (dm - dp) / cu, -0.5 * hT, 0.5 * hT); cu = cu / (2 * hT * hT)          # start: parabola through the three nearest nodes
        tay = lambda Q, d: (Q[0] + d * (Q[1] + d / 2 * (Q[2] + d / 3 * (Q[3] + d / 4 * Q[4]))), Q[1] + d * (Q[2] + d / 2 * (Q[3] + d / 3 * Q[4])), Q[2] + d * (Q[3] + d / 2 * Q[4]))          # errors of 1e-7 m (third order: 3e-6 m, false minima)
        for _ in range(3): y0, y1, y2 = tay(Y, dt[..., None]); e = a - y0; yy = jnp.sum(y1 * y1, -1); dt = jnp.clip(dt + jnp.clip(jnp.sum(e * y1, -1) / jnp.maximum(yy - jnp.sum(e * y2, -1), 0.3 * cu), -hT / 4, hT / 4), -hT, hT)
        e = a - tay(Y, dt[..., None])[0]; D = nrm(e); mg = D - (n['sag'][PI] + n['sag'][PJ] + g_)[:, None]; sl = jnp.sum(e * n['v'][PI][:, ::self.sc], -1) / D; sn, Dn = jnp.roll(sl, -1, 1), jnp.roll(D, -1, 1); mi = (sl <= 0) & (sn > 0); u = jnp.where(mi, -sl / jnp.where(mi, sn - sl, 1.0), 0.0)          # a minimum lies where the slope of the distance along the first coil changes its sign (neighbouring minima are found as well)
        v, k = jax.lax.top_k(jnp.where(mi, 0.5 * h * jnp.minimum(-sl * u, sn * (1 - u)) - jnp.minimum(mg, jnp.roll(mg, -1, 1)), -jnp.inf).reshape(-1), self.KP); ip, iq = k // self.NC, k % self.NC; iM = (iq + 1) % self.NC; ci, cj, fs = c[PI[ip]], c[PJ[ip]], T[PG[ip]]; at = lambda c, t, d: jnp.einsum('kax,kx->ka', c, phi(t, d)); tn = j * hT + dt; u = u[ip, iq]; wr = lambda z: jnp.mod(z + np.pi, 2 * np.pi) - np.pi; D0, Dp = D[ip, iq], D[ip, iM]; low = Dp < D0; sb, tb, Db = (iq + low) * h, jnp.where(low, tn[ip, iM], tn[ip, iq]), jnp.minimum(D0, Dp); s0 = (iq + u) * h; t0 = tn[ip, iq] + u * wr(tn[ip, iM] - tn[ip, iq]); ss, tt = s0, t0
        for _ in range(8):                                                     # exact evaluation: where one coil is slow in its parameter the partner moves by several nodes
            x0, x1, x2 = (at(ci, ss, d) for d in range(3)); y0, y1, y2 = (at(cj, tt, d) * fs for d in range(3)); e = x0 - y0; aa = jnp.sum(x1 * x1 + e * x2, -1); bb = -jnp.sum(x1 * y1, -1); yy = jnp.sum(y1 * y1, -1); dd = jnp.maximum(yy - jnp.sum(e * y2, -1), 0.2 * yy); gs, gt = jnp.sum(e * x1, -1), -jnp.sum(e * y1, -1); q = jnp.maximum(aa - bb * bb / dd, 1e-2 * jnp.sum(x1 * x1, -1))
            us = jnp.clip(-(gs - bb * gt / dd) / q, -h / 2, h / 2); ss = jnp.clip(ss + us, (iq - 0.25) * h, (iq + 1.25) * h); tt = jnp.clip(tt - jnp.clip((gt + bb * us) / dd, -2 * hT, 2 * hT), t0 - 8 * hT, t0 + 8 * hT)
        E = nrm(at(ci, ss, 0) - at(cj, tt, 0) * fs); bad = ~(E <= Db); ss, tt, E = jnp.where(bad, sb, ss), jnp.where(bad, tb, tt), jnp.where(bad, Db, E); E = jnp.where(jnp.isfinite(v), E - (n['sag'][PI[ip]] + n['sag'][PJ[ip]] + g_), 9.0)
        _, m = jax.lax.top_k(-mg.reshape(-1), self.KC); mp, mq = m // self.NC, m % self.NC; o = dict(ip=jnp.r_[mp, ip], s=jnp.r_[mq * h, ss], t=jnp.r_[j[mp, mq] * hT + dt[mp, mq], tt])
        d = nrm(at(c[PI[o['ip']]], o['s'], 0) - at(c[PJ[o['ip']]], o['t'], 0) * T[PG[o['ip']]]) - (n['sag'][PI[o['ip']]] + n['sag'][PJ[o['ip']]] + g_); return jnp.min(d), o                                  # the bound uses exact distances of the selected points (the Taylor values have errors of 1e-6 m)

    def viol(self, x, n, cmin, lk):
        I = x[396:]; Ia = jnp.concatenate([jnp.ones(1), I]); l = self.lim; return jnp.maximum(jnp.stack([jnp.sum(n['L'] + n['err']) - l['L'], jnp.max(n['M']) - l['M'], jnp.max(n['kmax']) - l['K'], l['cc'] - cmin, jnp.maximum(jnp.max(jnp.maximum(l['vmin'], n['A'] * STEP + g_) - n['vlo']), jnp.max(n['vup']) - l['vmax']), jnp.max(n['d4']) / l['d4'] - 1, jnp.maximum(jnp.max(jnp.maximum(I - 1.5, 0.5 - I)), jnp.max(Ia - KAPPA * jnp.abs(lk @ Ia)))]), 0.0)

    def field(self, x):
        """residual vector and linking numbers"""
        F = self.F; g, v, bc, B = F.field_parts(x); return F.sw * jnp.sum(B * F.nn, -1) / jnp.sqrt(jnp.sum(B * B, -1)), jnp.round(jnp.einsum('pia,pa->i', bc, F.amp))

    def val(self, x):
        R, lk = self.field(x); c = x[:396].reshape(4, 3, 33); n = self.nodes(c); cmin, _ = self.contacts(c, n); return jnp.sum(R * R), self.viol(x, n, cmin, lk), R, lk, n, cmin

    # ---- constraints -----------------------------------------------------------------------------------------------------------------------------------------------------------------------
    def select(self, n):
        """nodes of the curvature rows (highest local maxima, then highest samples), of the speed rows; inverse second derivative of the curvature along the coil"""
        _, a = jax.lax.top_k(n['sp'][:, ::4], 2); b = jnp.argmin(n['sp'], 1)[:, None]; return dict(ps=n['ps'], ir=n['pi'], iv=jnp.concatenate([a * 4, b], 1))

    def rows(self, x, n, s, lk):
        """constraint values c <= 0 and Jacobian C[m,399]; Cw, Ca: derivatives with respect to the bounds W, A of |x'''|, |x''| of each coil"""
        c = x[:396].reshape(4, 3, 33); I = x[396:]; Ia = jnp.concatenate([jnp.ones(1), I]); l = self.lim; G0, G1, G2, G3 = self.G; kk = self.kk; i4 = jnp.arange(4); m = self.m; NG = self.NG; X = jnp.zeros((m, 4, 3, 33)); Cw, Ca = jnp.zeros((m, 4)), jnp.zeros((m, 4)); CI = jnp.zeros((m, 3)); W, A = n['W'], n['A']
        t = n['v'] / n['sp'][..., None]; dL = (2 * np.pi / NG) * jnp.einsum('iqa,qk->iak', t, G1); X = X.at[0].set(dL); Ca = Ca.at[0].set(CE); cL = jnp.sum(n['L'] + n['err']) - l['L']
        h2 = self.NG // 256; p = jnp.concatenate([n['v'][:, ::h2], n['a'][:, ::h2], jnp.broadcast_to(W[:, None, None], (4, 256, 1)), jnp.broadcast_to(A[:, None, None], (4, 256, 1))], -1).reshape(-1, 8); _, gn = gN(p); gn = gn.reshape(4, 256, 8) * (2 * np.pi / 256); De = (n['L'] - n['err'])[:, None, None]; M_ = (n['M'] - g_)[:, None, None]
        dM = (jnp.einsum('iqa,qk->iak', gn[..., :3], G1[::h2]) + jnp.einsum('iqa,qk->iak', gn[..., 3:6], G2[::h2]) - M_ * dL) / De; r1 = 1 + i4; X = X.at[r1, i4].set(dM); Cw = Cw.at[r1, i4].set(jnp.sum(gn[..., 6], 1) / De[:, 0, 0]); Ca = Ca.at[r1, i4].set((jnp.sum(gn[..., 7], 1) + M_[:, 0, 0] * CE) / De[:, 0, 0])
        bs = [phi(s['ps'].reshape(-1), q) for q in (1, 2, 3)]; co = jnp.repeat(i4, kk); p = jnp.concatenate([jnp.einsum('kax,kx->ka', c[co], q) for q in bs] + [W[co][:, None], A[co][:, None]], -1); vK, gk = gK(p, s['ir'].reshape(-1)); r2 = 5 + jnp.arange(4 * kk)
        X = X.at[r2, co].set(gk[:, :3, None] * bs[0][:, None] + gk[:, 3:6, None] * bs[1][:, None] + gk[:, 6:9, None] * bs[2][:, None]); Cw = Cw.at[r2, co].set(gk[:, 9]); Ca = Ca.at[r2, co].set(gk[:, 10])
        ip, f = s['ip'], T[PG[s['ip']]]; i, j = PI[ip], PJ[ip]; ps, pt = phi(s['s']), phi(s['t']); e = jnp.einsum('kax,kx->ka', c[i], ps) - jnp.einsum('kax,kx->ka', c[j], pt) * f; F = nrm(e); e = e / F[:, None]; nc = len(s['s']); r3 = 5 + 4 * kk + jnp.arange(nc); X = X.at[r3, i].add(-e[:, :, None] * ps[:, None]).at[r3, j].add((e * f)[:, :, None] * pt[:, None]); Ca = Ca.at[r3, i].add(CS).at[r3, j].add(CS); cC = l['cc'] + n['sag'][i] + n['sag'][j] + g_ - F
        iv = s['iv']; r4 = 5 + 4 * kk + nc + jnp.arange(12); co = jnp.repeat(i4, 3); sg = jnp.tile(jnp.array([1.0, 1.0, -1.0]), 4); nv = iv.reshape(-1); X = X.at[r4, co].set((sg[:, None] * t[co, nv])[:, :, None] * G1[nv][:, None]); mono = A * STEP + g_ > l['vmin']; Ca = Ca.at[r4, co].set(hG + jnp.where((sg < 0) & mono[co], STEP, 0.0)); spv = n['sp'][co, nv]; ag = (A * hG + g_)[co]; cV = jnp.where(sg > 0, spv + ag - l['vmax'], jnp.maximum(l['vmin'], A * STEP + g_)[co] + ag - spv)
        r5 = r4[-1] + 1 + i4; cc = c[:, :, 1:].reshape(4, 3, 16, 2); na = jnp.sqrt(jnp.sum(cc * cc, 1) + 1e-300); gD = (cc / na[:, None] * K4[None, None, :, None]).reshape(4, 3, 32) / l['d4']; X = X.at[r5, i4, :, 1:].set(gD); cD = n['d4'] / l['d4'] - 1
        r6 = r5[-1] + 1 + jnp.arange(10); CI = CI.at[r6[:3], jnp.arange(3)].set(1.0).at[r6[3:6], jnp.arange(3)].set(-1.0); sgn = jnp.sign(lk @ Ia); CI = CI.at[r6[6:]].set((jnp.eye(4) - KAPPA * sgn * lk[None])[:, 1:]); cI = jnp.concatenate([I - 1.5, 0.5 - I, Ia - KAPPA * jnp.abs(lk @ Ia)])
        # soft maxima of |x'''| and |x''|
        def soft(q, z, G): w = (q / jnp.max(q, 1, keepdims=True)) ** (PP - 1); w = w / jnp.sum(w, 1, keepdims=True); u = z / q[..., None]; return w, u, jnp.einsum('iq,iqa,qk->iak', w, u, G, optimize=[(0, 1), (0, 1)])
        sw = soft(n['nw'], n['w'], G3); sa = soft(n['na'], n['a'], G2); gW = sw[2]; gA = sa[2] + hG * gW; X = X + Cw[:, :, None, None] * gW + Ca[:, :, None, None] * gA; vK = n['pk'].reshape(-1); c_ = jnp.concatenate([cL[None], n['M'] - l['M'], vK - l['K'], cC, cV, cD, cI]); return c_, jnp.concatenate([X.reshape(m, 396), CI], 1), dict(Cw=Cw, Ca=Ca, sw=sw, sa=sa, gW=gW, gA=gA, t=t, p=p, e=e, F=F, bs=bs)

    def hess(self, x, n, s, a, lam):
        """positive part of the curvature of sum lam_i c_i as a sum of squares"""
        c = x[:396].reshape(4, 3, 33); G0, G1, G2, G3 = self.G; kk = self.kk; h = self.sh; nh = self.NG // h; w_ = 2 * np.pi / nh; lM = lam[1:5]; lK = lam[5:5 + 4 * kk]; nc = len(s['s']); lC = lam[5 + 4 * kk:5 + 4 * kk + nc]; lW = lam @ a['Cw']; lA = lam @ a['Ca']; lW = jnp.maximum(lW + lA * hG, 0.0); lA = jnp.maximum(lA, 0.0)
        v, ac, sp, t = n['v'][:, ::h], n['a'][:, ::h], n['sp'][:, ::h], a['t'][:, ::h]; P = E3 - t[..., :, None] * t[..., None, :]; g1, g2, g3 = G1[::h], G2[::h], G3[::h]
        U1 = jnp.einsum('iq,iqab,qk->iqabk', jnp.sqrt(lam[0] * w_ / sp), P, g1)                         # length
        cr = cross(v, ac); s25 = sp ** -2.5; o = jnp.zeros_like(sp); sk = lambda z: jnp.stack([jnp.stack([o, -z[..., 2], z[..., 1]], -1), jnp.stack([z[..., 2], o, -z[..., 0]], -1), jnp.stack([-z[..., 1], z[..., 0], o], -1)], -2); Ev = -sk(ac) * s25[..., None, None] - 2.5 * (cr * (s25 / sp ** 2)[..., None])[..., :, None] * v[..., None, :]; Ea = sk(v) * s25[..., None, None]
        U2 = jnp.sqrt(2 * lM / n['L'] * w_)[:, None, None, None, None] * (Ev[..., None] * g1[None, :, None, None] + Ea[..., None] * g2[None, :, None, None])                                           # bending energy
        def soft(S, G, gr, lw, top): w, u, _ = S; r = nh_ = self.NG // (2 * h); z = jnp.arange(0, self.NG, self.NG // 256); wz = w[:, z] * (self.NG // 256); return jnp.sqrt(lw[:, None] * (PP - 1) / top[:, None] * wz)[..., None, None] * (u[:, z][..., None] * G[z][None, :, None] - gr[:, None])
        U3, U4 = soft(a['sw'], G3, a['sw'][2], lW, n['W']), soft(a['sa'], G2, a['sa'][2], lA, n['A'])
        gs = gS(a['p']); bs = a['bs']; U5 = (jnp.sqrt(lK * s['ir'].reshape(-1))[:, None, None] * (gs[:, :3, None] * bs[0][:, None] + gs[:, 3:6, None] * bs[1][:, None] + gs[:, 6:9, None] * bs[2][:, None])).reshape(4, kk, 99)[:, :self.K1]
        U = jnp.concatenate([U1.reshape(4, -1, 99), U2.reshape(4, -1, 99), U3.reshape(4, -1, 99), U4.reshape(4, -1, 99), U5], 1); Hb = jnp.einsum('iqk,iql->ikl', U, U)
        # contacts: 1/2 r' M r with r = slopes of the distance along the two coils
        _, m = jax.lax.top_k(lC, self.KH); ip = s['ip'][m]; i, j, f = PI[ip], PJ[ip], T[PG[ip]]; ss, tt = s['s'][m], s['t'][m]; fs = [phi(ss, d) for d in range(3)]; ft = [phi(tt, d) for d in range(3)]; Xd = [jnp.einsum('kax,kx->ka', c[i], q) for q in fs]; Yd = [jnp.einsum('kax,kx->ka', c[j], q) * f for q in ft]; e = Xd[0] - Yd[0]; F = nrm(e); u = e / F[:, None]
        aa = jnp.sum(Xd[1] ** 2 + e * Xd[2], -1) / F; bb = -jnp.sum(Xd[1] * Yd[1], -1) / F; y2 = jnp.sum(Yd[1] ** 2, -1); dd = jnp.maximum(y2 - jnp.sum(e * Yd[2], -1), 0.2 * y2) / F; q = aa - bb * bb / dd; ref = (m >= self.KC) & (q > 0.3); iq = jnp.where(ref, 1 / jnp.maximum(q, 0.3), 0.0)
        oh = lambda k: jax.nn.one_hot(k, 4, dtype=jnp.float64); oi, oj = oh(i), oh(j); rx = lambda A, B, o: jnp.einsum('ko,ka,kx->koax', o, A, B, optimize=[(0, 1), (0, 1)])
        rs = (rx(Xd[1], fs[0], oi) - rx(Xd[1] * f, ft[0], oj)) / F[:, None, None, None] + rx(u, fs[1], oi); rt = -(rx(Yd[1], fs[0], oi) - rx(Yd[1] * f, ft[0], oj)) / F[:, None, None, None] - rx(u * f, ft[1], oj)          # d(e.X')/F, -d(e.Y')/F  (terms with the change of 1/F vanish at a minimum)
        l_ = jnp.sqrt(lC[m])[:, None, None, None]; V1 = l_ * jnp.sqrt(1 / dd)[:, None, None, None] * rt; V2 = l_ * jnp.sqrt(iq)[:, None, None, None] * (rs - (bb / dd)[:, None, None, None] * rt); V = jnp.concatenate([V1, V2]).reshape(-1, 396); Hc = V.T @ V
        H = Hc.reshape(4, 99, 4, 99).at[jnp.arange(4), :, jnp.arange(4)].add(Hb).reshape(396, 396); return 0.5 * (H + H.T)

    def metric(self, n, ell=0.1):
        h = self.NG // 256; v2 = n['sp'][:, ::h] ** 2; A2 = n['na'][:, ::h] ** 2 + (3 * v2) ** 2; G0, G1, G2 = (G[::h] for G in self.G[:3]); B = jnp.einsum('qk,ql->kl', G0, G0) / 256 / ell ** 2 + jnp.einsum('qk,iq,ql->ikl', G1, 1 / v2 / 256, G1, optimize=[(0, 1), (0, 1)]) + jnp.einsum('qk,iq,ql->ikl', G2, 1 / A2 / 256, G2, optimize=[(0, 1), (0, 1)]); return B        # [4,33,33], the same for the three components

    def addD(self, H, B, mu):
        """H + mu D"""
        i4, a3 = jnp.arange(4)[:, None], jnp.arange(3)[None]; H = H.at[:396, :396].set(H[:396, :396].reshape(4, 3, 33, 4, 3, 33).at[i4, a3, :, i4, a3, :].add(mu * B[:, None]).reshape(396, 396)); return H.at[jnp.arange(396, 399), jnp.arange(396, 399)].add(mu * 100.0)

    def moved(self, x, s, n, cmin):
        """values of the selected constraints at a trial point: curvature: highest value near the old node, contacts: nearest points found again; the first row of every list stands for the extreme value"""
        c = x[:396].reshape(4, 3, 33); l = self.lim; kk = self.kk; z = [jnp.einsum('iax,ikx->ika', c, phi(s['ps'], q)) for q in (1, 2)]; k = jax.vmap(jax.vmap(khi_))(z[0], z[1], jnp.broadcast_to(n['W'][:, None], (4, kk)), jnp.broadcast_to(n['A'][:, None], (4, kk))); df = jnp.abs(jnp.mod(n['ps'][:, None, :self.K1] - s['ps'][:, :, None] + np.pi, 2 * np.pi) - np.pi); nb = jnp.max(jnp.where(df < 10 * self.hN, n['pk'][:, None, :self.K1], 0.0), -1); k = jnp.where(jnp.arange(kk)[None] < self.K1, jnp.maximum(k, nb), k); k = k.at[:, 0].max(n['kmax'])
        i, j, f = PI[s['ip']], PJ[s['ip']], T[PG[s['ip']]]; ci, cj = c[i], c[j]; at = lambda c, t, d: jnp.einsum('kax,kx->ka', c, phi(t, d)); ss, tt = s['s'], s['t']; fr = jnp.arange(len(ss)) >= self.KC; h = self.hC
        for _ in range(3):
            X = [at(ci, ss, d) for d in range(3)]; Y = [at(cj, tt, d) * f for d in range(3)]; e = X[0] - Y[0]; yy = jnp.sum(Y[1] ** 2, -1); dd = jnp.maximum(yy - jnp.sum(e * Y[2], -1), 0.1 * yy); xx = jnp.sum(X[1] ** 2, -1); bb = -jnp.sum(X[1] * Y[1], -1); q = jnp.maximum(xx + jnp.sum(e * X[2], -1) - bb ** 2 / dd, 1e-2 * xx); gs, gt = jnp.sum(e * X[1], -1), -jnp.sum(e * Y[1], -1); us = jnp.where(fr, jnp.clip(-(gs - bb * gt / dd) / q, -h / 2, h / 2), 0.0); ss = ss + us; tt = tt + jnp.clip(-(gt + bb * us) / dd, -2 * self.hT, 2 * self.hT)
        d = nrm(at(ci, ss, 0) - at(cj, tt, 0) * f); cC = l['cc'] + n['sag'][i] + n['sag'][j] + g_ - d; cC = cC.at[0].max(l['cc'] - cmin).at[self.KC].max(l['cc'] - cmin); A = n['A']; co = jnp.repeat(jnp.arange(4), 3); sg = jnp.tile(jnp.array([1.0, 1.0, -1.0]), 4); spv = n['sp'][co, s['iv'].reshape(-1)]; ag = (A * hG + g_)[co]; fl = jnp.maximum(l['vmin'], A * STEP + g_); cV = jnp.where(sg > 0, spv + ag - l['vmax'], fl[co] + ag - spv).reshape(4, 3); cV = cV.at[:, 0].max(n['vup'] - l['vmax']).at[:, 2].max(fl - n['vlo'])
        I = x[396:]; Ia = jnp.concatenate([jnp.ones(1), I]); return jnp.concatenate([(jnp.sum(n['L'] + n['err']) - l['L'])[None], n['M'] - l['M'], (k - l['K']).reshape(-1), cC, cV.reshape(-1), n['d4'] / l['d4'] - 1, I - 1.5, 0.5 - I]), Ia

    # ---- iteration -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
    def _init(self, x, cc, dcc):
        l0 = self.lim; self.lim = dict(l0, cc=cc); J, vio, *_ = self.val(x); self.lim = l0; return dict(cc=cc, dcc=dcc, x=x, J=J, vio=vio, mu=jnp.asarray(1.0), beta=jnp.asarray(1.0), nu=jnp.array([2.0, 1.0, 0.3, 40.0, 5.0, 1.0, 5.0]), Hc=jnp.zeros((396, 396)), dp=jnp.zeros(399), rej=jnp.asarray(0), nacc=jnp.asarray(0), fresh=jnp.asarray(1.0))

    def step(self, S):
        l0 = self.lim; cc = jnp.where(S['rej'] == 0, jnp.minimum(l0['cc'], S['cc'] + S['dcc']), S['cc']); self.lim = dict(l0, cc=cc); r = self._step(S); self.lim = l0; r[0].update(cc=cc, dcc=S['dcc']); r[1]['cc'] = cc; return r

    def _step(self, S):
        F = self.F; x, mu, beta = S['x'], S['mu'], S['beta']; R, A, AI, lk = F.resid_jac_fast(x); P = R.shape[0]; J = jnp.sum(R * R); A = jnp.concatenate([A.reshape(P, 396), AI], 1); g = 2 * (R @ A) / J; HJ = 2 / J * (A.T @ A); cf = x[:396].reshape(4, 3, 33); n = self.nodes(cf); cmin, sc = self.contacts(cf, n); s = dict(self.select(n), **sc); c, C, a = self.rows(x, n, s, lk); vio = self.viol(x, n, cmin, lk); B = self.metric(n); H = HJ.at[:396, :396].add(S['Hc'])
        def qp(mu, g, c): L = jnp.linalg.cholesky(self.addD(H, B, mu)); G = jax.scipy.linalg.solve_triangular(L, jnp.concatenate([C, g[None]]).T, lower=True); y, G = G[:, -1], G[:, :-1]; lam, e, k = dualqp(G.T @ G, c - G.T @ y); return -jax.scipy.linalg.solve_triangular(L.T, y + G @ lam, lower=False), lam, e, k
        dp = S['dp']; Dp = jnp.concatenate([jnp.einsum('ikl,ial->iak', B, dp[:396].reshape(4, 3, 33)).reshape(-1), 100.0 * dp[396:]])          # proximal term centred at a fraction of the step before
        d, lam, err, kq = qp(mu, g - mu * self.mom * Dp, c - (1 - beta) * jnp.maximum(c, 0.0)); dmx = lambda d: jnp.sqrt(jnp.max(jnp.sum(jnp.einsum('iak,qk->iqa', d[:396].reshape(4, 3, 33), F.B0) ** 2, -1))); dn = dmx(d); ok = jnp.all(jnp.isfinite(d)) & (err < 1e-6) & (dn < self.dmax); d = jnp.where(ok, d, 0.0); lam = jnp.where(ok, lam, 0.0)
        zs = self.onehot @ lam; nu = jnp.maximum(S['nu'], jnp.minimum(1.5 * zs, 10 * S['nu'] + 1)); phi0 = jnp.log(J) + nu @ vio; pred = -(g @ d + 0.5 * d @ (H @ d)) + beta * (nu @ vio)
        J1, v1, R1, lk1, n1, cm1 = self.val(x + d); ph1 = jnp.log(J1) + nu @ v1; c1, Ia = self.moved(x + d, s, n1, cm1); c1 = jnp.concatenate([c1, Ia - KAPPA * jnp.abs(lk1 @ Ia)]); g1 = 2 * (R1 @ A) / J; g1 = g1.at[:396].add(S['Hc'] @ d[:396])
        e, l2, er2, _ = qp(jnp.maximum(self.muc, 10 * mu), g1, c1 - (1 - beta) * jnp.maximum(c, 0.0)); ok2 = ok & jnp.all(jnp.isfinite(e)) & (er2 < 1e-6) & (dmx(e) < self.dmax); e = jnp.where(ok2, e, 0.0); J2, v2, _, lk2, *_ = self.val(x + d + e); ph2 = jnp.log(J2) + nu @ v2
        two = ok2 & (ph2 < ph1); d, Jn, vn, ph, ln = (jnp.where(two, p, q) for p, q in ((d + e, d), (J2, J1), (v2, v1), (ph2, ph1), (lk2, lk1))); gain = phi0 - ph; acc = ok & jnp.isfinite(ph) & (gain > 0.05 * jnp.maximum(pred, 0) - self.tol) & jnp.all(ln == lk); ratio = (gain + self.tol) / (jnp.maximum(pred, 0) + self.tol)          # tol: noise of the sampled bounds
        muu = jnp.where(acc, mu / jnp.where(S['rej'] > 0, 1.0, jnp.where(ratio > 0.8, 2.0, jnp.where(ratio > 0.5, 1.2, 0.7))), mu * jnp.where(S['rej'] < 2, 3.0, 5.0)); base = jnp.array([.1, .1, .05, 2., .1, .1, .1])
        out = dict(x=jnp.where(acc, x + d, x), J=jnp.where(acc, Jn, J), vio=jnp.where(acc, vn, vio), mu=jnp.clip(muu, self.mumin, self.mumax), beta=jnp.where(acc, jnp.minimum(1.0, 2 * beta), jnp.maximum(beta * 0.5, 1e-3)), nu=jnp.where(acc, jnp.maximum(0.8 * nu, jnp.maximum(1.5 * zs, base)), S['nu']), Hc=jnp.where(ok, self.hess(x, n, s, a, lam), S['Hc'] * 0.5), dp=jnp.where(acc, d, dp * 0.5), rej=jnp.where(acc, 0, S['rej'] + 1), nacc=S['nacc'] + acc, fresh=S['fresh'] * 0)
        dead = out['rej'] >= 10; out.update(mu=jnp.where(dead, 1.0, out['mu']), beta=jnp.where(dead, 0.5, out['beta']), dp=jnp.where(dead, 0.0, out['dp']), rej=jnp.where(dead, 1, out['rej']))
        return out, dict(J=out['J'], viol=jnp.max(out['vio']), phi=jnp.log(out['J']) + WEIGHT @ out['vio'], mu=mu, pred=pred, gain=gain, acc=acc, two=two, step=dn, kq=kq, err=err, zs=zs, dJ1=jnp.log(J1 / J), dJ2=jnp.log(J2 / J), v1=v1, v2=v2)

    def _loop(self, S, n): return jax.lax.scan(lambda S, _: jax.vmap(self.step)(S), S, None, length=n)

    def run(self, S, n): return self._run(S, n)
