"""Exact polishing, version 7.  Two modes of the coil-coil constraint:
  poly=False  smooth: distance of the curves themselves (minus the sag terms of check.py).  Used for the long descents: check.py's distances are those of 1,024-gons, whose corners pin the contact
              points (almost all active contacts of a polished design sit on a corner), so that the iteration creeps along a valley with thousands of small kinks;
  poly=True   the distances of the 1,024-gons, i.e. exactly the function of check.py.  Used for the last stage.
All other constraints are check.py's own expressions (polish4: curvature peaks with envelope second derivatives, W and A as variables).  Second derivatives of the constraints are assembled
from small Hessians per node (no loop over 407 directions); after a step the constraint and field errors of second order are removed by damped corrections with the same matrices."""
import os, sys, json, time
for _k in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'): os.environ.setdefault(_k, '2')
os.environ.setdefault('XLA_PYTHON_CLIENT_PREALLOCATE', 'false')
if 'deterministic_ops' not in os.environ.get('XLA_FLAGS', ''): os.environ['XLA_FLAGS'] = (os.environ.get('XLA_FLAGS', '') + ' --xla_gpu_deterministic_ops=true').strip()
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, jax, jax.numpy as jnp
import coilbase as cb, lm_engine2 as le, geom_exact as ge, gen, polish2, polish6 as p6
from geom_exact import cross, PI, PJ, PG, T, YS, V1, V2, V3, P0
from polish2 import qp, metric, over, nrm, pad, viol_exact, K4, GROUPS, g_
from polish6 import amps, sums, segmat, basis4, load, GN, PN, hG, STEP, KS, KV, WIN, CAP
(K1, K2), (W1, W2), (A1, A2) = (16, 40), (20, 12), (12, 28); KK, KW, KA = K1 + K2, W1 + W2, A1 + A2          # per coil: highest local maxima + highest samples on a coarse grid (flat tops) of the curvature, |x'''|, |x''|
KC, KP, KR, NH = 416, 96, 24, 512                                                    # contact rows: samples along the strands, refined local minima (KR per pair at most); nodes of the sums in the Hessian
GID = np.concatenate([[0], [1] * 4, [2] * (4 * KK), [3] * (KC + KP), [4] * KS, [5] * (8 * KV), [6] * 4, [7] * 10, [8] * (4 * KW), [9] * (4 * KA)]).astype(int)
_b = cb.basis(NH); H1, H2 = jnp.asarray(_b[1]), jnp.asarray(_b[2]); k_ = jnp.arange(1, 17.0); sg = jax.lax.stop_gradient; DMIN = 0.3
NP_ = len(np.asarray(PI))


def peaks(q, P, S, step):
    """nodes of the P highest local maxima with the second derivative along the coil, then the S highest samples at every step-th node (second derivative "infinite": fixed nodes)"""
    n = q.shape[0]; m = (q > jnp.roll(q, 1)) & (q >= jnp.roll(q, -1)); _, i = jax.lax.top_k(jnp.where(m, q, -jnp.inf), P); d = 12; r = (q[(i + d) % n] - 2 * q[i] + q[(i - d) % n]) / (d * 2 * np.pi / n) ** 2; _, j = jax.lax.top_k(q[::step], S); return jnp.r_[i, j * step], jnp.r_[jnp.maximum(-r, CAP * 100 * jnp.abs(q[i])), jnp.full(S, 1e30)]


def coil(c):
    """check.py's bounds of one coil and the selected nodes"""
    d4 = amps(c) @ K4 + g_; v, a, w = V1 @ c.T, V2 @ c.T, V3 @ c.T; sp, na, nw = nrm(v), nrm(a), nrm(w)
    W = jnp.max(nw) + d4 * hG + g_; A = jnp.max(na) + W * hG + g_; lo = sp - A * hG - g_; up = sp + A * hG + g_; khi = (nrm(cross(v, a)) + up * W * hG + g_) / lo ** 3 + g_
    L = 2 * np.pi * jnp.mean(sp); err = np.pi ** 2 * A / GN + g_; M = 2 * np.pi * jnp.mean(khi ** 2 * up) / (L - err) + g_
    ex = dict(d4=d4, vmin=jnp.min(lo), vmax=jnp.max(up), mono=jnp.min(lo) - A * STEP - g_, kmax=jnp.max(khi), msc=M, L=L + err, cover=jnp.max(up) * STEP / 2 + g_, sag=A * STEP ** 2 / 8 + g_, acc=A, jerk=W)
    (ik, rk), (iw, rw), (ia, ra) = peaks(khi, K1, K2, 64), peaks(nw, W1, W2, 128), peaks(na, A1, A2, 128); return ex, dict(ik=ik, rk=rk, iw=iw, rw=rw, ia=ia, ra=ra, iv=jax.lax.top_k(-sp[::8], KV)[1] * 8, iu=jax.lax.top_k(sp[::8], KV)[1] * 8)


def phi(t, d=0):
    """basis functions (derivative d) at arbitrary parameters"""
    a = t[..., None] * k_ + d * np.pi / 2; m = jnp.zeros(t.shape + (33,)); m = m.at[..., 1::2].set(jnp.sin(a) * k_ ** d).at[..., 2::2].set(jnp.cos(a) * k_ ** d); return m.at[..., 0].set(1.0) if d == 0 else m


