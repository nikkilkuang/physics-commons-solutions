"""Exact rank of a large small-prime matrix with bounded auxiliary memory."""
import numpy as np
from flint import nmod_mat


def _pivots(matrix, prime):
    reduced, rank = nmod_mat(matrix.tolist(), prime).rref()
    a = np.array(reduced.tolist(), dtype=np.int64)[:rank]
    return np.argmax(a != 0, axis=1)


def modular_rank(matrix, prime, block=128):
    """Block elimination, using exact integer-valued doubles in the dense products.

    The input is consumed. Products with at most block terms are below 2**52.
    Every entry is reduced modulo prime before its next product.
    """
    assert matrix.ndim == 2 and matrix.dtype.kind in 'iu'
    assert prime < 65536 and 2*block*prime**2 < 2**52
    a = np.asarray(matrix, dtype=np.uint16)
    rows, columns = a.shape
    pivot_count = 0

    for start in range(0, rows, block):
        end = min(start+block, rows)
        batch = a[start:end, pivot_count:]
        if batch.shape[1] == 0:
            break
        trial = min(end-start, batch.shape[1])
        square = nmod_mat(batch[:, :trial].tolist(), prime)
        if trial == end-start and square.rank() == trial:
            basis = batch
            inverse = square.inv()
            width = trial
        else:
            # In a deficient batch the whole row space must be tested.
            width = min(trial+16, batch.shape[1])
            pivots = _pivots(batch[:, :width], prime)
            if len(pivots) < end-start and width < batch.shape[1]:
                pivots = _pivots(batch, prime)
            width = len(pivots)
            if not width:
                continue
            # Sorted pivots satisfy pivots[i] >= i, so earlier swaps leave
            # each subsequent pivot in its original position.
            for i, col in enumerate(pivots):
                if i != col:
                    left = pivot_count+i
                    right = pivot_count+int(col)
                    a[start:, [left, right]] = a[start:, [right, left]]
            independent = _pivots(batch[:, :width].T, prime)
            assert len(independent) == width
            basis = batch[independent]
            inverse = nmod_mat(basis[:, :width].tolist(), prime).inv()

        pivot_count += width
        if end == rows or pivot_count == columns:
            break
        normalized = np.asarray(inverse.tolist(), dtype=np.int64).astype(np.float64) @ basis[:, width:].astype(np.float64)
        normalized -= prime*np.floor(normalized/prime)
        for first in range(end, rows, 256):
            chunk = a[first:min(first+256, rows)]
            current = chunk[:, pivot_count:].astype(np.float64)
            current -= chunk[:, pivot_count-width:pivot_count].astype(np.float64) @ normalized
            current -= prime*np.floor(current/prime)
            chunk[:, pivot_count:] = current.astype(np.uint16)

    return pivot_count
