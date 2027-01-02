"""Verify stored Krawczyk center gradients directly at the recorded dyadics."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor
from time import perf_counter

import numpy as np

from plane_cover import OUT, rows, point
from plane_sums import Flat, direct_gradient
from planespace import models


def check(index):
    start = perf_counter()
    saved = json.loads((OUT / f'roots_{index:02d}.json').read_text())
    flat = Flat(models(rows()[index]))
    records = []
    for ob, roots in enumerate(saved['roots']):
        for j, root in enumerate(roots):
            xy = root['center']
            base = np.array(root['gradient'])
            for vc, rc in [(16, 7), (19, 8.5), (22, 10)]:
                packet = flat.packet(point(*xy), vc, rc)
                g = direct_gradient(packet, xy)[ob]
                if np.all(g[:, 0] >= base[:, 0]) and np.all(g[:, 1] <= base[:, 1]):
                    break
            else:
                raise ArithmeticError((index, ob, j, xy, g, base))
            records.append(dict(objective=ob, root=j, center=xy, gradient=g.tolist(),
                                vector=vc, area=rc))
    result = dict(id=saved['id'], records=records, seconds=perf_counter()-start)
    (OUT / f'centers_{index:02d}.json').write_text(json.dumps(result, separators=(',', ':'))+'\n')
    return index, len(records), result['seconds']


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('indices', type=int, nargs='*')
    ap.add_argument('--jobs', type=int, default=4)
    args = ap.parse_args()
    ids = args.indices or [i for i in range(39) if (OUT / f'roots_{i:02d}.json').exists()
                           and not (OUT / f'centers_{i:02d}.json').exists()]
    with ProcessPoolExecutor(args.jobs) as pool:
        for result in pool.map(check, ids):
            print(*result, flush=True)
