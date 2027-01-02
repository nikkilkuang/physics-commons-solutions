"""Emit or verify an exact, self-contained degree-four disk certificate for one graph6 input."""
from argparse import ArgumentParser
from math import comb, gcd
from pathlib import Path
import json
import sys

from finite_reference import INNER, biclique, comparator, components, decode, induced, multiply
from size17_reference import ordinary


def schur_steps(polynomial, circle):
    center,a,b = circle
    n = len(polynomial)-1
    row = [a**k * b**(n-k) * sum(comb(j,k)*center**(j-k)*polynomial[j]
                                  for j in range(k,n+1)) for k in range(n+1)]
    steps = []
    while len(row)>1:
        top,constant = row[-1],row[0]
        if abs(top)<=abs(constant):
            raise ValueError(f'The residual polynomial fails the strict disk at center {center}.')
        next_row = [top*x-constant*y for x,y in zip(row[1:],reversed(row[:-1]),strict=True)]
        divisor = gcd(*next_row)
        assert divisor>0
        steps.append([top,constant,divisor])
        row = [x//divisor for x in next_row]
    assert row[0]
    return dict(center=center,radius=[a,b],steps=steps,final=row[0])


def witness(code):
    g = decode(code)
    if any(row.bit_count()>4 for row in g):
        raise ValueError('The input exceeds the degree-four bound.')
    base = comparator()
    marked = []
    residual = (1,)
    for vs in components(g):
        h = induced(g,vs)
        if biclique(h):
            marked.append(list(vs))
        else:
            residual = multiply(residual,ordinary(h))
    whole = residual
    for _ in marked:
        whole = multiply(whole,base)
    assert whole==ordinary(g)
    return dict(graph6=code,coefficients=list(whole),biclique_components=marked,
                remaining_coefficients=list(residual),disks=[schur_steps(residual,c) for c in INNER])


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--verify',type=Path,help='verify a previously emitted JSON certificate')
    args=parser.parse_args()
    if not __debug__:parser.error('Enable Python assertions.')
    if args.verify:
        record=json.loads(args.verify.read_bytes())
        if record!=witness(record['graph6']):
            raise ValueError('The supplied certificate disagrees with exact regeneration.')
        print('Verified both disks and all listed biclique components.')
    else:
        code=sys.stdin.readline().strip()
        print(json.dumps(witness(code),indent=2))