def at(c, t, d=0): return jnp.einsum('...ax,...x->...a', c, phi(t, d))               # c[...,3,33], t[...]


def newton_t(X, cj, f, t, n=3):
    """nearest point of curve j (images: factor f) to the fixed points X"""
    t0 = t
    for _ in range(n):
        Y, Y1, Y2 = (at(cj, t, d) * f for d in range(3)); e = X - Y; h = jnp.sum(Y1 * Y1, -1) - jnp.sum(e * Y2, -1); t = t + jnp.clip(jnp.sum(e * Y1, -1) / jnp.maximum(h, 0.2 * jnp.sum(Y1 * Y1, -1)), -STEP, STEP)
    return jnp.clip(t, t0 - 6 * STEP, t0 + 6 * STEP)


def newton_st(ci, cj, f, s, t, n=5, w=1.0):
    """local minimum of the distance of two curves from a start close to it"""
    s0 = s
    for _ in range(n):
        X, X1, X2 = (at(ci, s, d) for d in range(3)); Y, Y1, Y2 = (at(cj, t, d) * f for d in range(3)); e = X - Y; a = jnp.sum(X1 * X1 + e * X2, -1); b = -jnp.sum(X1 * Y1, -1); d = jnp.sum(Y1 * Y1 - e * Y2, -1); d = jnp.maximum(d, 0.2 * jnp.sum(Y1 * Y1, -1)); q = jnp.maximum(a - b * b / d, 1e-3)
        gs, gt = jnp.sum(e * X1, -1), -jnp.sum(e * Y1, -1); ds = jnp.clip(-(gs - b * gt / d) / q, -w * STEP, w * STEP); s = s + ds; t = t + jnp.clip(-(gt + b * ds) / d, -3 * w * STEP, 3 * w * STEP)
    return jnp.clip(s, s0 - 8 * STEP, s0 + 8 * STEP), t


