"""Recompute a difficult ambient inertia on the verified final Newton image."""
import argparse
from pathlib import Path

import sympy as sy
from flint import ctx

from ambient import certificate
from critical_three_certificates import NAMES, coordinate, inside
from critical_three_cover import read, write
from critical_three_membership import membership_record


def tighten(path):
    z = read(path)
    image = membership_record(path)['image']
    assert inside(image, z['refined'])
    chart = coordinate(z['mode'], z['i'], z['j'])
    metric = chart.metric(image, sy.Matrix(z['gram_basis']))
    for vc, rc in ((14, 6.5), (17, 7.5), (19, 8.25)):
        h = certificate(metric, NAMES[z['o']], vc, rc, binned=True)
        if h['negative_interval'][0] == h['negative_interval'][1]:
            z['hessian_box'] = image
            z['hessian'] = h
            z['cutoffs'] = [vc, rc]
            write(path, z)
            print(path, h['negative_interval'], h['operator_error'], flush=True)
            return
    raise ArithmeticError((path, h['negative_interval'], h['operator_error']))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('files', type=Path, nargs='+')
    args = p.parse_args()
    ctx.prec = 164
    for file in args.files:
        tighten(file)
