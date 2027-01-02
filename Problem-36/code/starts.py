"""Own start generators: random tilted / perturbed circular or elliptic coils around the plasma axis."""
import numpy as np


def rot_about(axis, ang):
    axis = axis / np.linalg.norm(axis)
    K = np.array([[0, -axis[2], axis[1]], [axis[2], 0, -axis[0]], [-axis[1], axis[0], 0]])
    return np.eye(3) + np.sin(ang) * K + (1 - np.cos(ang)) * K @ K


def random_design(rng, rmin=0.6, rmax=0.9, tilt=0.4, noise=0.05, jitter=0.25, dcur=0.2, ell=0.2, R0=(0.95, 1.15), z0=0.05):
    """four random coils; returns c[4,3,33], cur[4]"""
    c = np.zeros((4, 3, 33))
    for i in range(4):
        phi = (i + 0.5 + jitter * rng.uniform(-1, 1) * 2) * np.pi / 8
        er = np.array([np.cos(phi), np.sin(phi), 0.0]); ez = np.array([0, 0, 1.0]); ep = np.array([-np.sin(phi), np.cos(phi), 0])
        r = rng.uniform(rmin, rmax)
        a = r * (1 + ell * rng.uniform(-1, 1)); b = r * (1 + ell * rng.uniform(-1, 1))
        Q = rot_about(er, tilt * rng.normal()) @ rot_about(ez, tilt * rng.normal())
        c[i, :, 0] = rng.uniform(*R0) * er + z0 * rng.normal() * ez
        c[i, :, 2] = a * (Q @ er)
        c[i, :, 1] = b * (Q @ ez)
        for k in range(1, 7):
            s = noise / k ** 1.5
            c[i, :, 2 * k - 1] += s * rng.normal(size=3)
            c[i, :, 2 * k] += s * rng.normal(size=3)
    cur = np.concatenate([[1.0], np.clip(1 + dcur * rng.normal(size=3), 0.6, 1.4)])
    return c, cur


# ---------------------------------------------------------------- general families
import coilbase as cb


def _axis(phi):
    r = sum(rc * np.cos(-2 * n * phi) for m, n, rc, zs in cb.MODES if m == 0)
    z = sum(zs * np.sin(-2 * n * phi) for m, n, rc, zs in cb.MODES if m == 0)
    return np.array([r * np.cos(phi), r * np.sin(phi), z])


def _noise(rng, c, i, noise, kmax=6):
    for k in range(1, kmax + 1):
        s = noise / k ** 1.5
        c[i, :, 2 * k - 1] += s * rng.normal(size=3)
        c[i, :, 2 * k] += s * rng.normal(size=3)


def family_design(rng, fam, p):
    """fam: string of 4 letters, M = modular (links plasma), S = saddle, R = reversed modular.
    p: dict of hyper-parameters.  Returns c[4,3,33], cur[4]."""
    c = np.zeros((4, 3, 33))
    nm = sum(ch in 'MR' for ch in fam)
    # toroidal slots for modular coils: roughly equally spaced within the half period, random jitter
    slots = (np.arange(nm) + 0.5 + p['jit'] * rng.uniform(-1, 1, nm) + p.get('off', 0.0) * rng.uniform(-1, 1)) * (np.pi / 2) / max(nm, 1)
    im = 0
    for i, ch in enumerate(fam):
        if ch in 'MR':
            phi = slots[im]; im += 1
            er = np.array([np.cos(phi), np.sin(phi), 0.0]); ez = np.array([0, 0, 1.0])
            r = rng.uniform(p['rmin'], p['rmax'])
            a = r * (1 + p['ell'] * rng.uniform(-1, 1)); b = r * (1 + p['ell'] * rng.uniform(-1, 1))
            Q = rot_about(er, p['tilt'] * rng.normal()) @ rot_about(ez, p['tilt'] * rng.normal())
            c[i, :, 0] = rng.uniform(p['R0a'], p['R0b']) * er + 0.05 * rng.normal() * ez
            sg = 1.0 if ch == 'M' else -1.0
            c[i, :, 2] = a * (Q @ er)
            c[i, :, 1] = sg * b * (Q @ ez)
        else:
            phi = rng.uniform(0, np.pi / 2) if rng.uniform() < 0.8 else rng.choice([0, np.pi / 2]) + 0.1 * rng.normal()
            th = rng.uniform(0, 2 * np.pi)
            er = np.array([np.cos(phi), np.sin(phi), 0.0]); ez = np.array([0, 0, 1.0]); ep = np.array([-np.sin(phi), np.cos(phi), 0])
            nrm = np.cos(th) * er + np.sin(th) * ez
            tp = -np.sin(th) * er + np.cos(th) * ez
            r = rng.uniform(p['srmin'], p['srmax'])
            dist = rng.uniform(0.35, 0.75)
            Q = rot_about(ep, 0.3 * rng.normal()) @ rot_about(tp, 0.3 * rng.normal())
            sg = rng.choice([-1.0, 1.0])
            c[i, :, 0] = _axis(phi) + dist * nrm
            c[i, :, 2] = r * (1 + 0.3 * rng.uniform(-1, 1)) * (Q @ ep)
            c[i, :, 1] = sg * r * (1 + 0.3 * rng.uniform(-1, 1)) * (Q @ tp)
        _noise(rng, c, i, p['noise'])
    cur = 1 + p['dcur'] * rng.normal(size=4)
    for i, ch in enumerate(fam):
        if ch == 'S':
            cur[i] = rng.uniform(0.5, 1.0)
    # random order: the first coil is the current reference
    o = rng.permutation(4)
    c = c[o]; cur = cur[o]; cur = np.clip(cur / cur[0], 0.55, 1.45); cur[0] = 1.0
    return c, cur


def draw_params(rng):
    rmin = rng.uniform(0.4, 0.8)
    return dict(tilt=float(rng.choice([0.05, 0.1, 0.2, 0.3, 0.5])), noise=float(rng.choice([0.0, 0.02, 0.05, 0.1])),
                jit=float(rng.choice([0.1, 0.25, 0.5])), off=float(rng.choice([0.0, 0.3])), rmin=float(rmin),
                rmax=float(rmin + rng.uniform(0.05, 0.4)), ell=float(rng.choice([0.0, 0.2, 0.35])), R0a=0.95,
                R0b=float(rng.uniform(1.0, 1.25)), dcur=float(rng.choice([0.05, 0.2, 0.35])), srmin=0.25, srmax=float(rng.uniform(0.4, 0.7)))
