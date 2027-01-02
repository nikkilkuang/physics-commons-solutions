"""Strict disk containment by Schur's recursion over the integers; Arb fallback."""
from math import comb, gcd
from flint import arb, ctx, fmpz_poly
from graphs import X, biclique_polynomial

BENCHMARK = biclique_polynomial(4,4)
SEXTIC = BENCHMARK // (X * (X-1))
RADII = [(25,6),(25,7)]


def inside(p, center, numerator, denominator):
    """True exactly when all roots satisfy |z-center| < numerator/denominator."""
    a = [int(v) for v in p.coeffs()]
    n = len(a) - 1
    if n < 0:
        raise ValueError("zero polynomial")
    if center:
        a = [sum(a[j] * comb(j,k) * center**(j-k) for j in range(k,n+1))
             for k in range(n+1)]
    a = [v * numerator**k * denominator**(n-k) for k,v in enumerate(a)]
    while len(a) > 1:
        constant, leading = a[0], a[-1]
        if abs(constant) >= abs(leading):
            return False
        a = [leading*u-constant*v for u,v in zip(a[1:],reversed(a[:-1]))]
        divisor = gcd(*a)
        a = [v // divisor for v in a]
    return True


def compare(p):
    """Both centers. Equality of benchmark factors removed exactly. Returns labels."""
    ctx.prec = 112
    if p.is_zero():
        raise ValueError("zero polynomial")
    shared = False
    while p.degree() >= SEXTIC.degree() and (p % SEXTIC).is_zero():
        p = p // SEXTIC
        shared = True
    labels = ["equal" if shared else "below"] * 2
    for c,(num,den) in enumerate(RADII):
        if inside(p,c,num,den):
            continue
        for precision in (112,224,448,896):
            ctx.prec = precision
            z_star, = [z for z,m in SEXTIC.complex_roots() if z.imag > 3]
            benchmark_dist = abs(z_star-c)
            distances = [abs(z-c) for z,m in p.complex_roots()]
            if all(d < benchmark_dist for d in distances):
                break
            if any(d > benchmark_dist for d in distances):
                labels[c] = "above"
                break
        else:
            raise ArithmeticError("comparison unresolved")
    return labels


if __name__ == "__main__":
    from fractions import Fraction
    tests = {(0,1): [1,1], (1,2): [2,1], (1,3): [4,3]}
    for (c,r), scaled in tests.items():
        for lo,hi in [(c-r,c+r),(c,c+r+1),(c,c+r-1)]:
            p = (X-lo)*(X-hi)
            assert inside(p,c,r,1) == (abs(lo-c)<r and abs(hi-c)<r)
    assert inside((X-2)**2+9,0,4,1)
    assert not inside((X-2)**2+9,1,3,1)
    assert compare(BENCHMARK) == ["equal","equal"]
    assert compare(X-9) == ["above","above"]
    print("Schur comparison tests passed")
