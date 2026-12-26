"""Cartesian null dyads and directional unisolvence for the Weyl jet test."""
from math import comb

import numpy as np
from flint import nmod_mat

from jet_rank import modular_rank
from weyl_plane_jets import jet_matrix


def test(order, cap, prime, expected):
    size = 5*sum(comb(order-i+4, 4) for i in range(cap+1))
    matrix = jet_matrix(order, cap, prime, size+64)
    if order == 4:
        assert nmod_mat(matrix.tolist(),prime).rank() == expected
    rank = modular_rank(matrix, prime, block=256)
    assert rank == expected
    print(f'Cartesian dyads, prime {prime}, total <= {order}, time <= {cap}: rank {rank}/{size}.')


def check_interpolation():
    # Integer lower-set Newton interpolation has nonzero diagonal on the simplex.
    from math import factorial
    for j in range(17):
        labels = [(a,b,c) for a in range(j+1) for b in range(j-a+1) for c in range(j-a-b+1)]
        assert len(labels) == comb(j+3,3)
        assert all(factorial(a)*factorial(b)*factorial(c)%1013 for a,b,c in labels)
    # Check the exact product-and-reduction routine against FLINT on singular matrices.
    rng = np.random.default_rng(7992007)
    for p in (7,1009):
        mat = rng.integers(0,p,(145,43)) @ rng.integers(0,p,(43,131)) % p
        mat[:5] = 0
        mat[:,:6] = 0
        assert modular_rank(mat,p,16) == nmod_mat(mat.tolist(),p).rank()


if __name__ == '__main__':
    check_interpolation()
    test(4,4,1013,630)
    test(11,2,1013,15405)
    test(12,2,1013,20930)
