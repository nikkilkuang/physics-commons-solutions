"""Group the integer norm polynomials on a four-dimensional fixed locus."""
from itertools import combinations_with_replacement

import numpy as np
from numba import njit

from box_charges import enumerate_box
from ewald import compound


@njit(cache=True)
def group_forms(vectors, weights, pairs, starts, indices, coefficients):
    """Two rows coincide exactly when every integer polynomial coefficient agrees."""
    n = len(vectors)
    width = len(starts) - 1
    capacity = 1
    while capacity < 2 * n:
        capacity *= 2
    occupied = np.full(capacity, -1, np.int64)
    labels = np.empty((n, width), np.int64)
    counts = np.zeros(n, np.int64)
    products = np.empty(len(pairs), np.int64)
    row = np.empty(width, np.int64)
    size = 0
    for i in range(n):
        for j in range(len(pairs)):
            products[j] = vectors[i, pairs[j, 0]] * vectors[i, pairs[j, 1]]
        key = 0
        for j in range(width):
            value = 0
            for k in range(starts[j], starts[j + 1]):
                value += coefficients[k] * products[indices[k]]
            row[j] = value
            key = (key * 100003 + value) % 2147483647
        slot = key & (capacity - 1)
        while occupied[slot] >= 0:
            pos = occupied[slot]
            if np.array_equal(labels[pos], row):
                break
            slot = (slot + 1) & (capacity - 1)
        if occupied[slot] < 0:
            occupied[slot] = size
            labels[size] = row
            size += 1
        counts[occupied[slot]] += weights[i]
    return labels[:size].copy(), counts[:size].copy()


def sparse_packet(chart, lower, vc, rc):
    slots = [None] * 4
    for side in range(2):
        u, data = enumerate_box(lower[side], vc, rc)
        # The entries of the exterior-square transform are two signed products.
        assert 2 * int(np.abs(u).max())**2 < 2**60
        for rank, (vec, weights) in enumerate(data, 1):
            transform = u if rank == 1 else compound(u)
            dim = transform.shape[0]
            bound = dim * int(np.abs(vec).max()) * int(np.abs(transform).max())
            assert bound < 2**60
            co = np.ascontiguousarray(vec @ transform.T, dtype=np.int64)
            mon, A, normalization = chart.coefficients(side, rank)
            assert dim**2 * int(np.abs(co).max())**2 * int(np.abs(A).max()) < 2**51
            assert len(weights) * int(weights.max()) < 2**60
            weights = np.ascontiguousarray(weights, dtype=np.int64)
            si, mi = np.nonzero(np.any(A != 0, axis=(2, 3)))
            pairs = np.array(list(combinations_with_replacement(range(dim), 2)), np.int64)
            p, q = pairs.T
            vals = A[si[:, None], mi[:, None], p, q].copy()
            off = p != q
            vals[:, off] += A[si[:, None], mi[:, None], q[off], p[off]]
            rr, cc = np.nonzero(vals)
            ends = np.r_[0, np.cumsum(np.bincount(rr, minlength=len(si)))]
            labs, counts = group_forms(co, weights, pairs, ends, cc, vals[rr, cc])
            assert int(weights.sum()) < 2**45 and weights.sum() == counts.sum()
            # Use the same deterministic lexicographic order as the direct census.
            sort = np.lexsort(tuple(labs.T[::-1]))
            mi0 = np.array([chart.all_monomials.index(mon[k]) for k in mi])
            slots[2*(rank-1)+side] = (labs[sort].astype(float), counts[sort], si, mi0,
                                       normalization, A.shape[0])
    return slots


class LocalPackets:
    def __init__(self, chart, shared):
        self.chart = chart
        self.shared = shared
        self.cache = {}
        self.parent = None

    def select_parent(self, path):
        lower, upper = self.chart.box
        for c in path:
            lower, upper = self.chart.split(lower, upper)[int(c)]
        new = tuple(lower), tuple(upper)
        if new != self.parent:
            self.cache.clear()
            self.parent = new

    def source(self, lo, hi, lower, vc, rc):
        if self.shared:
            left, right = self.parent
            if np.all(lo >= left) and np.all(hi <= right):
                key = vc, rc
                if key not in self.cache:
                    pair, _ = self.chart.lower_metrics(np.array(left), np.array(right))
                    self.cache[key] = sparse_packet(self.chart, pair, vc, rc)
                return self.cache[key]
        return sparse_packet(self.chart, lower, vc, rc)
