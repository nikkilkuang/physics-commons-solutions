"""Check all pooled labels directly from the original columns and bound range reduction."""
from math import factorial
import json

from flint import arb, ctx
import numpy as np

from check_marked_forest import DOMAIN


def canonical(rows):
    result = rows.copy()
    v = result[:, 1:]
    assert np.all(np.any(v != 0, axis=1))
    first = (v != 0).argmax(axis=1)
    v *= np.sign(v[np.arange(len(v)), first])[:, None]
    return result


def check():
    ctx.prec = 180
    raw = np.loadtxt(DOMAIN / 'physical_charges.txt', skiprows=1, dtype=np.int64)
    labels = np.load(DOMAIN / 'charges.npz')['rows']
    assert raw.shape == (66142, 12) and int(abs(raw[:, 2:]).max()) < 256
    i, j = np.triu_indices(5, 1)
    x, y = raw[:, 2:7], raw[:, 7:]
    calculated = np.zeros_like(labels)
    calculated[:, 0] = raw[:, 0]
    vectors = calculated[:, 0] < 2
    calculated[vectors, 1:6] = x[vectors]
    blade = x[~vectors][:, i] * y[~vectors][:, j] - x[~vectors][:, j] * y[~vectors][:, i]
    denominator = raw[~vectors, 1, None]
    assert np.all(blade % denominator == 0)
    calculated[~vectors, 1:] = blade // denominator
    assert np.array_equal(canonical(calculated), canonical(labels))
    keys = np.unique(canonical(calculated), axis=0)
    audit = json.loads((DOMAIN / 'pool_audit.json').read_text())
    assert sum(sum(z['rows']) for z in audit['records']) == audit['contributions'] == 45724
    assert len(keys) == audit['union'] == 16652
    pivot = min(z['least_pivot'] for z in audit['records'])
    assert pivot > 8e-10
    u = arb(2)**-53
    e = abs(arb(float('.69314718055994530942')) - arb(2).log())
    assert e < u
    radius = arb('.35')
    tail = radius.exp() * radius**23 / factorial(23)
    error = 2 * (tail + ((1+u)**70 - 1) * radius.exp() + radius.exp()*4*u)
    assert error < arb('1e-13')
    record = dict(input_rows=len(raw), unique_per_slot=np.bincount(keys[:, 0]).tolist(),
                  max_column_entry=int(abs(raw[:, 2:]).max()), max_denominator=int(raw[:, 1].max()),
                  least_audit_pivot=pivot, rounded_log2_error=str(e), reduced_exponential_error=str(error))
    (DOMAIN / 'pool_review.json').write_text(json.dumps(record, indent=2) + '\n')
    print(record)


if __name__ == '__main__':
    check()
