"""Apply the stationary wave operator using ordinary Taylor jets in four variables.

The computation includes the transverse label derivatives even at points where
the three-label graph has high vanishing order. It does not grade the jets by
the graph weights used in the proof.
"""

from math import factorial
from itertools import product

import numpy as np
from numpy.polynomial.legendre import leggauss
from sympy.polys import ring, QQ


R, s, x, y, z = ring("s,x,y,z", QQ)
space = (x,y,z)
coordinates = (s,x,y,z)


def truncate(f, degree):
    return R.from_dict({exp: c for exp,c in f.items() if sum(exp) <= degree})


def dot(a,b):
    return sum((ai*bi for ai,bi in zip(a,b)),R.zero)


def cross(a,b):
    return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))


def affine_coefficients(f, A, through):
    """Return the full stationary inverse metric, density and reciprocal.

    The angular coframe is ((1+x)dx, dy+(y+s)dz, dz).
    """
    rho = 1+x
    inv_rho = sum(((-x)**j for j in range(through+1)), R.zero)
    mix = y+s
    q = ((inv_rho**2, R.zero, R.zero),
         (R.zero, 1+mix**2, -mix),
         (R.zero, -mix, R.one))
    Aup = tuple(dot(row,A) for row in q)
    p = [[dot(Aup,A)+f**2,*(-a for a in Aup)]]
    for a,row in zip(Aup,q):
        p.append([-a,*row])
    return [[truncate(rho*component,through) for component in row] for row in p], inv_rho


def wave(data, matrix, inv_rho, degree):
    grad = tuple(data.diff(v) for v in coordinates)
    flux = tuple(truncate(dot(row,grad),degree+1) for row in matrix)
    div = sum((b.diff(v) for b,v in zip(flux,coordinates)),R.zero)
    return truncate(inv_rho*div,degree)


def expected_norm(P,m):
    total = 0
    for order in product(space,repeat=m):
        coefficient = P
        for direction in order:
            coefficient = coefficient.diff(direction)
        total += int(coefficient.get((0,0,0,0),0))**2
    return 2**m*total


def round_integral(P,m):
    # Independent positive check via the spherical mean and the radial Laplacian.
    lat, weights = leggauss(2*m+2)
    long = 2*np.pi*np.arange(4*m+5)/(4*m+5)
    mean = 0.
    for cosine, w in zip(lat,weights):
        sin = np.sqrt(1-cosine**2)
        xv,yv = sin*np.cos(long),sin*np.sin(long)
        values = np.zeros_like(long)
        for (_,i,j,k),c in P.items():
            values += float(c)*xv**i*yv**j*cosine**k
        mean += w*np.mean(values**2)/2
    return factorial(2*m+1)*mean


def harmonic(m):
    # Two nonparallel real solid harmonics and a differently phased third one.
    def pair(a,b):
        re,im = R.one,R.zero
        for _ in range(m):
            re,im = a*re-b*im,b*re+a*im
        return re,im
    return 2*pair(x,y)[0]+pair(y,z)[0]+pair(z,x)[1]


def compute(m,tilted=False):
    P = harmonic(m)
    grad = tuple(P.diff(a) for a in space)
    assert sum((b.diff(a) for a,b in zip(space,grad)),R.zero) == 0
    # At s=0 the form on the graph is radial-gauge to all orders. The normal
    # derivatives of both f and A are deliberately nonzero and independent.
    f = P + x**(m+1)-3*z**(m+2) + s*(3+2*y+s)
    A = tuple(b/QQ(m+1) for b in cross(grad,space))
    # i_Y * dP has components grad(P) cross Y.
    correction = (-y*x**m+s*(1+z), x**(m+1)+s*(2+x), -3*s)
    A = [a+b for a,b in zip(A,correction)]
    if tilted:
        # A lower-order rotation violates the spinor graph condition.
        A[0] -= 2*y
        A[1] += 2*x
    matrix,inv = affine_coefficients(f,A,2*m+2)
    u = truncate(f**2,2*m)
    result = [int(u.get((0,0,0,0),0))]
    for j in range(1,m+1):
        u = wave(u,matrix,inv,2*(m-j))
        value = u.get((0,0,0,0),QQ.zero)
        assert value.denominator == 1
        result.append(int(value))
    return P,result


def main():
    worst = 0.
    for m in (1,2,3,4,5):
        P, values = compute(m)
        expected = expected_norm(P,m)
        assert expected > 0 and values == [0]*m+[expected]
        quadrature = round_integral(P,m)
        worst = max(worst,abs(quadrature/expected-1))
        print("graph order",m,"wave iterates through first detection",values)
    _,bad = compute(3,tilted=True)
    assert bad[2] > 0
    assert worst < 1e-12
    print("Violating the angular graph order gives early detection:",bad[:3])
    print("Maximum relative difference from the independent spherical quadrature:",f"{worst:.6g}")


if __name__ == "__main__":
    main()
