"""Verify the closed annuli with the real modulus of the simplified Cauchy kernel."""
from fractions import Fraction
import json
from pathlib import Path

from flint import arb, ctx

from ambient import bounds

DATA = Path(__file__).resolve().parent / 'data' / 'local_d_annuli'


def read(path):
    return json.loads(path.read_text())


def rational(x):
    x = Fraction(x)
    return arb(x.numerator) / x.denominator


def contour(masses, left, right):
    n = 10
    ntheta = 5 * len(masses)
    total = arb(0)
    for j in range(ntheta):
        angle = arb.pi() * arb(j).union(arb(j + 1)) / (2 * ntheta)
        x = 2 * angle.cos()
        y = 3 * angle.sin() / 2
        norm = (x*x + y*y).sqrt()
        speed = (4*angle.sin()**2 + (3*angle.cos()/2)**2).sqrt()
        for sx in (x, -x):
            cells = []
            for k in range(6):
                r0 = left + (right-left)*k/6
                r1 = left + (right-left)*(k+1)/6
                r = rational(r0).union(rational(r1))
                difference = ((sx-r)**2 + y**2).sqrt()
                numerator = (((n+2)*sx-n*r)**2 + ((n+2)*y)**2).sqrt()
                cells.append((r**n * numerator / (n * norm**(n+1) * difference**3)).upper())
            total += arb(masses[j//5]) * speed * max(cells)
    return (total/(2*ntheta)).upper()


def main():
    roots = read(DATA/'curvature_check_9_32.json')['radii']
    original = read(DATA/'eighth_radial_join.json')
    mass = read(DATA/'blade_contour_independent.json')
    ends = read(DATA/'eight_angular/endpoint_checks.json')
    rows = []
    for center, target in [('0', '19/32'), ('2', '5/8')]:
        left = Fraction(roots[center])
        endpoint = {Fraction(row['radius']): arb(row['independent']) for row in ends[center]}
        for rec in original['records']:
            if str(rec['center']) != center:
                continue
            right = Fraction(rec['h'])
            assert left == Fraction(rec['l']) and left < right
            tail = contour(mass['values'][center], left, right)
            loss = sum(arb(rec[key][1]) for key in ['secant','finite_and_omitted'])
            result = min(endpoint[left],endpoint[right])-tail-loss
            assert result > 0
            rows.append(dict(center=center, left=str(left), right=str(right),
                             contour=bounds(tail)[1], lower=bounds(result)[0]))
            left = right
        assert left == Fraction(target)
    assert len(rows) == 12
    density = read(DATA/'density_replay.json')
    systoles = []
    for radius in ('19/32','5/8'):
        d, = [z for z in density['records'] if z['radius'] == radius]
        assert arb(d['maximum_distance']) < rational(radius)
        assert d['min_Bernstein'] > 1 and d['q'] == 14523 and d['den'] == 10000
        systoles.append(d)
    doc = dict(minimum=min(row['lower'] for row in rows), intervals=rows, systoles=systoles)
    (DATA/'eighth_real_modulus_join.json').write_text(json.dumps(doc,indent=2)+'\n')
    print(len(rows),doc['minimum'],flush=True)


if __name__ == '__main__':
    ctx.prec = 170
    main()
