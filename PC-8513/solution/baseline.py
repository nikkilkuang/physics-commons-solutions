"""Isolate the K4,4 roots with both Arb and rational complex-disk certificates."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from flint import ctx, fmpz_poly
from graphs import X, biclique, biclique_polynomial, complete, graph, polynomial, partition_polynomial


def multiply(u, v):
    a, b = u
    c, d = v
    return (a*c-b*d, a*d+b*c)


def taylor(coeffs, center):
    # Coefficients of P(center + w), by Horner over Q[i][w].
    result = []
    for a in reversed(coeffs):
        shifted = [multiply(u, center) for u in result] + [(F(0), F(0))]
        for i, (x, y) in enumerate(result):
            u, v = shifted[i + 1]
            shifted[i + 1] = (u+x, v+y)
        shifted[0] = (shifted[0][0] + a, shifted[0][1])
        result = shifted
    return result


def rational_disks():
    coeffs = [675, -1255, 981, -419, 105, -15, 1]
    # Each disk of radius 10^-12, and its conjugate, contains exactly one root.
    centers = [
        (F("2.143097445672759"), F("0.157276280125347")),
        (F("2.554413401616924"), F("1.361229586960001")),
        (F("2.802489152710318"), F("3.097443804552857")),
    ]
    radius = F(1, 10**12)
    all_centers = centers + [(a,-b) for a,b in centers]
    for (a,b),(c,d) in combinations(all_centers, 2):
        assert (a-c)**2 + (b-d)**2 > (2*radius)**2
    ranges = [
        [("2.1488607423","2.1488607424"), ("1.1538663694","1.1538663695")],
        [("2.8944729770","2.8944729771"), ("2.0661914266","2.0661914267")],
        [("4.1770927178","4.1770927179"), ("3.5837306355","3.5837306356")],
    ]
    for center, bounds in zip(centers, ranges, strict=True):
        t = taylor(coeffs, center)
        lower = max(map(abs,t[1])) * radius
        upper = sum((abs(x)+abs(y)) * radius**k
                    for k, (x,y) in enumerate(t) if k != 1)
        assert lower > upper
        a,b = center
        for c, (lo,hi) in enumerate(bounds):
            center_sq = (a-c)**2 + b*b
            assert (F(lo)+radius)**2 < center_sq < (F(hi)-radius)**2
        print("rational disk", str(a), str(b), "radius",str(radius),"distance intervals",bounds)


def validate():
    for n in range(1, 9):
        clique = fmpz_poly([1])
        for i in range(n):
            clique *= X - i
        assert polynomial(complete(n)) == clique
        path = graph(n, ((i-1,i) for i in range(1,n)))
        assert polynomial(path) == X * (X-1)**(n-1)
        if n >= 3:
            cycle = graph(n, ((i,(i+1)%n) for i in range(n)))
            assert polynomial(cycle) == (X-1)**n + (-1)**n*(X-1)
    for m,n in [(1,4),(2,3),(2,4),(3,3),(3,4),(4,4)]:
        g = biclique(m,n)
        assert polynomial(g) == biclique_polynomial(m,n) == partition_polynomial(g)
    p = polynomial(biclique(4,4))
    assert p == fmpz_poly([0,-675,1930,-2236,1400,-524,120,-16,1])
    assert p == X * (X-1) * fmpz_poly([675,-1255,981,-419,105,-15,1])
    ctx.prec = 160
    roots = p.complex_roots()
    assert sum(m for _,m in roots) == 8
    for z,m in roots:
        if z.imag >= 0:
            print("Arb",z,"multiplicity",m,"distances",abs(z),abs(z-1))
    rational_disks()
    print("baseline checks passed")


if __name__ == "__main__":
    validate()
