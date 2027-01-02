"""Certify local-minimum exclusions conditional on a second squared systole floor."""
import argparse
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor, as_completed
from time import perf_counter

from flint import arb, ctx

from check_section_functional import Section
from local_minimum_bound import Proposal
from flat_support import DATA

OUT = DATA / 'axial_rectangles'


def label(x):
    return str(float(x)).replace('.', 'p')


def certify(row):
    obj, o, l, h, other = row
    ctx.prec = 150
    tag = '_'.join([obj, str(o), label(l), label(h), label(other)])
    path = OUT / (tag + '.json')
    if path.exists():
        return [*row, 'exists']
    start = perf_counter()
    failures = []
    for n, d, k, margin in ((7, 3, -1, .0004), (9, 4, -1, .0005),
                            (9, 4, 2, .001), (11, 5, 3, .0005)):
        try:
            spec = Proposal(obj, o, l, h, n, d, k, other).solve(margin)
            pieces = []
            def check(a, b, depth):
                try:
                    res = Section(spec, a, b, other).cert(arb(0))
                    pieces.append(dict(lo=a, hi=b, **res))
                except ArithmeticError:
                    if depth <= 0:
                        raise
                    mid = (a+b)/2
                    check(a, mid, depth-1)
                    check(mid, b, depth-1)
            check(l, h, 3 if k >= 0 else 1)
            out = dict(objective=obj,orientation=o,lo=l,hi=h,other=other,spec=spec,pieces=pieces)
            path.write_text(json.dumps(out,separators=(',',':'))+'\n')
            return [*row, len(pieces), round(perf_counter()-start, 2)]
        except (ArithmeticError, ValueError) as exc:
            failures.append([n,d,k,str(exc)])
    (OUT/(tag+'.failed')).write_text(json.dumps(failures)+'\n')
    return [*row,'unresolved',failures[-1][-1],round(perf_counter()-start,2)]


if __name__ == '__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--jobs',type=int,default=3)
    ap.add_argument('--rows',type=Path,required=True)
    args=ap.parse_args()
    OUT.mkdir(exist_ok=True)
    rows=json.loads(args.rows.read_text())
    with ProcessPoolExecutor(args.jobs) as pool:
        for r in as_completed([pool.submit(certify, t) for t in rows]):
            print(r.result(),flush=True)
