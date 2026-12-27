"""Finite and symbolic checks for the fractional electric charge of a magnetic cut."""
from fractions import Fraction
from math import gcd, lcm

from check_lens_flux_signature import hj, solve_chain


def inverse_pairing(a, b):
    # The last core cochain pairs with the first lens core with value 1/a,
    # hence gives holonomy of one unit on the deck generator. Compute its
    # square by solving the continued-fraction plumbing equations over Q.
    diagonal = hj(a, b % a)
    rhs = [0]*len(diagonal)
    rhs[-1] = 1
    periods = solve_chain(diagonal, rhs)
    assert periods[0] == Fraction(1, a)
    return periods[-1] % 1


def verify_links():
    cases = 0
    for a in range(2, 90):
        for b in range(1, a):
            if gcd(a, b) == 1:
                value = inverse_pairing(a, b)
                assert value == Fraction(pow(b, -1, a), a)
                cases += 1
    print(cases, 'lens squares agree by plumbing and by deck holonomy.')


def residue(orders, weights):
    assert all(gcd(a, b) == 1 for a, b in zip(orders, weights))
    assert sum(Fraction(b, a) for a, b in zip(orders, weights)).denominator == 1
    delta = sum(Fraction(pow(b, -1, a), a) for a, b in zip(orders, weights)) % 1
    d = lcm(*orders)
    assert (delta*d//1) == delta*d
    assert (delta*d/gcd(d, 24)).denominator == 1
    return delta


def universal_factor():
    for modulus in range(2, 901):
        common = modulus
        for b in range(1, modulus):
            if gcd(b, modulus) == 1:
                common = gcd(common, pow(b, -1, modulus)-b)
        assert common == gcd(modulus, 24)
    # Give the finite group test in a different form. Build the residue image of
    # the inverse character on the kernel of the flat-fiber character, directly
    # in (Z/m)^2 by taking successive sums of generators and their negatives.
    for d in range(2, 55):
        visited = {(0, 0)}
        for b in range(1, d):
            if gcd(b, d) != 1:
                continue
            inverse = pow(b, -1, d)
            if (b, inverse) in visited:
                continue
            visited = {((x+t*b) % d, (y+t*inverse) % d)
                       for x,y in visited for t in range(d)}
        image = {y for x, y in visited if x == 0}
        assert image == set(range(0, d, gcd(d, 24)))
    print('Universal gcd checked for every d from 2 to 900;',
          'a separate finite-group calculation checked all residue images through d=54.')


def examples():
    q = Fraction(819, 6050)
    assert residue([2, 5, 10], [1, 1, 3]) == Fraction(2, 5)
    wanted = (9*q) % 1
    assert wanted == Fraction(1321, 6050)
    first = next(d for d in range(1, 48401) if (wanted*d/gcd(d,24)).denominator == 1)
    assert first == 48400
    weights = (27, 167, -81, -113)
    assert residue([first]*4, weights) == wanted
    assert sum(inverse_pairing(first, w) for w in weights) % 1 == wanted
    assert sum(weights) == 0
    print('The (2,5,10) residue is 2/5. For q=819/6050 the first lcm is',first,
          'and four weights',weights,'give',wanted,'with zero fiber Euler number.')


if __name__ == '__main__':
    verify_links()
    universal_factor()
    examples()
