"""Reconstruct physical binary energy supports from original charges and Arb matrices."""
import argparse
import json
from pathlib import Path
import subprocess

from flint import arb, arb_mat, ctx
import numpy as np
import sympy as sp

from ambient import bounds, chol
from audit_rational_tangents import table
from ewald import PAIRS
from pivot_chart import OUT, base


def frame(pivots, shears, axes):
    upper = np.eye(5)
    for (i, j), x in zip(axes, shears):
        upper[i, j] = x
    return upper.T @ np.diag(pivots) @ upper


def reproduce(raw, labels, gram, slot_scale, proposal_scale, offset, output, reverse):
    grid, cap, unit, scalar = table()
    exact = [[arb_mat(5, 5) for _ in range(2)] for _ in range(2)]
    count = [0] * 4
    intercept = [arb(z) for z in offset]
    for row, label in zip(raw, labels):
        slot, den = map(int, row[:2])
        side = slot % 2
        u, v = row[2:7], row[7:]
        M = gram[side]
        assert slot == label[0]
        uu = u @ M @ u
        if slot < 2:
            assert den == 1
            weight = 1
            knot_argument = proposal_scale[side] * uu
            shape = arb_mat(np.outer(u, u).tolist())
        else:
            vv, uv = v @ M @ v, u @ M @ v
            determinant = uu * vv - uv * uv
            assert determinant > 0
            l = arb(float(np.clip(vv / np.sqrt(determinant), 1/32, 32)))
            t = arb(float(np.clip(-uv / vv, -8, 8)))
            A, B = arb_mat(u[:, None].tolist()), arb_mat(v[:, None].tolist())
            changed = A + B * t
            shape = (changed * changed.transpose()) * l + (B * B.transpose()) / l
            divisor = int(np.gcd.reduce(abs(label[1:])))
            weight = sum(k for k in range(1, divisor+1) if divisor % k == 0)
            knot_argument = determinant * (proposal_scale[side]/den)**2
        k = max(grid if slot < 2 else grid//2, int(np.floor(knot_argument*grid + .5)))
        if k > cap*grid:
            continue
        count[slot] += 1
        for objective in range(2):
            alpha, beta = map(int, scalar[slot ^ reverse, k, objective])
            intercept[objective] += arb(weight * alpha) / unit
            exact[objective][side] += shape * (arb(weight * beta) * slot_scale[side] / (unit * den))
    slack, pivots = [], []
    for o, (given, tensors) in enumerate(output):
        delta = intercept[o] - arb(given)
        assert delta > 0
        slack.append(bounds(delta)[0])
        for s in [0, 1]:
            C = chol(arb_mat(tensors[s].tolist()) - exact[o][s])
            pivots.extend(bounds(C[i, i]**2)[0] for i in range(5))
    return dict(rows=count, intercept_slack=slack, least_pivot=min(pivots))


def audit(folder, fixed, limit):
    ctx.prec = 180
    meta = json.loads((folder / 'domain.json').read_text())
    model = base(meta['dimension'], meta['family'], meta['chart'])
    input_dir = folder / 'tube_300' if fixed else folder
    with (input_dir / 'packets.txt').open() as fp:
        header = fp.readline().split()
        packet_count = int(header[0])
        offset = list(map(float, header[1:]))
        anchors = []
        for _ in range(packet_count):
            n, *coord = fp.readline().split()
            anchors.append(np.asarray(coord, float))
            for _ in range(int(n)):
                next(fp)
    with (folder / 'physical_charges.txt').open() as fp:
        total, *scales = fp.readline().split()
        raw = np.loadtxt(fp, dtype=np.int64)
    labels = np.load(folder / 'charges.npz')
    offsets, labels = labels['offsets'], labels['rows']
    assert len(raw) == len(labels) == int(total) and len(anchors) + 1 == len(offsets)
    exact_scale = []
    for side, P in enumerate((model.b, model.b.inv().T)):
        d = int(sp.ilcm(1, *[a.q for a in P]))
        exact_scale.append(model.scale**(1-2*side)/d**2)
        assert exact_scale[-1] <= arb(float(scales[side]))
        if not fixed:
            assert exact_scale[-1] == 1 and P == sp.eye(5)
        # Check the labels and the physical binary generators without using a
        # tensor supplied by either the proposal or the returning routine.
        trans = np.asarray(d*P, dtype=np.int64)
        vec = raw[:, 0] == side
        assert np.array_equal(raw[vec, 2:7], labels[vec, 1:6] @ trans.T)
        mask = raw[:, 0] == side + 2
        A = np.zeros((mask.sum(), 5, 5), dtype=np.int64)
        i, j = PAIRS.T
        A[:, i, j] = labels[mask, 1:]
        A -= A.transpose(0, 2, 1).copy()
        u, v = raw[mask, 2:7], raw[mask, 7:]
        blade = u[:, :, None]*v[:, None, :] - v[:, :, None]*u[:, None, :]
        bound = int(abs(trans).max())**2 * 25 * int(abs(A).max()) * int(raw[mask, 1].max())
        assert bound < 2**50 and max(int(abs(u).max()), int(abs(v).max())) < 256
        wanted = ((trans @ A) @ trans.T) * raw[mask, 1, None, None]
        assert np.all(np.all(blade == wanted, axis=(1, 2)) ^ np.all(blade == -wanted, axis=(1, 2)))
    proposal = list(map(float, scales)) if fixed else [1., 1.]
    rng = np.random.default_rng(369056)
    queries, request = [], []
    for id in np.linspace(0, packet_count-1, min(limit, packet_count), dtype=int):
        anchor = anchors[id]
        matrix = frame(anchor[:5], anchor[5:], model.axes)
        transforms = [np.eye(5)+.018*rng.normal(size=(5, 5)) for _ in range(2)]
        # A positive pair can also come from a convex vertex mixture.
        grams = np.array([t.T @ g @ t for t, g in zip(transforms, [matrix, np.linalg.inv(matrix)])])
        for rev in (0, 1):
            packed = grams[:, *np.tril_indices(5)].ravel()
            request.append(' '.join([str(id), str(rev), *(format(v, '.17g') for v in packed)]))
            queries.append((id, rev, grams))
    exe = OUT.parents[2] / '.build' / 'pivot' / ('fixed_energy_witness' if fixed else 'marked_energy_witness')
    result = subprocess.check_output([exe, input_dir, OUT/'tangent_table.txt',
                                      folder/'physical_charges.txt', '3.4' if fixed else '2.5'],
                                     text=True, input='\n'.join(request)+'\n')
    lines = iter(result.splitlines())
    records = []
    for id, rev, grams in queries:
        p, r, n = map(int, next(lines).split())
        ids = np.fromstring(next(lines), dtype=np.int64, sep=' ')
        assert (p, r, n) == (id, rev, len(ids))
        assert np.all(np.diff(ids)>0) and 0 <= ids[0] <= ids[-1] < offsets[id+1]-offsets[id]
        output = [(float(next(lines)), [np.fromstring(next(lines), sep=' ').reshape(5, 5) for _ in (0, 1)])
                  for _ in (0, 1)]
        record = reproduce(raw[offsets[id]+ids], labels[offsets[id]+ids], grams, exact_scale,
                           proposal, offset, output, rev)
        records.append(dict(packet=int(id), reverse=rev, **record))
    assert next(lines, None) is None
    data = dict(folder=folder.name, threshold=3.4 if fixed else 2.5, rows=int(total), records=records)
    (folder/'fast_energy_audit.json').write_text(json.dumps(data, indent=2)+'\n')
    print(folder.name, len(records), min(z['least_pivot'] for z in records),
          sum(sum(z['rows']) for z in records), flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('folder', type=Path)
    p.add_argument('--fixed', action='store_true')
    p.add_argument('--limit', type=int, default=100)
    args = p.parse_args()
    audit(args.folder.resolve(), args.fixed, args.limit)
