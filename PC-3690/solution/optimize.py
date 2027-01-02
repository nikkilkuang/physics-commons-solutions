"""Full-space minimization using normal coordinates and analytical derivatives."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from math import pi
from pathlib import Path
from time import perf_counter

import numpy as np
from scipy import special
from scipy.linalg import expm
from numba import njit

from ewald import (PAIRS, CONST1, CONST2, X5, X4, Z5, charges, compound,
                   energy, examples, generic, lattice_vectors, normalize)


def tangent_frame():
    out = []
    for k in range(1, 5):
        d = np.zeros(5)
        d[:k], d[k] = 1, -k
        out.append(np.diag(d / np.linalg.norm(d)))
    for i, j in PAIRS:
        d = np.zeros((5, 5))
        d[i, j] = d[j, i] = 1 / np.sqrt(2)
        out.append(d)
    return np.array(out)


FRAME = tangent_frame()
IDX = np.arange(5)


@njit(cache=True)
def compound_pullback(moment, metric):
    out = np.zeros((5, 5))
    for i in range(10):
        a, b = PAIRS[i]
        for j in range(10):
            c, d = PAIRS[j]
            w = moment[i, j]
            out[a, c] += w * metric[b, d]
            out[b, d] += w * metric[a, c]
            out[a, d] -= w * metric[b, c]
            out[b, c] -= w * metric[a, d]
    return out


def value_grad(h, objective, area=3.5, vq=9.):
    g = np.linalg.inv(h)
    b1, b2 = (0., 1 / (X4 * X5)) if objective == 'E3' else (Z5 / X5, pi * Z5 / (15 * X4 * X5))
    value = b1 * CONST1 + b2 * CONST2
    gradient = np.zeros((5, 5))
    for dual, metric in enumerate((h, g)):
        v, q, weight = charges(metric, area, vq)
        v, q = v.astype(float), q.astype(float)
        x = pi * np.einsum('ij,ij->i', v @ metric, v)
        ex = np.exp(-x)
        j1 = ex / x
        j15 = (ex + 0.5 * np.sqrt(pi / x) * special.erfc(np.sqrt(x))) / x
        j2, j25 = (ex + j1) / x, (ex + 1.5 * j15) / x
        if dual:
            value += b2 * (j15 - 0.25 * j1).sum()
            if b1:
                value += b1 * special.exp1(x).sum()
            dv = -pi * (b2 * (j25 - 0.25 * j2) + b1 * j1)
        else:
            value += (b2 * (j1 - 0.25 * j15) + b1 * j25).sum()
            dv = -pi * (b2 * (j2 - 0.25 * j25) + b1 * (ex + 2.5 * j25) / x)
        grad = v.T @ (dv[:, None] * v)
        a = np.sqrt(np.einsum('ij,ij->i', q @ compound(metric), q))
        y = 2 * pi * a
        ey = np.exp(-y)
        if dual:
            kernel = ey / y * (1 + 3 / y + 6 / y**2 + 6 / y**3)
            slope = ey + 5 * kernel
        else:
            kernel = special.expn(2, y)
            slope = ey
        value += 2 * b2 * np.dot(weight / a, kernel)
        dp = -b2 * weight * slope / a**3
        grad += compound_pullback(q.T @ (dp[:, None] * q), metric)
        gradient += -g @ grad @ g if dual else grad
    return value, gradient


def normal_eval(coordinates, root, name, area, vq, frame=FRAME):
    s = np.einsum('k,kij->ij', coordinates, frame)
    d, u = np.linalg.eigh(s)
    ed = np.exp(d)
    vu = u.T @ root
    h = vu.T @ (ed[:, None] * vu)
    value, grad = value_grad(h, name, area, vq)
    # Frechet derivative of exp, including repeated eigenvalues.
    diff = (d[:, None] - d) / 2
    scale = np.ones((5, 5))
    mask = np.abs(diff) > 1e-6
    scale[mask] = np.sinh(diff[mask]) / diff[mask]
    scale[~mask] += diff[~mask]**2 / 6
    scale *= np.exp((d[:, None] + d) / 2)
    dt = u @ (scale * (vu @ grad @ vu.T)) @ u.T
    return value, np.einsum('kij,ij->k', frame, dt), h


def minimize(h, name, area, vq, maxiter, tolerance, frame=FRAME):
    # BFGS with geodesic-chart step cap, Armijo backtracking and curvature check.
    root = np.linalg.cholesky(h).T
    pos = np.zeros(len(frame))
    val, grad, h = normal_eval(pos, root, name, area, vq, frame)
    hinv = np.eye(len(frame)) / (25 if name == 'E3' else 9)
    calls, steps, stop = 1, 0, 'iteration limit'
    for it in range(maxiter):
        gnorm = np.linalg.norm(grad)
        if gnorm < tolerance:
            stop = 'gradient'
            break
        direction = -hinv @ grad
        dl = np.linalg.norm(direction)
        if dl > 0.5:
            direction *= 0.5 / dl
        slope = grad @ direction
        if slope >= 0:
            direction = -grad * min(0.1, 0.5 / gnorm)
            slope = grad @ direction
        fac = 1.
        for _ in range(19):
            step = fac * direction
            v, grad2, h2 = normal_eval(pos + step, root, name, area, vq, frame)
            calls += 1
            if v <= val + 0.0001 * fac * slope + 2e-14:
                break
            fac *= 0.5
        else:
            stop = 'line search'
            break
        delg = grad2 - grad
        sy = step @ delg
        if sy > 1e-12 * np.linalg.norm(step) * np.linalg.norm(delg):
            left = np.eye(len(frame)) - np.outer(step, delg) / sy
            hinv = left @ hinv @ left.T + np.outer(step, step) / sy
        pos, val, grad, h = pos + step, v, grad2, h2
        steps = it + 1
    return h, dict(steps=steps, calls=calls, value=val, norm=float(np.linalg.norm(grad)), stop=stop)


def integer_reduce(h):
    """Size and Lovasz reduction for computational bases; final Minkowski check is separate."""
    u = np.eye(len(h), dtype=np.int64)
    k = 1
    while k < len(h):
        for j in range(k-1, -1, -1):
            r = np.linalg.cholesky(u.T @ h @ u).T
            a = int(np.rint(r[j, k] / r[j, j]))
            u[:, k] -= a * u[:, j]
        r = np.linalg.cholesky(u.T @ h @ u).T
        if r[k, k]**2 >= 0.9 * r[k-1, k-1]**2 - r[k-1, k]**2 - 1e-13:
            k += 1
        else:
            u[:, [k, k-1]] = u[:, [k-1, k]]
            k = max(k-1, 1)
    if np.linalg.det(u) < 0:
        u[:, -1] *= -1
    return u.T @ h @ u, u


def start_form(seed):
    rng = np.random.default_rng(np.random.SeedSequence([3690, seed]))
    mode = seed % 4
    if mode < 2:
        v = np.eye(5) + np.triu(rng.uniform(-.5, .5, (5, 5)), k=1)
        logs = rng.uniform(-(.38 if mode == 0 else .8), .38 if mode == 0 else .8, 5)
        h = v.T @ (np.exp(2 * (logs - logs.mean()))[:, None] * v)
        label = 'Iwasawa-narrow' if mode == 0 else 'Iwasawa-wide'
    else:
        label = 'ambient' if mode == 2 else list(examples())[(seed // 4) % 7]
        h0 = np.eye(5) if mode == 2 else examples()[label]
        t = rng.normal(size=14)
        t *= rng.uniform(.3, 1.25) / np.linalg.norm(t)
        root = np.linalg.cholesky(h0).T
        h = root.T @ expm(np.einsum('k,kij->ij', t, FRAME)) @ root
    return integer_reduce(h)[0], label


def run_one(arg):
    seed, name = arg
    start, label = start_form(seed)
    begin = perf_counter()
    h, coarse = minimize(start, name, 3.25, 8., 80, 1.5e-4)
    h, change = integer_reduce(h)
    h, fine = minimize(h, name, 4.8, 12., 55, 8e-7)
    upper = np.linalg.cholesky(h).T
    v = lattice_vectors(upper, 1.6)
    norms = np.sort(np.einsum('ij,ij->i', v @ h, v))
    return dict(seed=seed, family=label, objective=name, coarse=coarse, fine=fine,
                seconds=perf_counter()-begin, H=h.tolist(), initial_H=start.tolist(),
                shortest=float(norms[0]), kissing=int(2 * np.sum(norms < norms[0] + 2e-5)))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--start', type=int, default=0)
    parser.add_argument('--count', type=int, default=8)
    parser.add_argument('--jobs', type=int, default=4)
    parser.add_argument('--out', type=Path, required=True)
    args = parser.parse_args()
    work = [(i, name) for i in range(args.start, args.start+args.count) for name in ('E3', 'Wilson')]
    with ProcessPoolExecutor(args.jobs) as pool, args.out.open('w', buffering=1) as out:
        for result in pool.map(run_one, work, chunksize=1):
            out.write(json.dumps(result) + '\n')
            print(result['seed'], result['objective'], result['fine']['value'],
                  result['fine']['norm'], result['kissing'], flush=True)
