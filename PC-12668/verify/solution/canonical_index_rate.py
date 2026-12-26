"""Directed bounds for the log-temperature coefficient and independent radial counts."""
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np


def pi_bounds():
    # Machin's identity, checked by exact complex multiplication.
    def prod(z,w):
        return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]
    z=(5,1)
    z=prod(prod(z,z),prod(z,z))
    real,imag=prod(z,(239,-1))
    assert real==imag and real>0
    def atan(q):
        N=20
        s=sum(Fraction((-1)**k,q**(2*k+1)*(2*k+1)) for k in range(N))
        return s,s+Fraction(1,q**(2*N+1)*(2*N+1))
    a,b=atan(5)
    c,d=atan(239)
    return 16*a-4*d,16*b-4*c


def sqrt_bounds(q):
    scale=10**16
    lower=math.isqrt(q.numerator*scale**2//q.denominator)
    left,right=Fraction(lower,scale),Fraction(lower+1,scale)
    assert 0<=left*left<=q<right*right
    return left,right


def verify(table,physical):
    quarter=Fraction(1,4)
    frequencies=[]
    for m in range(2,39):
        a,b=map(lambda v:Fraction(str(v)),table[m])
        frequencies.append((sqrt_bounds(-quarter-b)[0],sqrt_bounds(-quarter-a)[1]))
    pi_lo,pi_hi=pi_bounds()
    lo=2*sum(v[0] for v in frequencies)/pi_hi
    hi=2*sum(v[1] for v in frequencies)/pi_lo
    assert Fraction('32.42309673')<lo<=hi<Fraction('32.42309678')
    e_freq=np.sqrt(-.25-np.array([physical[m] for m in range(2,39)]))
    physical_rate=2*e_freq.sum()/math.pi
    assert abs(physical_rate-float(lo))<6.e-8 and abs(physical_rate-float(hi))<6.e-8
    print('Limiting coefficient in (32.42309673, 32.42309678) by rational comparisons; '
          f'independent electric sum {physical_rate:.12f}.')
    for L in (16.,64.,144.,256.):
        # Dirichlet discretization of -d_y^2 - omega^2, counted by LDL pivots.
        cells=math.ceil(L/.014)
        v=2-(L/cells*e_freq)**2
        pivot=v.copy()
        counts=(pivot<0).astype(int)
        for _ in range(cells-2):
            pivot=v-1/pivot
            counts+=pivot<0
        exact=np.ceil(e_freq*L/math.pi).astype(int)-1
        assert np.array_equal(exact,counts)
        print(f'Exact-product log length {L:g}: {2*counts.sum()} negative Dirichlet '
              f'directions in the 74 channels; count/length {2*counts.sum()/L:.8f}.')


def from_transcript(path):
    pattern=r'm=(\d+), mass in \[([-.\d]+),([-.\d]+)\]; independent electric mass ([-.\d]+)'
    rows=re.findall(pattern,Path(path).read_text())
    table={int(i):(a,b) for i,a,b,_ in rows}
    physical={int(i):float(v) for i,_,_,v in rows}
    assert set(table)==set(range(2,40))
    verify(table,physical)


if __name__=='__main__':
    from_transcript(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('verification.txt'))
