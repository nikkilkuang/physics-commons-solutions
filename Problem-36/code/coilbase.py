"""Basic geometry / field functions for the stellarator coil problem (JAX, float64).

All formulas follow the public task statement (task.md) and are validated against
/task/check.py by code/validate_engine.py.  Coil coefficient layout: c[4,3,33] in the
order [c0,s1,c1,...,s16,c16], relative currents cur[4] with cur[0]=1.
"""
import json, os
import numpy as np
import jax
import jax.numpy as jnp
jax.config.update("jax_enable_x64", True)

ORDER = 16
TARGET = os.environ.get("COIL_TARGET", "/task/files/target.json")
MODES = json.load(open(TARGET))["modes"]
T_GROUP = np.array([[1, 1, 1], [-1, -1, 1], [1, -1, -1], [-1, 1, -1]], float)
S_GROUP = np.array([1, 1, -1, -1.0])
FLUX_TARGET = 0.08385727554


def basis(n, shift=0.0, order=ORDER, maxder=3):
    """list of matrices Phi_d[n, 2*order+1], derivative d of the Fourier basis."""
    t = (np.arange(n) + shift) * (2 * np.pi / n)
    k = np.arange(1, order + 1)
    out = []
    for d in range(maxder + 1):
        ph = t[:, None] * k + d * np.pi / 2
        m = np.zeros((n, 2 * order + 1))
        m[:, 1::2] = np.sin(ph) * k ** d
        m[:, 2::2] = np.cos(ph) * k ** d
        if d == 0:
            m[:, 0] = 1.0
        out.append(m)
    return out


def boundary(phi, theta):
    r = np.zeros_like(theta); z = r.copy(); rt = r.copy(); zt = r.copy(); rp = r.copy(); zp = r.copy()
    for m, n, rc, zs in MODES:
        a = m * theta - 2 * n * phi
        c, s = np.cos(a), np.sin(a)
        r += rc * c; z += zs * s; rt -= m * rc * s; zt += m * zs * c
        rp += 2 * n * rc * s; zp -= 2 * n * zs * c
    return r, z, rt, zt, rp, zp


def surface(nphi, ntheta, theta_shift, phi_max=np.pi / 2, phi_shift=0.5):
    p = (np.arange(nphi) + phi_shift) * (phi_max / nphi)
    t = (np.arange(ntheta) + theta_shift) * (2 * np.pi / ntheta)
    p, t = np.meshgrid(p, t, indexing="ij")
    p, t = p.ravel(), t.ravel()
    r, z, rt, zt, rp, zp = boundary(p, t)
    c, s = np.cos(p), np.sin(p)
    x = np.stack([r * c, r * s, z], 1)
    xt = np.stack([rt * c, rt * s, zt], 1)
    xp = np.stack([rp * c - r * s, rp * s + r * c, zp], 1)
    nn = np.cross(xp, xt)
    w = np.linalg.norm(nn, axis=1)
    return x, nn / w[:, None], w


def flux_grid(nr, nt):
    theta = np.arange(nt) * (2 * np.pi / nt)
    r, z, rt, zt, _, _ = boundary(np.zeros(nt), theta)
    center = sum(rc for m, n, rc, zs in MODES if m == 0)
    s, w = np.polynomial.legendre.leggauss(nr)
    s, w = (s + 1) / 2, w / 2
    jac = (r - center) * zt - z * rt
    x = np.zeros((nr, nt, 3))
    x[:, :, 0] = center + s[:, None] * (r - center)
    x[:, :, 2] = s[:, None] * z
    weights = s[:, None] * w[:, None] * jac[None, :] * (2 * np.pi / nt)
    return x.reshape(-1, 3), weights.ravel()


def surface_cover():
    r = sum(abs(rc) for m, n, rc, zs in MODES)
    rp = sum(abs(2 * n * rc) for m, n, rc, zs in MODES)
    zp = sum(abs(2 * n * zs) for m, n, rc, zs in MODES)
    rt = sum(abs(m * rc) for m, n, rc, zs in MODES)
    zt = sum(abs(m * zs) for m, n, rc, zs in MODES)
    return float(np.sqrt(r * r + rp * rp + zp * zp) * np.pi / 256 + np.hypot(rt, zt) * np.pi / 128 + 1e-9)


# ---------------------------------------------------------------- field (plain, reference)
def bfield(points, c, cur, B0, B1):
    """field (check.py units: reference current 1e5 A) at points[P,3]."""
    nq = B0.shape[0]
    T = jnp.asarray(T_GROUP); S = jnp.asarray(S_GROUP)
    g = jnp.einsum('cak,qk->cqa', c, B0)
    v = jnp.einsum('cak,qk->cqa', c, B1) * cur[:, None, None]
    g = (g[None] * T[:, None, None, :]).reshape(-1, 3)
    v = (v[None] * (T * S[:, None])[:, None, None, :]).reshape(-1, 3)
    d = points[:, None, :] - g[None]
    r2 = jnp.sum(d * d, -1)
    i3 = r2 ** -1.5
    cr = jnp.cross(v[None], d)
    return jnp.sum(cr * i3[..., None], 1) * (1e-2 * 2 * np.pi / nq)


class Resolution:
    """J, flux etc. at the checker's coarse or fine resolution."""
    def __init__(self, fine):
        nq, nphi, nt, nr = (512, 64, 128, 32) if fine else (256, 32, 64, 16)
        sh = 0.5 if fine else 0.0
        b = basis(nq, sh)
        self.B0, self.B1 = jnp.asarray(b[0]), jnp.asarray(b[1])
        x, n, w = surface(nphi, nt, sh)
        self.x, self.n, self.w = map(jnp.asarray, (x, n, w / w.sum()))
        fx, fw = flux_grid(nr, nt)
        self.fx, self.fw = jnp.asarray(fx), jnp.asarray(fw)

    def J(self, c, cur):
        b = bfield(self.x, c, cur, self.B0, self.B1)
        bn = jnp.sum(b * self.n, 1)
        return jnp.sum(self.w * bn ** 2 / jnp.sum(b * b, 1))

    def full(self, c, cur):
        b = bfield(self.x, c, cur, self.B0, self.B1)
        fb = bfield(self.fx, c, cur, self.B0, self.B1)
        flux = -jnp.sum(fb[:, 1] * self.fw)
        fac = FLUX_TARGET / flux
        bn = jnp.sum(b * self.n, 1)
        n2 = jnp.sum(b * b, 1)
        J = jnp.sum(self.w * bn ** 2 / n2)
        return dict(J=J, raw_flux=flux, min_field=jnp.sqrt(jnp.min(n2)) * fac,
                    max_field=jnp.sqrt(jnp.max(n2)) * fac, min_mBy=jnp.min(-fb[:, 1] * fac),
                    max_current=jnp.max(cur) * 1e5 * fac)


def load_coils(path):
    d = json.load(open(path))
    return np.array(d["coils"], float), np.array(d["currents"], float)


def save_coils(path, c, cur):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    cur = np.asarray(cur, float); c = np.asarray(c, float)
    obj = {"schema": 1, "currents": [1.0] + [float(v) for v in cur[1:]],
           "coils": [[[float(v) for v in ax] for ax in co] for co in c]}
    with open(path, "w") as f:
        json.dump(obj, f)
