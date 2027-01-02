"""Re-isolate saved plane zeros directly on both their large and final boxes."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
from time import perf_counter

import numpy as np

from plane_cover import OUT, middle, rows
from plane_roots import inside, kraw
from plane_sums import Flat, derivative, direct_gradient
from planespace import models


def certify_box(flat, box, ob, final):
    center = middle(box)
    cutoffs = [(15, 6.5), (19, 8.5), (22, 10), (25, 11)] if final else [(15, 6.5), (18, 8)]
    for vc, rc in cutoffs:
        packet = flat.packet(box, vc, rc)
        hess = derivative(flat.table, packet, box)[ob]
        grad = direct_gradient(packet, center)[ob]
        proof = kraw(box, hess, grad, True)
        if proof and proof['contraction'] < 1 and inside(proof['image'], box, True):
            return dict(cutoffs=[vc, rc], image=proof['image'], norm=proof['contraction'])
    raise ArithmeticError((ob, box, cutoffs, proof))


def check(i):
    start = perf_counter()
    row = rows()[i]
    flat = Flat(models(row))
    roots = json.loads((OUT / f'roots_{i:02d}.json').read_text())['roots']
    ambient = json.loads((OUT / f'hess_{i:02d}.json').read_text())['certificates']
    records = []
    for ob, group in enumerate(roots):
        for j, root in enumerate(group):
            wide = root['rectangle']
            small = next((v.get('refined', root['refined']) for v in ambient
                          if v['ob'] == ob and v['root'] == j), root['refined'])
            assert inside(small, wide)
            records.append(dict(objective=ob, root=j, wide=certify_box(flat, wide, ob, False),
                                small=certify_box(flat, small, ob, True)))
    secs = perf_counter() - start
    (OUT / f'reisolated_{i:02d}.json').write_text(
        json.dumps(dict(id=row['id'], records=records, seconds=secs), separators=(',', ':'))+'\n')
    return i, len(records), secs


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('indices', nargs='*', type=int)
    ap.add_argument('--jobs', type=int, default=4)
    args = ap.parse_args()
    ids = args.indices or [i for i in range(39) if not (OUT / f'reisolated_{i:02d}.json').exists()]
    with ProcessPoolExecutor(args.jobs) as pool:
        for f in as_completed([pool.submit(check, i) for i in ids]):
            print(f.result(), flush=True)
