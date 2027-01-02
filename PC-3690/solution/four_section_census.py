"""Collect both complete section replays and check the geodesic endpoint gates."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from flint import arb, ctx
import sympy as sp

DATA = Path(__file__).resolve().parent / 'data'


def collect(folder):
    codes = {''.join(v) for v in product('01', repeat=4)}
    files = {p.stem: p for p in (DATA / folder).glob('*.json')}
    assert set(files) == codes
    rows = [json.loads(files[k].read_text()) for k in sorted(codes)]
    assert sorted(x['code'] for x in rows) == sorted(codes)
    counts = Counter()
    for x in rows:
        counts.update(x['leaves'])
    assert sum(x['nodes'] for x in rows) + 16 == 2 * sum(counts.values())
    out = dict(prefixes=len(rows), nodes_below_prefixes=sum(x['nodes'] for x in rows),
               leaves=dict(counts), independent_boxes=sum(x['separate_boxes'] for x in rows),
               deepest_refinement=max(x['deepest'] for x in rows))
    for source, key in [('minimum_exact','production_lower'), ('independent_exact','alternate_lower')]:
        out[key] = [str(min(Fraction(r[source][i]) for r in rows if r[source][i] != 'None')) for i in range(4)]
    out['largest_D_trace'] = str(max(Fraction(r['max_D']) for r in rows))
    return out


def establish():
    ctx.prec = 150
    radius = arb(1) / 18
    length = arb(39) / 32 * (-(arb(4)/5).sqrt()*radius).exp()
    area = arb(151) / 128 * (-(arb(6)/5).sqrt()*radius/2).exp()
    assert length > arb(37)/32 and area > arb(73)/64
    e = arb('68.831070127') + arb('56.001')*radius**2/2
    w = arb('26.231529092') + arb('18.001')*radius**2/2
    assert e < arb('68.919') < arb('68.94') and w < arb('26.260') < arb('26.27')
    assert radius + arb(1)/2 < arb(9)/16
    b = sp.eye(5)
    b[:4,3] = sp.ones(4,1)/2
    root = sp.Matrix([[1,1,0,0], [1,-1,0,0], [0,0,1,1], [0,0,1,-1]])
    assert root.T*root == 2*sp.eye(4)
    image = root*b[:4,:4]
    assert all(v.is_Integer for v in image) and all(sum(c)%2 == 0 for c in image.columnspace())
    assert abs(image.det()) == 2 and b.det() == sp.Rational(1,2)
    k0, k1, k2, m0, m1, m2, q = sp.symbols('k0 k1 k2 m0 m1 m2 q')
    k = sp.Matrix([[k0,k1],[k1,k2]])
    m = sp.Matrix([[m0,m1],[m1,m2]])
    z = sp.Matrix([[0,1],[-1,0]])
    assert z*k*z.T == k.adjugate()
    assert sp.expand((k+q*m).det().diff(q).subs(q,0)-(z*k*z.T*m).trace()) == 0
    return dict(pointwise=collect('four_section_checked'), tube=collect('four_section_tube_checked'),
                length_floor=str(length), area_floor=str(area), endpoint_third_upper=str(e), endpoint_Wilson_upper=str(w))


if __name__ == '__main__':
    data = establish()
    (DATA/'four_section_census.json').write_text(json.dumps(data,indent=2)+'\n')
    for k in ('pointwise','tube'):
        d=data[k]
        print(k,d['leaves'],d['independent_boxes'],[float(Fraction(x)) for x in d['alternate_lower']])
    print(data['length_floor'],data['area_floor'],data['endpoint_third_upper'],data['endpoint_Wilson_upper'])
