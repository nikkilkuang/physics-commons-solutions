"""A 'random black hole': the general metric near a null hypersurface u=0 with affine generators d/dv,
   g = -2 du dv - u^2 alpha dv^2 - 2 u beta_A dv dx^A + mu_AB dx^A dx^B   (sphere cross-sections).
Part 0: functions of (u v, x) only => exactly stationary, bifurcate Killing horizon, xi/kappa = v d_v - u d_u.
Part 1: amplitude eps times arbitrary functions of (v,u,x): no symmetry at all. No field equation is imposed.
All random functions are evaluated in one vectorised expression (keeps compile time low)."""

from geom import *
import numpy as np

_r = np.random.default_rng(11)
# component order: static rho(1) alpha(1) beta(3) mu(9) | dynamic alpha(1) beta(3) mu(9);  2 modes each
_amp = np.array([0.06] + [0.15] + [0.25] * 3 + [0.05] * 9 + [0.4] + [0.4] * 3 + [0.4] * 9)
_dyn = np.array([0.0] * 14 + [1.0] * 13)
_A = jnp.array(_amp[:, None] * _r.uniform(-1, 1, (27, 2)))
_N = jnp.array(_r.uniform(-1, 1, (27, 2, 3)))
_c = jnp.array(_r.uniform(-3, 3, (27, 2)))
_kv = jnp.array(_dyn[:, None] * _r.uniform(-1, 1, (27, 2)))
_ku = jnp.array(_dyn[:, None] * _r.uniform(-1, 1, (27, 2)))
_kw = jnp.array((1 - _dyn)[:, None] * 0.25 * _r.uniform(-1, 1, (27, 2)))


def sph(y):
    return jnp.array([jnp.sin(y[0]) * jnp.cos(y[1]), jnp.sin(y[0]) * jnp.sin(y[1]), jnp.cos(y[0])])


def metric(X, eps):
    v, u = X[0], X[1]
    w = u * v
    ct, st, cp, sp = jnp.cos(X[2]), jnp.sin(X[2]), jnp.cos(X[3]), jnp.sin(X[3])
    n = jnp.array([st * cp, st * sp, ct])
    e = jnp.array([[ct * cp, -st * sp], [ct * sp, st * cp], [-st, 0 * st]])
    R = jnp.sum(_A * jnp.sin(_N @ n + _kv * v + _ku * u + _kw * w + _c), 1)
    M = R[5:14].reshape(3, 3) + eps * R[18:27].reshape(3, 3)
    rho = 2.0 * (1 - w / 8 + w * w / 90) + R[0]
    mu = e.T @ (rho**2 * jnp.eye(3) + 2 * (M + M.T)) @ e
    be = (R[2:5] + eps * R[15:18]) @ e
    al = 0.05 + R[1] + eps * R[14]
    z = jnp.zeros(2)
    top = jnp.array([[-u * u * al, -1.0], [-1.0, 0.0]])
    off = jnp.stack([-u * be, z])
    return jnp.block([[top, off], [off.T, mu]])


def wig(n, c):
    return c[0] * n[0] + c[1] * n[1] + c[2] * n[2] + c[3] * n[0] * n[1] + c[4] * (n[2] ** 2 - n[0] ** 2) + c[5] * n[0] * n[2] * n[1]


cpsi, cf = jnp.array([0.3, -0.25, 0.35, 0.3, -0.2, 0.4]), jnp.array([-0.3, 0.3, 0.2, -0.25, 0.3, 0.3])
psi = lambda y: 2.0 + wig(sph(y), cpsi)  # base cut v=psi>0
ffun = lambda y: 1.0 + wig(sph(y), cf)  # displacement profile f>0
