"""JAX replica of check.geometry(): every guarded bound of the admission test, for one design (vmap-able)."""
import numpy as np
import jax, jax.numpy as jnp
import coilbase as cb

GEOM_N, POLY_N, GUARD = 32768, 1024, 1e-9
_b = cb.basis(GEOM_N)
V1, V2, V3 = (jnp.asarray(_b[d]) for d in (1, 2, 3)); del _b
P0 = jnp.asarray(cb.basis(POLY_N)[0])
K4 = jnp.asarray(np.arange(1, 17) ** 4.0)
T = jnp.asarray(cb.T_GROUP)
_x, _, _ = cb.surface(64, 128, 0.5)
# all four images of the boundary nodes (equivalent to moving the coils)
YS = jnp.asarray((_x[None] * cb.T_GROUP[:, None, :]).reshape(-1, 3))
SCOV = cb.surface_cover()
PAIRS = [(i, j, g) for g in range(4) for i in range(4) for j in range(i + (g == 0), 4)]
PI = jnp.asarray([p[0] for p in PAIRS]); PJ = jnp.asarray([p[1] for p in PAIRS]); PG = jnp.asarray([p[2] for p in PAIRS])


def cross(a, b):
    return jnp.stack([a[..., 1] * b[..., 2] - a[..., 2] * b[..., 1],
                      a[..., 2] * b[..., 0] - a[..., 0] * b[..., 2],
                      a[..., 0] * b[..., 1] - a[..., 1] * b[..., 0]], -1)


def curve_info(c):
    """c[3,33] -> dict of bounds for one coil"""
    h = np.pi / GEOM_N; step = 2 * np.pi / POLY_N
    nrm = lambda z: jnp.sqrt(jnp.sum(z * z, -1))
    amp = jnp.sqrt(jnp.sum(c[:, 1::2] ** 2, 0)) + jnp.sqrt(jnp.sum(c[:, 2::2] ** 2, 0))
    d4 = amp @ K4 + GUARD
    v, a, w = V1 @ c.T, V2 @ c.T, V3 @ c.T
    sp = nrm(v)
    jerk = jnp.max(nrm(w)) + d4 * h + GUARD
    acc = jnp.max(nrm(a)) + jerk * h + GUARD
    lo = sp - acc * h - GUARD; up = sp + acc * h + GUARD
    khi = (nrm(cross(v, a)) + up * jerk * h + GUARD) / lo ** 3 + GUARD
    L = 2 * np.pi * jnp.mean(sp); err = np.pi ** 2 * acc / GEOM_N + GUARD
    msc = 2 * np.pi * jnp.mean(khi ** 2 * up) / (L - err) + GUARD
    return dict(d4=d4, vmin=jnp.min(lo), vmax=jnp.max(up), mono=jnp.min(lo) - acc * step - GUARD, kmax=jnp.max(khi),
                msc=msc, L=L + err, cover=jnp.max(up) * step / 2 + GUARD, sag=acc * step ** 2 / 8 + GUARD, acc=acc, jerk=jerk)


def point_seg2(p, s, e):
    d = p[:, None, :] - s[None]; u = e - s
    t = jnp.clip(jnp.sum(d * u[None], -1) / jnp.sum(u * u, -1), 0, 1)
    q = d - t[..., None] * u[None]
    return jnp.sum(q * q, -1)


def seg2(a, b, self_pair=False):
    ae, be = jnp.roll(a, -1, 0), jnp.roll(b, -1, 0)
    best = jnp.minimum(point_seg2(a, b, be), point_seg2(ae, b, be))
    best = jnp.minimum(best, jnp.minimum(point_seg2(b, a, ae).T, point_seg2(be, a, ae).T))
    u, v = ae - a, be - b
    w = a[:, None] - b[None]
    cr = cross(u[:, None], v[None]); det = jnp.sum(cr * cr, -1); den = jnp.where(det > 0, det, 1.0)
    s = jnp.sum(cross(v[None], w) * cr, -1) / den; t = jnp.sum(cross(u[:, None], w) * cr, -1) / den
    ins = (det > 0) & (s >= 0) & (s <= 1) & (t >= 0) & (t <= 1)
    d = w + s[..., None] * u[:, None] - t[..., None] * v[None]
    dist = jnp.minimum(best, jnp.where(ins, jnp.sum(d * d, -1), jnp.inf))
    if self_pair:
        n = a.shape[0]; gap = jnp.abs(jnp.arange(n)[:, None] - jnp.arange(n)[None]); gap = jnp.minimum(gap, n - gap)
        dist = jnp.where(gap <= 1, jnp.inf, dist)
    return jnp.min(dist)


def geometry(c):
    """c[4,3,33] -> all bounds. Feasible iff all margins >= 0 (see margins())"""
    ci = jax.vmap(curve_info)(c)
    poly = jnp.einsum('iak,qk->iqa', c, P0)
    selfd = jnp.sqrt(jax.lax.map(lambda p: seg2(p, p, True), poly))
    ccd = jnp.sqrt(jax.lax.map(lambda ij: seg2(poly[ij[0]], poly[ij[1]] * T[ij[2]]), (PI, PJ, PG)))
    ccb = ccd - ci['sag'][PI] - ci['sag'][PJ] - GUARD
    def csmin(p):
        d2 = jnp.sum(p * p, -1)[:, None] + jnp.sum(YS * YS, -1)[None] - 2 * p @ YS.T
        k = jnp.argmin(d2.reshape(-1))
        return jnp.sqrt(jnp.sum((p[k // YS.shape[0]] - YS[k % YS.shape[0]]) ** 2))
    csd = jax.lax.map(csmin, poly)
    csb = csd - ci['cover'] - SCOV - GUARD
    return dict(ci, selfm=selfd - 2 * ci['sag'] - GUARD, cc=ccb, cs=csb, Ltot=jnp.sum(ci['L']))


LIMITS = dict(L=24.1, K=5.25, M=5.35, cc=0.095, cs=0.2, d4=5000.0, vmin=0.1, vmax=4.0)


def margins(g):
    """smallest margin per class, >= 0 means admissible"""
    return dict(L=LIMITS['L'] - g['Ltot'], K=LIMITS['K'] - jnp.max(g['kmax']), M=LIMITS['M'] - jnp.max(g['msc']),
                cc=jnp.min(g['cc']) - LIMITS['cc'], cs=jnp.min(g['cs']) - LIMITS['cs'], d4=LIMITS['d4'] - jnp.max(g['d4']),
                vmin=jnp.min(g['vmin']) - LIMITS['vmin'], vmax=LIMITS['vmax'] - jnp.max(g['vmax']), mono=jnp.min(g['mono']),
                selfm=jnp.min(g['selfm']))
