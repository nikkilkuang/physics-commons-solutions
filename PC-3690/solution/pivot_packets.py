"""Make finite, retangentable vector and binary packets for a rank-five pivot chart."""
import argparse
import json
import os
from functools import lru_cache
from pathlib import Path

import numpy as np
import sympy as sp
from flint import arb

from ambient import bounds
from area_affine import PREC, PROXY, SKEW, packet, weights_table
from flat_support import CONST, DEN, MAXQ, REF
from pivot_chart import base

MATRIX_UNIT = 2**18
WEIGHT_UNIT = 2**25


def export_table(path):
    old = weights_table()
    factor = PREC // WEIGHT_UNIT
    assert factor * WEIGHT_UNIT == PREC
    result = old.copy()
    result[:, :, :, 0] = old[:, :, :, 0] // factor
    result[:, :, :, 1] = (old[:, :, :, 1] + factor - 1) // factor
    if path.exists() and path.stat().st_size > 300000:
        return
    temp = path.with_suffix(f'.{os.getpid()}.tmp')
    with temp.open('w') as target:
        target.write(f'{DEN} {MAXQ} {WEIGHT_UNIT} {MATRIX_UNIT}\n')
        np.savetxt(target, result.reshape(-1, 4), fmt='%d')
    temp.replace(path)


def representatives(points, count):
    if len(points) <= count:
        return list(points)
    scale = np.maximum(np.ptp(points, axis=0), .1)
    dist = np.full(len(points), np.inf)
    k = np.argmin(np.sum(((points - np.mean(points, axis=0)) / scale)**2, axis=1))
    result = []
    for _ in range(count):
        result.append(points[k])
        dist = np.minimum(dist, np.sum(((points - points[k]) / scale)**2, axis=1))
        k = np.argmax(dist)
    return result


@lru_cache(300000)
def scale_interval(det, side, den, square):
    exact = arb(det).root(5)**(2 * side - 1) * MATRIX_UNIT / (den**2 * arb(square).sqrt())
    lo, hi = bounds(exact)
    assert lo > 0 and hi / lo < 1 + 2.**-44
    return hi


def rounded_matrix(matrix, det, side, den, square):
    # The upper scalar times the positive tensor is safe in Loewner order.
    # Diagonal addition dominates all five entry errors in each row.
    sc = scale_interval(det, side, den, int(square))
    z = matrix.astype(float) * sc
    assert np.max(abs(z)) < 2**36 and np.max(abs(matrix)) < 2**50
    rounded = np.rint(z).astype(np.int64)
    rounded[np.diag_indices(5)] += 3
    return rounded


def make_packet(model, point, vector, area):
    data = []
    size = []
    labels = []
    proxies = []
    tri = np.tril_indices(5)
    for s, mat in enumerate((model.b, model.b.inv().T)):
        den = int(sp.ilcm(1, *[v.q for v in mat]))
        P = np.array(mat * den, np.int64)
        R = np.rint(PROXY * np.linalg.cholesky(model.floating_metric(point, s)).T).astype(np.int64)
        assert min(np.diag(R)) > 0 and int(abs(R).max()) < 2**17
        proxies.append(R)
        K = R.T @ R
        if s == 0:
            rows = packet(model, point, vector, area)
        for p in (1, 2):
            v, wt = rows[2*s + p - 1]
            vmax = int(abs(v).max())
            if p == 1:
                A = v[:, :, None] * v[:, None, :]
                Q = np.ones(len(A), dtype=np.int64)
            else:
                assert 5**4 * vmax**2 * int(abs(K).max())**2 < 2**62
                Z = (v @ SKEW.reshape(10, 25)).reshape(-1, 5, 5)
                A = Z @ K @ np.swapaxes(Z, 1, 2)
                twice = np.einsum('nij,ij->n', A, K)
                assert np.all(twice % 2 == 0) and np.all(twice > 0)
                Q = twice // 2
            assert 25 * int(abs(P).max())**2 * int(abs(A).max()) < 2**50
            A = P @ A @ P.T
            slot = s + 2*(p-1)
            label = np.zeros((len(v), 11), dtype=np.int64)
            label[:, 0] = slot
            label[:, 1:1+v.shape[1]] = v
            labels.append(label)
            for tensor, square, weight in zip(A, Q, wt):
                M = rounded_matrix(tensor, model.det, s, den, square)
                data.append([slot, int(weight), *map(int, M[tri])])
            size.append(len(v))
    return data, size, np.vstack(labels), proxies


def export(folder, templates, vector, area, extra):
    meta = json.loads((folder / 'domain.json').read_text())
    model = base(meta['dimension'], meta['family'], meta['chart'])
    points = np.load(folder / 'support_points.npy')
    if extra:
        for f in extra:
            arr = np.loadtxt(f, ndmin=2)
            points = np.vstack((points, np.column_stack((np.log(arr[:, :4]), arr[:, 5:]))))
    chosen_file = folder / 'template_points.npy'
    choice = list(np.load(chosen_file)) if chosen_file.exists() else representatives(points, templates)
    export_table(folder.parent / 'tangent_table.txt')
    desc = []
    raw_labels = []
    raw_proxies = []
    with (folder / 'packets.txt').open('w') as out:
        const = np.nextafter(CONST - REF, -np.inf)
        out.write(f'{len(choice)} {const[0]:.17g} {const[1]:.17g}\n')
        for point in choice:
            data, sizes, labels, proxies = make_packet(model, point, vector, area)
            raw_labels.append(labels)
            raw_proxies.append(proxies)
            physical = [*np.exp(np.r_[point[:4], -sum(point[:4])]), *point[4:]]
            out.write(f'{len(data)} ' + ' '.join(f'{s:.17g}' for s in physical) + '\n')
            np.savetxt(out, np.array(data), fmt='%d')
            desc.append(dict(point=point.tolist(), sizes=sizes))
    np.savez_compressed(folder / 'charges.npz', rows=np.vstack(raw_labels), R=np.array(raw_proxies),
                        offsets=np.cumsum([0]+[len(x) for x in raw_labels]))
    (folder / 'packets.json').write_text(json.dumps(desc) + '\n')
    print('templates', len(desc), 'row counts', [sum(t['sizes']) for t in desc], flush=True)


if __name__ == '__main__':
    pars = argparse.ArgumentParser()
    pars.add_argument('folder', type=Path)
    pars.add_argument('--templates', type=int, default=9)
    pars.add_argument('--vector', type=float, default=7.5)
    pars.add_argument('--area', type=float, default=3.25)
    pars.add_argument('--extra', type=Path, nargs='*')
    args = pars.parse_args()
    export(args.folder, args.templates, args.vector, args.area, args.extra)