def contacts_smooth(c, sag):
    X = jnp.einsum('iak,qk->iqa', c, P0); s0 = jnp.arange(PN) * STEP
    def pair(q):
        a, b = X[q[0]], X[q[1]] * T[q[2]]; f = T[q[2]]; D2 = jnp.sum(a * a, -1)[:, None] + jnp.sum(b * b, -1)[None] - 2 * a @ b.T; t = newton_t(a, c[q[1]][None], f, jnp.argmin(D2, 1) * STEP); D = nrm(a - at(c[q[1]][None], t) * f)
        m = (D < jnp.roll(D, 1)) & (D <= jnp.roll(D, -1)); v, k = jax.lax.top_k(jnp.where(m, -D, -jnp.inf), KR); Dm, Dp = jnp.roll(D, 1)[k], jnp.roll(D, -1)[k]; h = jnp.clip(0.5 * (Dm - Dp) / jnp.maximum(Dm - 2 * D[k] + Dp, 1e-300), -0.5, 0.5); dt = jnp.where(h > 0, jnp.roll(t, -1)[k] - t[k], t[k] - jnp.roll(t, 1)[k]); dt = jnp.mod(dt + np.pi, 2 * np.pi) - np.pi; s1, t1 = newton_st(c[q[0]][None], c[q[1]][None], f, s0[k] + h * STEP, t[k] + h * dt); E = nrm(at(c[q[0]][None], s1) - at(c[q[1]][None], t1) * f); bad = ~(E <= D[k]); s1, t1, E = jnp.where(bad, s0[k], s1), jnp.where(bad, t[k], t1), jnp.where(bad, D[k], E); E = jnp.where(jnp.isfinite(v), E, 9.0)
        return D, t, E, s1, t1
    D, t, E, s1, t1 = jax.vmap(pair)((PI, PJ, PG)); g = (sag[PI] + sag[PJ] + g_)[:, None]; bd = jnp.minimum(jnp.min(D - g, 1), jnp.min(E - g, 1))
    _, k = jax.lax.top_k(-(D - g).reshape(-1), KC); _, m = jax.lax.top_k(-(E - g).reshape(-1), KP)
    return bd, dict(ip=jnp.r_[k // PN, m // KR], s=jnp.r_[(k % PN) * STEP, s1.reshape(-1)[m]], t=jnp.r_[t.reshape(-1)[k], t1.reshape(-1)[m]])


def contacts_poly(c, sag):
    """segment distances of the 1,024-gons for the segments near the nearest nodes (from both sides)"""
    X = jnp.einsum('iak,qk->iqa', c, P0); of = jnp.arange(-3, 3)
    def seg(a, a1, b, b1):                                                   # squared distance of segments, arrays of the same shape
        u, v, w = a1 - a, b1 - b, a - b; uu, vv, uv, uw, vw = (jnp.sum(p * q, -1) for p, q in ((u, u), (v, v), (u, v), (u, w), (v, w))); cl = lambda z: jnp.clip(z, 0.0, 1.0); den = uu * vv - uv ** 2; ok = den > 1e-14 * uu * vv; dn = jnp.where(ok, den, 1.0); p0, q0 = (uv * vw - vv * uw) / dn, (uu * vw - uv * uw) / dn; ok = ok & (p0 >= 0) & (p0 <= 1) & (q0 >= 0) & (q0 <= 1)
        z = lambda p, q: jnp.sum((w + p[..., None] * u - q[..., None] * v) ** 2, -1); o, l = jnp.zeros_like(uu), jnp.ones_like(uu); return jnp.minimum(jnp.where(ok, z(p0, q0), jnp.inf), jnp.minimum(jnp.minimum(z(o, cl(vw / vv)), z(l, cl((vw + uv) / vv))), jnp.minimum(z(cl(-uw / uu), o), z(cl((uv - uw) / uu), l))))
    def pair(q):
        a, b = X[q[0]], X[q[1]] * T[q[2]]; a1, b1 = jnp.roll(a, -1, 0), jnp.roll(b, -1, 0); D2 = jnp.sum(a * a, -1)[:, None] + jnp.sum(b * b, -1)[None] - 2 * a @ b.T; j = jnp.argmin(D2, 1); i = jnp.argmin(D2, 0); n = jnp.arange(PN)
        J = (j[:, None] + of) % PN; Ia = jnp.broadcast_to(n[:, None], J.shape); I2 = (i[:, None] + of) % PN; J2 = jnp.broadcast_to(n[:, None], I2.shape); I_, J_ = jnp.concatenate([Ia, I2]), jnp.concatenate([J, J2]); d = seg(a[I_], a1[I_], b[J_], b1[J_])
        gap = jnp.abs((J2 - j[I2] + PN // 2) % PN - PN // 2); d = d.at[PN:].set(jnp.where(gap <= 3, jnp.inf, d[PN:])); v, k = jax.lax.top_k(-d, 2); return jnp.sqrt(-v), jnp.take_along_axis(I_, k, 1), jnp.take_along_axis(J_, k, 1)
    D, I_, J_ = jax.vmap(pair)((PI, PJ, PG)); g = (sag[PI] + sag[PJ] + g_)[:, None, None]; _, k = jax.lax.top_k(-(D - g).reshape(-1), KC + KP); return jnp.min(D - g, (1, 2)), dict(ip=k // (4 * PN), s=I_.reshape(-1)[k], t=J_.reshape(-1)[k])


def evaluate(x, poly):
    c = x[:396].reshape(4, 3, 33); ex, sel = jax.vmap(coil)(c); cc, sc = (contacts_poly if poly else contacts_smooth)(c, ex['sag']); X = jnp.einsum('iak,qk->iqa', c, P0[::8])
    def clear(p): d2 = jnp.sum(p * p, -1)[:, None] + jnp.sum(YS * YS, -1)[None] - 2 * p @ YS.T; j = jnp.argmin(d2, 1); return nrm(p - YS[j]), j
    cd, cj = jax.vmap(clear)(X); b = cd - ex['cover'][:, None] - ge.SCOV - g_; _, m = jax.lax.top_k(-b.reshape(-1), KS); return dict(ex, cc=cc, cs=jnp.min(b, 1), Ltot=jnp.sum(ex['L'])), dict(sel, **sc, cn=m, cy=cj.reshape(-1)[m])


# ---- constraint rows as functions of a few local quantities ----------------------------------------------------------------------------------------------------------------------------------
def khi_(v, a, W, A): sp = jnp.sqrt(v @ v); up = sp + A * hG + g_; lo = sp - A * hG - g_; cr = cross(v, a); return (jnp.sqrt(cr @ cr + 1e-300) + up * W * hG + g_) / lo ** 3 + g_
def ks_(v, a, w): cr = cross(v, a); nc = jnp.sqrt(cr @ cr + 1e-300); sp = jnp.sqrt(v @ v); return (cr @ cross(v, w)) / nc / sp ** 3 - 3 * nc * (v @ a) / sp ** 5
def fK(p, r, k0): v, a, w = p[:3], p[3:6], p[6:9]; return khi_(v, a, p[9], p[10]) + (ks_(v, a, w) - k0) ** 2 / (2 * r)
def fQ(p, r, k0): w, u = p[:3], p[3:6]; n = jnp.sqrt(w @ w); return n + (w @ u / n - k0) ** 2 / (2 * r)           # |w| along the curve, u = w'


def fS(q, M, r0):
    """distance of two curves near (s, t): value, gradient and Hessian of the local minimum; q = (X, X', Y, Y')"""
    X, X1, Y, Y1 = q[:3], q[3:6], q[6:9], q[9:]; e = X - Y; F = jnp.sqrt(e @ e); r = jnp.array([e @ X1, -(e @ Y1)]) / F - r0; return F - 0.5 * r @ M @ r


def fP(q):
    """distance of two segments; q = (a0, a1, b0, b1)"""
    u, v, w = q[3:6] - q[:3], q[9:] - q[6:9], q[:3] - q[6:9]; uu, vv, uv, uw, vw = u @ u, v @ v, u @ v, u @ w, v @ w; cl = lambda z: jnp.clip(z, 0.0, 1.0); den = uu * vv - uv ** 2; ok = den > 1e-14 * uu * vv; dn = jnp.where(ok, den, 1.0); p0, q0 = (uv * vw - vv * uw) / dn, (uu * vw - uv * uw) / dn; ok = ok & (p0 >= 0) & (p0 <= 1) & (q0 >= 0) & (q0 <= 1)
    P = jnp.stack([jnp.where(ok, p0, 0.0), 0.0, 1.0, cl(-uw / uu), cl((uv - uw) / uu)]); Q = jnp.stack([jnp.where(ok, q0, cl(vw / vv)), cl(vw / vv), cl((vw + uv) / vv), 0.0, 1.0]); m = jnp.argmin(jnp.sum((w[None] + P[:, None] * u - Q[:, None] * v) ** 2, -1)); fr = (m == 0) & (den > 0.02 * uu * vv)
    p, z = P[m], Q[m]; p, z = jnp.where(fr, p, sg(p)), jnp.where(fr, z, sg(z)); e = w + p * u - z * v; return jnp.sqrt(e @ e)


def rows(c, s, poly):
    """local quantities q[K,12] of the contact rows"""
    i, j, f = PI[s['ip']], PJ[s['ip']], T[PG[s['ip']]]
    if poly: b = lambda co, n: jnp.einsum('kax,kx->ka', c[co], P0[n % PN]); return jnp.concatenate([b(i, s['s']), b(i, s['s'] + 1), b(j, s['t']) * f, b(j, s['t'] + 1) * f], 1)
    return jnp.concatenate([at(c[i], s['s']), at(c[i], s['s'], 1), at(c[j], s['t']) * f, at(c[j], s['t'], 1) * f], 1)


def contact_model(c, s):
    """constants of fS: inverse second derivatives of the distance along the curves (samples: only t moves; refined minima: s and t)"""
    i, j, f = PI[s['ip']], PJ[s['ip']], T[PG[s['ip']]]; X, X1, X2 = (at(c[i], s['s'], d) for d in range(3)); Y, Y1, Y2 = (at(c[j], s['t'], d) * f for d in range(3)); e = X - Y; F = nrm(e); a = jnp.sum(X1 * X1 + e * X2, -1) / F; b = -jnp.sum(X1 * Y1, -1) / F; d = jnp.maximum(jnp.sum(Y1 * Y1 - e * Y2, -1), 0.2 * jnp.sum(Y1 * Y1, -1)) / F
    q = jnp.maximum(a - b * b / d, DMIN); ref = (jnp.arange(len(i)) >= KC) & (a - b * b / d > DMIN); iq = jnp.where(ref, 1 / q, 0.0); M = jnp.stack([jnp.stack([iq, -iq * b / d], -1), jnp.stack([-iq * b / d, 1 / d + iq * (b / d) ** 2], -1)], -2); r0 = jnp.stack([jnp.sum(e * X1, -1), -jnp.sum(e * Y1, -1)], -1) / F[:, None]; return M, r0


def small(c, s, poly):
    """constants (peak positions, reference slopes) that belong to the lists of constraints"""
    v, a, w = (jnp.einsum('iqk,iak->iqa', V[s['ik']], c) for V in (V1, V2, V3)); K0 = jax.vmap(jax.vmap(ks_))(v, a, w); w, u = jnp.einsum('iqk,iak->iqa', V3[s['iw']], c), jnp.einsum('iqk,iak->iqa', basis4(s['iw']), c); W0 = jnp.sum(w * u, -1) / nrm(w); a, w = jnp.einsum('iqk,iak->iqa', V2[s['ia']], c), jnp.einsum('iqk,iak->iqa', V3[s['ia']], c); A0 = jnp.sum(a * w, -1) / nrm(a)
    d = dict(K0=K0, W0=W0, A0=A0)
    if not poly: d['M'], d['r0'] = contact_model(c, s)
    return d


def cons(y, lag, s, k, lim, poly, trial=False):
    """selected constraints c(y) <= 0 in the order of GID; y = (x, W / W_base - 1, A / A_base - 1)"""
    x, W, A = y[:399], lag['Wb'] * (1 + y[399:403]), lag['Ab'] * (1 + y[403:407]); c = x[:396].reshape(4, 3, 33); I = x[396:]; at_ = lambda V, n: jnp.einsum('iqk,iak->iqa', V[n], c); L, M = sums(c, A, W); ex = lambda z, n: jnp.broadcast_to(z[:, None, None], (4, n, 1)); v2 = lambda f: jax.vmap(jax.vmap(f))
    if trial:                                                                 # highest value in a window around the old peak; contact points move along
        def kh(v, a): sp = nrm(v); A_, W_ = A[:, None, None], W[:, None, None]; up = sp + A_ * hG + g_; lo = sp - A_ * hG - g_; return (nrm(cross(v, a)) + up * W_ * hG + g_) / lo ** 3 + g_
        wn = lambda i, P: (i[..., None] + WIN * (jnp.arange(i.shape[1]) < P)[None, :, None]) % GN; at3 = lambda V, n: jnp.einsum('iqmk,iak->iqma', V[n], c); khi = jnp.max(kh(at3(V1, wn(s['ik'], K1)), at3(V2, wn(s['ik'], K1))), -1); qw = jnp.max(nrm(at3(V3, wn(s['iw'], W1))), -1); qa = jnp.max(nrm(at3(V2, wn(s['ia'], A1))), -1)
        if poly: dc = jax.vmap(fP)(rows(c, s, True))
        else:
            i, j, f = PI[s['ip']], PJ[s['ip']], T[PG[s['ip']]]; X = at(c[i[:KC]], s['s'][:KC]); t1 = newton_t(X, c[j[:KC]], f[:KC], s['t'][:KC]); s2, t2 = newton_st(c[i[KC:]], c[j[KC:]], f[KC:], s['s'][KC:], s['t'][KC:]); dc = jnp.r_[nrm(X - at(c[j[:KC]], t1) * f[:KC]), nrm(at(c[i[KC:]], s2) - at(c[j[KC:]], t2) * f[KC:])]
    else:
        khi = v2(fK)(jnp.concatenate([at_(V1, s['ik']), at_(V2, s['ik']), at_(V3, s['ik']), ex(W, KK), ex(A, KK)], -1), s['rk'], k['K0']); qw = v2(fQ)(jnp.concatenate([at_(V3, s['iw']), jnp.einsum('iqk,iak->iqa', basis4(s['iw']), c)], -1), s['rw'], k['W0']); qa = v2(fQ)(jnp.concatenate([at_(V2, s['ia']), at_(V3, s['ia'])], -1), s['ra'], k['A0'])
        q = rows(c, s, poly); dc = jax.vmap(fP)(q) if poly else jax.vmap(fS)(q, k['M'], k['r0'])
    sag = A * STEP ** 2 / 8 + g_; dc = lim['cc'] + (sag[PI] + sag[PJ])[s['ip']] + g_ - dc; co, no = s['cn'] // (PN // 8), s['cn'] % (PN // 8) * 8; dS = lim['cs'] + lag['cover'][co] + ge.SCOV + g_ - nrm(jnp.einsum('kax,kx->ka', c[co], P0[no]) - YS[s['cy']])
    vf = jnp.maximum(lim['vmin'], A * STEP + g_) + A * hG + g_; V = jnp.concatenate([vf[:, None] - nrm(at_(V1, s['iv'])), nrm(at_(V1, s['iu'])) + (A * hG + g_)[:, None] - lim['vmax']], 1); d4 = amps(c) @ K4 + g_
    cG = (qw + (d4 * hG + g_ - W)[:, None]) / lag['Wb'][:, None]; cA = (qa + (W * hG + g_ - A)[:, None]) / lag['Ab'][:, None]
    if trial:                                                                 # the first row of every list stands for the highest value on the whole coil (new peaks, peaks that left their window)
        cG = cG.at[:, 0].max((lag['W'] - W) / lag['Wb']); cA = cA.at[:, 0].max((lag['A'] + (W - lag['W']) * hG - A) / lag['Ab']); khi = khi.at[:, 0].max(lag['kmax'])
    return jnp.concatenate([(L + lag['dL'] - lim['L'])[None], M + lag['dM'] - lim['M'], (khi - lim['K']).reshape(-1), dc, dS, V.reshape(-1), (d4 - lim['d4']) / 5000.0, I - 1.5, 0.5 - I, over(I, lag['lk']), cG.reshape(-1), cA.reshape(-1)])


E3 = jnp.eye(3)
def spread(Bs, n2=0):
    """map from the 99 coefficients (+2: W, A) of a coil to local quantities: list of basis rows [Q,33] -> [Q, 3 len + n2, 101]"""
    Q = Bs[0].shape[0]; m = jnp.concatenate([jnp.einsum('qk,ab->qabk', B, E3).reshape(Q, 3, 99) for B in Bs], 1); m = jnp.concatenate([m, jnp.zeros((Q, m.shape[1], 2))], 2); return m if n2 == 0 else jnp.concatenate([m, jnp.broadcast_to(jnp.zeros((2, 101)).at[0, 99].set(1.0).at[1, 100].set(1.0), (Q, 2, 101))], 1)


SM = spread([H1, H2], 2)                                                      # (v, a, W, A) at the NH nodes


def hess_cons(x, lag, s, k, lam, poly):
    """Hessian of sum lam_i c_i(y): blocks per coil and contact terms"""
    c = x[:396].reshape(4, 3, 33); W, A = lag['Wb'], lag['Ab']; lM, lK, lC, lG, lA = lam[1:5], lam[GKi].reshape(4, KK), lam[GCi], lam[GGi].reshape(4, KW), lam[GAi].reshape(4, KA)
    def one(c, W, A, lM, lK, lG, lA, ik, rk, K0, iw, rw, W0, ia, ra, A0):
        ct = lambda S, h: jnp.einsum('qmi,qmj->ij', S, jnp.einsum('qmn,qnj->qmj', h, S)); z = lambda B: B @ c.T; o = lambda n: jnp.broadcast_to(jnp.array([W, A]), (n, 2))
        p = jnp.concatenate([z(H1), z(H2), o(NH)], 1); fN = lambda p: khi_(p[:3], p[3:6], p[6], p[7]) ** 2 * (jnp.sqrt(p[:3] @ p[:3]) + p[7] * hG + g_); w = 2 * np.pi / NH; n, gn, hn = (jax.vmap(f)(p) for f in (fN, jax.grad(fN), jax.hessian(fN)))
        sp = nrm(p[:, :3]); th = p[:, :3] / sp[:, None]; hD = jnp.zeros((NH, 8, 8)).at[:, :3, :3].set((E3 - th[:, :, None] * th[:, None, :]) / sp[:, None, None]); N, D = w * jnp.sum(n), w * jnp.sum(sp) - np.pi ** 2 * A / GN - g_; eA = jnp.zeros(101).at[100].set(np.pi ** 2 / GN)
        gN = w * jnp.einsum('qmi,qm->i', SM, gn); gD = w * jnp.einsum('qmi,qm->i', SM[:, :3], th) - eA; HD = w * ct(SM, hD); HM = w * ct(SM, hn) / D - (jnp.outer(gN, gD) + jnp.outer(gD, gN)) / D ** 2 + 2 * N * jnp.outer(gD, gD) / D ** 3 - N * HD / D ** 2; H = lM * HM + lam[0] * HD
        B = [V1[ik], V2[ik], V3[ik]]; H = H + ct(spread(B, 2), lK[:, None, None] * jax.vmap(jax.hessian(fK))(jnp.concatenate([z(b) for b in B] + [o(KK)], 1), rk, K0))
        B = [V3[iw], basis4(iw)]; H = H + ct(spread(B), lG[:, None, None] / W * jax.vmap(jax.hessian(fQ))(jnp.concatenate([z(b) for b in B], 1), rw, W0)); B = [V2[ia], V3[ia]]; H = H + ct(spread(B), lA[:, None, None] / A * jax.vmap(jax.hessian(fQ))(jnp.concatenate([z(b) for b in B], 1), ra, A0))
        d4 = lambda c, f: jnp.einsum('ak,k->ak', c, f); o1, o2 = c[:, 1::2], c[:, 2::2]                    # amplitudes: Hessian of |s_k| k^4 is (1 - s s') / |s|
        def ha(v): r = jnp.sqrt(jnp.sum(v * v, 0) + 1e-300); u = v / r; return K4 / r * (E3[:, :, None] - u[:, None] * u[None])
        i1, i2 = 1 + 2 * jnp.arange(16), 2 + 2 * jnp.arange(16); Hd = jnp.zeros((3, 33, 3, 33)); h1, h2 = ha(o1), ha(o2)
        for a in range(3):
            for b in range(3): Hd = Hd.at[a, i1, b, i1].set(h1[a, b]).at[a, i2, b, i2].set(h2[a, b])
        return H.at[:99, :99].add(jnp.sum(lG) / W * hG * Hd.reshape(99, 99))
    Hb = jax.vmap(one)(c, W, A, lM, lK, lG, lA, s['ik'], s['rk'], k['K0'], s['iw'], s['rw'], k['W0'], s['ia'], s['ra'], k['A0']); sc = jnp.concatenate([jnp.ones((4, 99)), W[:, None], A[:, None]], 1); Hb = Hb * sc[:, :, None] * sc[:, None, :]
    _, m = jax.lax.top_k(lC, 128); sm = {q: s[q][m] for q in ('ip', 's', 't')}; i, j, f = PI[sm['ip']], PJ[sm['ip']], T[PG[sm['ip']]]; q = rows(c, sm, poly); h = jax.vmap(jax.hessian(fP))(q) if poly else jax.vmap(jax.hessian(fS))(q, k['M'][m], k['r0'][m]); h = -lC[m][:, None, None] * h
    b = [P0[sm['s'] % PN], P0[(sm['s'] + 1) % PN], P0[sm['t'] % PN], P0[(sm['t'] + 1) % PN]] if poly else [phi(sm['s']), phi(sm['s'], 1), phi(sm['t']), phi(sm['t'], 1)]; hi, hj = jax.nn.one_hot(i, 4, dtype=jnp.float64), jax.nn.one_hot(j, 4, dtype=jnp.float64)
    F = jnp.concatenate([jnp.einsum('ko,kx,ab->kaobx', hi, b[0], E3), jnp.einsum('ko,kx,ab->kaobx', hi, b[1], E3), jnp.einsum('ko,kx,ab,ka->kaobx', hj, b[2], E3, f), jnp.einsum('ko,kx,ab,ka->kaobx', hj, b[3], E3, f)], 1).reshape(128 * 12, 396); Hc = F.T @ jnp.einsum('kmn,knx->kmx', h, F.reshape(128, 12, 396)).reshape(-1, 396)
    H = jnp.zeros((407, 407)).at[:396, :396].set(Hc)
    for i in range(4): n = jnp.r_[99 * i + jnp.arange(99), 399 + i, 403 + i]; H = H.at[jnp.ix_(n, n)].add(Hb[i])
    return 0.5 * (H + H.T)


GKi, GCi, GGi, GAi = (jnp.asarray(np.where(GID == g)[0]) for g in (2, 3, 8, 9))


def absval(H, D, floor):
    """|H| in the metric D"""
    L = jnp.linalg.cholesky(D); A = jax.scipy.linalg.solve_triangular(L, jax.scipy.linalg.solve_triangular(L, H, lower=True).T, lower=True); w, V = jnp.linalg.eigh(0.5 * (A + A.T)); B = L @ V; return (B * jnp.maximum(jnp.abs(w), floor)) @ B.T, w


class Polisher(p6.Polisher):
    def __init__(self, poly=True, floor=0.003, dcc=0.0):
        """dcc: additional coil-coil distance (smooth mode)"""
        self.met = jax.jit(metric); self.floor = floor; self.poly = poly; self.E = E = le.Engine(nq=256, nphi=32, nth=64); self.D = E.D
        self.lim = lim = dict(L=24.1 - 1e-9, M=5.35 - 1e-9, K=5.25 - 1e-9, cc=0.095 + 1e-11 + dcc, cs=0.2 + 1e-10, vmin=0.1 + 1e-9, vmax=4.0 - 1e-9, d4=5000.0 - 1e-5)
        def fe(x):
            ex, sel = evaluate(x, poly); c = x[:396].reshape(4, 3, 33); L, M = sums(c, ex['acc'], ex['jerk']); J, gJ = jax.value_and_grad(E.J_only)(x); return J, dict(gJ=gJ, A=ex['acc'], W=ex['jerk'], Ab=ex['acc'], Wb=ex['jerk'], dL=ex['Ltot'] - L, dM=ex['msc'] - M, cover=ex['cover'], kmax=ex['kmax'], sel=dict(sel, **small(c, sel, poly))), ex
        def lin(x, lag, Jk):
            J, gJ, HJ = E.hess_J(x); y0 = jnp.concatenate([x, jnp.zeros(8)]); s = lag['sel']; f = lambda y: cons(y, lag, s, s, lim, poly); return J, gJ / Jk, HJ / Jk, s, f(y0), jax.jacfwd(f)(y0)
        self._fe, self.lin, self.qp = jax.jit(fe), jax.jit(lin), jax.jit(qp); self.hc = jax.jit(lambda x, lag, s, lam: hess_cons(x, lag, s, s, lam, poly)); self.cons = jax.jit(lambda y, lag, s: cons(y, lag, s, s, lim, poly)); self.trial = jax.jit(lambda y, lag, s: cons(y, lag, s, s, lim, poly, True)); self.viol = jax.jit(lambda ex, x: viol_exact(ex, x, lim)); self.margins = jax.jit(ge.margins)
        self.dspl = jax.jit(lambda d: jnp.max(nrm(jnp.einsum('iak,qk->iqa', d[:396].reshape(4, 3, 33), E.B0)))); self.absval = jax.jit(absval); self.full = jax.jit(lambda x: p6.exact(x)[0])
        self.corr = jax.jit(lambda gJ, J, Hc, d: jnp.concatenate([gJ / J, jnp.zeros(8)]) + Hc @ d)

    def run(self, x, maxit=80, mu=1.0, tol=1e-7, verbose=1, tmax=1e9, dmax=0.05, mumin=1e-4, rounds=3, state=None, muc=1000.0, mom=0.9, up=3.0, down=2.0):
        """SQP iterations.  A step is the solution d of the damped QP and up to `rounds` corrections e: gradient and constraint values at the trial point, same matrices, damping muc >> mu, so that
        they act on the stiff directions only.  Stops after three steps that gain less than tol."""
        self.setup(x); x = jnp.asarray(x); t0 = time.time(); J, lag, ex = self.f_eval(x); J = float(J); vio = np.maximum(np.asarray(self.viol(ex, x)), 0); nu = np.array([2., 1., .3, 40., 20., 5., 1., 5.]); hist = [(0, J, float(vio.max()))]; small_ = rej = nc = 0; beta = 1.0; Hp = None; dp = jnp.zeros(407)
        if state: mu, nu = state[:2]; dp = state[2] if len(state) > 2 and state[2] is not None else dp
        for it in range(maxit):
            Jr, g, H0, sel, c, C = self.lin(x, lag, J); H0, g, D = pad(H0, g, self.met(x), lag); y0 = jnp.concatenate([x, jnp.zeros(8)]); cb0 = c - jnp.maximum(c, 0.0)
            for _ in range(2 if Hp is None else 1):
                if Hp is None: Hp, _ = self.absval(H0, D, self.floor)
                _, l2, _, _ = self.qp(Hp, g, C, cb0, D, mu); lam = jnp.where(jnp.isfinite(l2), l2, 0.0); Hc = self.hc(x, lag, sel, lam); Hm, wH = self.absval(H0 + Hc, D, self.floor); Hp = Hm
            acc = False
            for tries in range(12):
                d, z, k, err = self.qp(Hm, g - mu * mom * (D @ dp) if mom else g, C, c - (1 - beta) * jnp.maximum(c, 0.0), D, mu)
                if bool(jnp.all(jnp.isfinite(d))) and float(err) < 1e-3:
                    zs = np.bincount(GID, np.asarray(z), 8)[:8]; nun = np.maximum(nu, np.minimum(1.5 * zs, 10 * nu + 1)); dn = float(self.dspl(d))
                    if dn <= dmax:
                        def ev(d): xn = x + d[:399]; Jn, l, e = self.f_eval(xn); Jn = float(Jn); v = np.maximum(np.asarray(self.viol(e, xn)), 0); return xn, Jn, l, e, v, np.log(Jn) + nun @ v if np.isfinite(Jn) and Jn > 0 else np.inf
                        xn, Jn, lagn, exn, vn, phin = ev(d); phi0 = np.log(J) + nun @ vio; pred = -(float(g @ d) + 0.5 * float(d @ ((H0 + Hc) @ d))) + beta * (nun @ vio); target = 0.9 * pred
                        for r in range(rounds):
                            if not np.isfinite(phin) or phi0 - phin > target: break
                            e, z2, k2, err2 = self.qp(Hm, self.corr(lagn['gJ'], J, Hc, d), C, self.trial(y0 + d, dict(lagn, Wb=lag['Wb'], Ab=lag['Ab']), sel) - (1 - beta) * jnp.maximum(c, 0.0), D, max(muc, 10 * mu)); nc += 1
                            if not bool(jnp.all(jnp.isfinite(e))) or float(err2) >= 1e-3: break
                            q = ev(d + e)
                            if not q[5] < phin: break
                            gain = phin - q[5]; d = d + e; xn, Jn, lagn, exn, vn, phin = q
                            if gain < 0.05 * max(pred, 1e-12): break
                        if phi0 - phin > 0.05 * max(pred, 0) - 1e-13: acc = True; break
                mu = max(mu, 1e-6) * (up if tries < 2 else 5.0); beta = max(beta * 0.5, 1e-3); dp = dp * 0.5
            if not acc:
                rej += 1
                if verbose: print('   no acceptable step, mu %.1e beta %.1e' % (mu, beta))
                if rej > 1: break
                mu = 1.0; beta = 0.5; Hp = None; continue
            dphi = phi0 - phin; dp = jnp.concatenate([xn - x, jnp.zeros(8)]); nu = np.maximum(0.8 * nun, np.maximum(1.5 * zs, [.1, .1, .05, 2., 2., .1, .1, .1])); x, J, lag, ex, vio = xn, Jn, lagn, exn, vn; self.lam = z
            if verbose and it % verbose == 0: print('it %3d J %.8e viol %.1e %s dphi %.2e pred %.2e step %.1e mu %.1e beta %.2g qpit %d mult %s %.1fs' % (it, J, vio.max(), GROUPS[int(np.argmax(vio))], dphi, pred, dn, mu, beta, int(k), np.round(zs, 3), time.time() - t0), 'corr', nc, 'neg eig', int((wH < -self.floor).sum()), '%.1f' % float(wH[0]), flush=True)
            hist.append((it + 1, J, float(vio.max())))
            if tries == 0: mu = max(mu / (down if dphi > 0.8 * pred else 1.2 if dphi > 0.5 * pred else 0.7), mumin)
            beta = min(1.0, beta * 2); small_ = small_ + 1 if abs(dphi) < tol and vio.max() < 1e-6 and beta == 1 else 0
            if small_ >= 3 or time.time() - t0 > tmax: break
        self.state = (mu, nu, dp); return np.asarray(x), J, vio, dict(zip(GROUPS, np.bincount(GID, np.asarray(getattr(self, 'lam', jnp.zeros(len(GID)))), 8)[:8])), ex, hist

    def restore(self, x, maxit=12, verbose=1):
        """small correction steps until every exact bound of check.py is met with zero tolerance (poly mode)"""
        assert self.poly; self.setup(x); x = jnp.asarray(x); extra = np.array([1e-9, 1e-9, 1e-9, 1e-11, 1e-10, 1e-10, 1e-9, 1e-13])
        for it in range(maxit + 1):
            J, lag, ex = self.f_eval(x); fx = dict(self.full(x), lk=self.lk); vio = np.asarray(self.viol(fx, x))
            if verbose: print('   restore', it, 'J %.8e' % float(J), 'max viol', np.array2string(vio, precision=2), flush=True)
            if np.all(vio <= 0): return np.asarray(x), float(J), bool(jnp.min(fx['selfm']) > 0)
            Jr, g, H0, sel, c, C = self.lin(x, lag, J); H0, g, Dp = pad(H0, g, jnp.diag(self.D), lag, 1e-6); d, z, k, err = self.qp(H0 * 1e-3, g * 1e-3, C, c + jnp.asarray(np.r_[extra, 1e-13, 1e-13])[GID], Dp, 1e6)
            if not bool(jnp.all(jnp.isfinite(d))) or float(jnp.max(jnp.abs(d[:399]))) > 1e-3: break
            extra = np.where(vio > 0, extra * 2 + 0.3 * vio, extra); x = x + d[:399]
        return np.asarray(x), float(J), False


if __name__ == '__main__':                                                    # polish7.py IN.json OUT.json [smooth iterations] [exact iterations]
    x = load(sys.argv[1]) if sys.argv[1].endswith('.json') else np.load(sys.argv[1]); n1, n2 = int(sys.argv[3]) if len(sys.argv) > 3 else 200, int(sys.argv[4]) if len(sys.argv) > 4 else 60
    if n1: x, J, *_ = Polisher(poly=False).run(x, verbose=5, maxit=n1)
    P = Polisher(); x, J, vio, mult, ex, h = P.run(x, verbose=5, maxit=n2); x, J, ok = P.restore(x); print('J %.8e ok %s' % (J, ok)); cb.save_coils(sys.argv[2], x[:396].reshape(4, 3, 33), np.r_[1.0, x[396:]])
