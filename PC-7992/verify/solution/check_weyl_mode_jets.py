"""An independent two-ODE test of the attainable five-dimensional extreme jets."""
from math import comb
from flint import nmod_mat

from jet_rank import modular_rank
from weyl_mode_jets import samples


def test(order, time_degree, flat, prime, count):
    S,c,mass = (0,0,0) if flat else (5,2,12)
    size = 5*sum(comb(order-i+4,4) for i in range(time_degree+1))
    cap = None if time_degree == order else time_degree
    matrix, _ = samples(order,prime,S,c,mass,4,3*pow(2,-1,prime)%prime,count,cap)
    if order == 4:
        assert nmod_mat(matrix.tolist(),prime).rank() == size
    rank = modular_rank(matrix,prime,block=256)
    assert rank == size
    print(f'Separated ODEs, (S,c,mu)={(S,c,mass)}, prime {prime}, total <= {order}, time <= {time_degree}: rank {rank}/{size}.')


if __name__ == '__main__':
    test(4,4,False,1009,420)
    test(6,2,False,1009,1031)
    test(11,2,True,1009,7719)
    test(12,2,True,1009,10481)
