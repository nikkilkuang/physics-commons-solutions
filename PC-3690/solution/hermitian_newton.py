"""Directed four-coordinate stationarity contractions on the nonsplit fixed charts."""
import argparse
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from time import perf_counter

import numpy as np
from flint import arb, arb_mat, ctx

from ambient import bounds
from critical_three_cover import read, write
from hermitian_local_cover import OUT, charts, hessian, mean_or_negative, name, normal_sign
from hermitian_local_jets import iv
from hermitian_local_space import model


def contract_gradient(H, center, lo, hi, mid):
    numeric = np.array([[float(z.mid()) for z in row] for row in H])
    try:
        inverse = np.linalg.inv(numeric)
    except np.linalg.LinAlgError:
        inverse = np.eye(4)
    if not np.all(np.isfinite(inverse)):
        return lo, hi
    C = arb_mat(inverse.tolist())
    M = C * arb_mat(H)
    g = C * arb_mat([[iv(a, b)] for a, b in center])
    l, h = lo.copy(), hi.copy()
    for _ in range(3):
        for j in range(4):
            if M[j, j].contains(0):
                continue
            residual = -g[j, 0] - sum(M[j, k] * (iv(l[k], h[k]) - float(mid[k]))
                                      for k in range(4) if k != j)
            lower, upper = bounds(arb(float(mid[j])) + residual / M[j, j])
            l[j], h[j] = max(l[j], lower), min(h[j], upper)
            if l[j] > h[j]:
                return l, h
    return l, h


def cover(task):
    i, j, head, l, h, vc, rc, cap, depth, fresh = task
    ctx.prec = 144
    c = model(i, j)
    path = OUT / 'newton' / name(i, j) / ((head or 'root') + '.json.gz')
    if path.exists() and not fresh:
        return i, j, head, 'saved', read(path)['tally']
    records, start, count, packets = [], perf_counter(), 0, 0

    def visit(branch, lo, hi, bank=None, parent=None):
        nonlocal count, packets
        count += 1
        geo = c.geometry(lo, hi)
        if geo:
            records.append([branch, *geo])
            return
        if bank is None or (max(hi-lo) < .24 * max(parent[1]-parent[0])):
            pad = .09 * (hi-lo)
            dl, dh = lo - pad, hi + pad
            try:
                bank = c.region_packet(dl, dh, vc, rc)
                packets += 1
                parent = (dl, dh)
            except AssertionError as error:
                if not error.args or not isinstance(error.args[0], tuple) or len(error.args[0]) != 2:
                    raise
                bank = None
        if bank is not None:
            mid = (lo+hi) * .5
            jet = c.jet(bank, lo, hi, 2)
            signed = np.flatnonzero((jet[:4, 0] > 0) | (jet[:4, 1] < 0))
            if len(signed):
                records.append([branch, 'gradient', int(signed[0])])
                return
            H = hessian(jet)
            for k, (_, _, V) in enumerate(c.mir):
                if not normal_sign(H, V, c.n):
                    continue
                ml, mh, _ = c.mirror_hull(lo, hi, k)
                if np.any(ml < parent[0]) or np.any(mh > parent[1]):
                    continue
                if normal_sign(hessian(c.jet(bank, ml, mh, 2)), V, c.n):
                    records.append([branch, 'mirror', k])
                    return
            g = c.jet(bank, mid, mid, 1)
            end = mean_or_negative(H, g, lo, hi, mid)
            if end:
                records.append([branch, *end])
                return
            nl, nh = contract_gradient(H, g, lo, hi, mid)
            if np.any(nl > nh):
                records.append([branch, 'Newton_empty'])
                return
            ratio = (nh-nl) / np.maximum(hi-lo, 1.e-100)
            if np.min(ratio) < .55 or np.prod(ratio) < .4:
                records.append([branch, 'contract', nl.tolist(), nh.tolist()])
                visit(branch+'c', nl, nh, bank, parent)
                return
        if len(branch) >= depth or count >= cap:
            records.append([branch, 'open', lo.tolist(), hi.tolist()])
            return
        for bit, (a, b) in enumerate(c.split(lo, hi)):
            visit(branch+str(bit), a, b, bank, parent)

    visit('', np.asarray(l), np.asarray(h))
    tally = dict(Counter(row[1] for row in records))
    result = dict(i=i, j=j, head=head, box=[l, h], vc=vc, rc=rc, cap=cap, depth=depth,
                  nodes=count, packets=packets, records=records, tally=tally, seconds=perf_counter()-start)
    write(path, result)
    return i, j, head, count, tally, round(result['seconds'], 2)


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('families', nargs='+', type=int)
    p.add_argument('--jobs', type=int, default=1)
    p.add_argument('--head')
    p.add_argument('--fresh', action='store_true')
    p.add_argument('--cap', type=int, default=4096)
    p.add_argument('--depth', type=int, default=32)
    p.add_argument('--vector', type=float, default=10.)
    p.add_argument('--area', type=float, default=4.75)
    a=p.parse_args()
    tasks=[]
    for i,j in charts(a.families):
        for path,kind,*data in read(OUT/(name(i,j)+'.json.gz'))['rows']:
            if kind=='patch' and (not a.head or a.head==path):
                tasks.append((i,j,path,*data,a.vector,a.area,a.cap,a.depth,a.fresh))
    with ProcessPoolExecutor(max_workers=a.jobs) as pool:
        for f in as_completed([pool.submit(cover,t) for t in tasks]):
            print(f.result(),flush=True)
