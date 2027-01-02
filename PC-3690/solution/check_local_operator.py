"""Bound high directional derivatives using powers of independently assembled block Grams."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations_with_replacement as words, permutations
from math import factorial, prod
from pathlib import Path
import json

import numpy as np
from flint import arb, ctx

from ambient import bounds

DATA = Path(__file__).resolve().parent / 'data'
OUT = DATA / 'local_d_annuli'
CO = list(words(range(5), 2))
# Degree ten and letters 0,...,14 fit a base-eleven signed 64-bit encoding.
DIGIT = [11**i for i in range(15)]
DEN = 256


def multiplicity(word):
    return factorial(len(word)) // prod(factorial(n) for n in Counter(word).values())


def letter(word):
    return sum(DIGIT[j] for j in word)


def partition(d):
    by_sign = defaultdict(list)
    for word in words(range(15), d):
        mask = 0
        for i in word:
            a, b = CO[i]
            mask ^= (1 << a) ^ (1 << b)
        by_sign[mask].append(word)
    assert sum(map(len, by_sign.values())) == len(list(words(range(15), d)))
    return by_sign


def coefficient_orbits(n):
    prefix = 'radial_high_polynomial_' if n > 8 else 'radial_polynomial_'
    z = json.loads((DATA / f'{prefix}{n}.json').read_text())
    assert z['degree'] == n and z['cutoffs'] == [12, 5.0]
    codes = {}
    sizes = []
    for label, item in enumerate(z['orbits']):
        v = item['key']
        orbit = set()
        for p in permutations(range(5)):
            w = tuple(sorted(CO.index(tuple(sorted([p[CO[i][0]], p[CO[i][1]]]))) for i in v))
            orbit.add(letter(w))
        assert len(orbit) == item['multiplicity']
        for k in orbit:
            assert k not in codes
            codes[k] = label
        sizes.append(multiplicity(v) * (arb(2)**sum(CO[i][0] != CO[i][1] for i in v)).sqrt())
    keys = np.array(sorted(codes), dtype=np.int64)
    return z, keys, np.array([codes[int(k)] for k in keys]), sizes


def norm_inf(M):
    # Positive sums of at most 1088 entries in this census.
    assert M.shape[1] < 4096 and np.all(np.isfinite(M))
    return arb(float(np.sum(np.abs(M), axis=1).max())) * (1 + arb(2)**-39) + arb(2)**-960


def check_block(A, E):
    # A is dyadic and exactly represented, E is an integer table of errors.
    # Every order of summation with bounded intermediate rounding is allowed.
    F = A.astype(float) / DEN
    scale = 2**20
    F /= scale
    e = (arb(int(E.sum(1).max())) * int(E.sum(0).max())).sqrt() / DEN
    assert max(E.shape) * int(E.max()) < 2**60
    g = arb(2)**-39
    err = g * norm_inf(F) * norm_inf(F.T) + arb(2)**-960
    K = F @ F.T
    best = None
    hist = []
    for p in range(4):
        m = norm_inf(K)
        b = scale * (m + err).root(2**(p+1)) + e
        hist.append(bounds(b)[1])
        best = b.upper() if best is None else min(best, b.upper())
        if p < 3:
            err = 2 * m * err + err**2 + g * m**2 + arb(2)**-960
            K = K @ K
    return dict(shape=list(A.shape), error=bounds(e)[1], powers=hist, upper=bounds(best)[1])


def run(n):
    doc, keys, classes, divisors = coefficient_orbits(n)
    left, right = partition(n//2), partition(n - n//2)
    out = {str(c): [] for c in (0, 2)}
    assert max(DIGIT)*n < 2**63
    for mask in (0, 3, 15):
        rows, cols = left[mask], right[mask]
        a = np.array([letter(w) for w in rows], dtype=np.int64)
        b = np.array([letter(w) for w in cols], dtype=np.int64)
        tags = a[:,None] + b
        ids = np.searchsorted(keys, tags)
        assert np.array_equal(keys[ids], tags)
        mult = np.outer(list(map(multiplicity, rows)), list(map(multiplicity, cols)))
        base = int(mult.max()) + 1
        args, ix = np.unique(classes[ids]*base + mult, return_inverse=True)
        ix = ix.reshape(ids.shape)
        for ob in (0, 2):
            mid, err = [], []
            for t in args:
                label, v = divmod(int(t), base)
                lo, hi = doc['orbits'][label]['coeff'][ob]
                interval = DEN * arb(lo).union(arb(hi)) * arb(v).sqrt() / divisors[label]
                center = round(float(interval.mid()))
                delta = int(abs(interval - center).upper().ceil().unique_fmpz())
                assert 0 <= delta < 2**52 and abs(center) < 2**52
                mid.append(center); err.append(delta)
            z = check_block(np.array(mid,np.int64)[ix], np.array(err,np.int64)[ix])
            z['mask'] = mask
            out[str(ob)].append(z)
            print(n, mask, ob, z['upper'], flush=True)
    result = dict(degree=n, divisor=DEN, blocks=out,
                  upper={k:max(z['upper'] for z in v) for k,v in out.items()})
    (OUT / f'operator_power_{n}.json').write_text(json.dumps(result,indent=1)+'\n')


if __name__ == '__main__':
    p = ArgumentParser(); p.add_argument('degrees',nargs='+',type=int)
    ctx.prec = 160
    for k in p.parse_args().degrees: run(k)
