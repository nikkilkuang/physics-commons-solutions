"""Re-evaluate the physical curvature at each ambient exit of a four-dimensional family."""
from argparse import ArgumentParser
from hashlib import sha256
import json

from flint import ctx
import numpy as np

from check_hermitian_mirrors import rectangle
from critical_three_cover import read
from hermitian_directions import physical
from hermitian_local_cover import OUT, hessian
from hermitian_local_space import model
from hermitian_newton import contract_gradient
from three_directional import check


def check_source(src, base=OUT):
    ctx.prec = 176
    rows = []
    doc = read(src)
    family = doc['i']
    if not doc['tally'].get('ambient', 0):
        return []
    chart = model(family, doc['j'])
    tree = {key: (kind, args) for key, kind, *args in doc['records']}
    for key, (kind, args) in tree.items():
        if kind != 'ambient':
            continue
        cert = doc['directions'][args[0]]
        # Certify each proposed physical direction on its whole stored box.
        l, h = np.array(cert['lo']), np.array(cert['hi'])
        direction = np.array(cert['direction'], dtype=np.int64)

        def variation(low, high):
            lower, _ = chart.lower_metrics(low, high)
            return check(chart, low, high, direction, den=cert['den'], vc=14., rc=6.,
                         frame=physical, lower_pair=lower)

        physical_check = variation(l, h)
        assert physical_check['interval'][1] < 0
        # Reconnect this sign to the direct leaf with a fresh gradient packet.
        a, b = rectangle(tree, key, chart)
        packet = chart.region_packet(a, b, 14., 6.)
        mid = (a+b)/2
        matrix = hessian(chart.jet(packet, a, b, 2))
        g0 = chart.jet(packet, mid, mid, 1)
        low, high = contract_gradient(matrix, g0, a, b, mid)
        residual = None
        if np.all(low <= high) and not (np.all(low >= l) and np.all(high <= h)):
            residual = variation(low, high)
            assert residual['interval'][1] < 0
        rows.append(dict(source=str(src.relative_to(base)), source_sha256=sha256(src.read_bytes()).hexdigest(),
                         key=key, index=args[0], leaf=[a.tolist(), b.tolist()],
                         contracted=[low.tolist(), high.tolist()], stored=[l.tolist(), h.tolist()],
                         recomputed=physical_check, residual=residual))
        print(family, src.parent.parent.name, doc['head'], key, physical_check['interval'], flush=True)
    return rows


def run(family):
    joined = json.loads((OUT / f'joined_{family}.json').read_text())[0]
    rows = []
    for mode, label in [('models', 'chebyshev'), ('bernstein', 'bernstein')]:
        start = len(rows)
        for src in sorted((OUT / mode).glob(f'chart_{family:02d}_*/*.json.gz')):
            rows.extend(check_source(src))
        assert len(rows) - start == joined[label].get('ambient', 0)
    target = OUT / f'ambient_replay_{family}.json'
    target.write_text(json.dumps(rows, indent=2)+'\n')


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('families', type=int, nargs='+')
    for family in parser.parse_args().families:
        run(family)
