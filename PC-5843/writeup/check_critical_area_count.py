"""Independent exact controls for the critical-peak prime exclusion and count."""

from fractions import Fraction
from math import gcd, isqrt

import sympy as sp
from mpmath import mp

from check_critical_peak_area_torus import enumerate_by_box
from check_peak_area_bound import direct_geometry
from check_rotation_electric_inverse import published_horizon


def odd_part(value):
    return value // (value & -value)


def distinguished_part(value):
    factors = sp.factorint(value)
    product = 1
    for prime, exponent in factors.items():
        if prime % 8 in (1, 3):
            product *= int(prime) ** int(exponent)
    return product


def original_measurements(a, b):
    """Use the normalized cubic and electric equation before the factored area."""
    q = Fraction(a, b)
    root = (q * q - 1) / 4
    if root <= 0 or root == 2:
        return None
    ordinate = q * (root - 2) / 2
    sigma = (root**3 - 3 * root - 2 + 2 * ordinate) / root
    if not 0 < sigma < root * root:
        return None
    lower = root - sigma / root
    assert 4 * (3 + root + lower) - (3 - root * lower) ** 2 == 27
    return 1 / sigma


def check_congruences():
    for prime in sp.primerange(3, 1200):
        squares = {j * j % prime for j in range(1, (prime + 1) // 2)}
        assert ((-2) % prime in squares) == (prime % 8 in (1, 3))
    maximum = 0
    for b in range(1, 41):
        for a in range(-220, 221):
            k = a - b
            if gcd(a, b) != 1 or not k:
                continue
            quadratic = k * k + 8 * b * b
            raw_den = abs((k - 2 * b) * (k + 2 * b) * (k + 4 * b)) * quadratic
            if not raw_den:
                continue
            raw_num = 16 * abs(k) * b**4
            common = gcd(raw_den, raw_num)
            maximum = max(maximum, common)
            assert 128 % common == 0
            den = raw_den // common
            assert odd_part(quadratic) > 1 and den % odd_part(quadratic) == 0
            distance = min(abs(a - 3 * b), abs(a + b), abs(a + 3 * b))
            assert 16 * den >= 3 * distance * b**4
    assert maximum == 128
    print("Signed-square criterion passed for odd primes below 1200. "
          "Raw fraction checks reached the sharp common divisor 128.")


def small_parts():
    retained = {}
    for allowed in (1, 3, 9, 11):
        covers = set()
        for b in range(1, isqrt(allowed) + 1):
            for k in range(-isqrt(8 * allowed), isqrt(8 * allowed) + 1):
                if not k or gcd(k, b) != 1:
                    continue
                if allowed % odd_part(k * k + 8 * b * b):
                    continue
                area = original_measurements(k + b, b)
                if area is not None:
                    covers.add(area)
        retained[allowed] = sorted(covers)
    assert retained == {1: [], 3: [], 9: [Fraction(1, 135)], 11: [Fraction(3, 88)]}
    assert distinguished_part(135) == 27
    assert distinguished_part(88) == 11
    print("Primitive cubic reconstruction for parts 1, 3, 9, 11:", retained)


def single_odd_prime():
    # Independently filter the unparametrized cubic evaluations by the final
    # reduced denominator, without using any of the proof's parity branches.
    found = set()
    for b in range(1, 29):
        for a in range(-180, 181):
            if gcd(a, b) != 1:
                continue
            area = original_measurements(a, b)
            if area and len(sp.factorint(odd_part(area.denominator))) <= 1:
                found.add((a, b, area))
    assert found == {(-5, 1, Fraction(3, 88)), (-9, 1, Fraction(5, 1944))}
    assert sp.factorint(684) == {2: 2, 3: 2, 19: 1}
    for q, expected in [(-9, (Fraction(-842, 369), 504)),
                        (-5, (Fraction(-1523, 242), 440))]:
        S = Fraction(q*q-1, 4)
        L = Fraction(-4*(q-5), (q-1)**2)
        M = 3 + S + L
        p = L*S
        direction = (S+2*M*p/(3-p))/(S-L)
        weight = (direction.denominator*S-direction.numerator*(S-L))/(2*M)
        assert (direction, weight) == expected
    # The second example also goes through the published primitive-angle metric,
    # independently of the arithmetic rotation and cover-area parameterization.
    with mp.workdps(95):
        a, b = mp.mpf(500)/589, mp.mpf(486)/589
        peak, volume, charges = direct_geometry(a, b, [mp.mpf(1)]*3)
        _, _, drift = published_horizon(a, b, charges, mp.mpf("0.237"))
        error = max(abs(peak-27), abs(volume/mp.sqrt(peak)-mp.mpf(5)/1944),
                    abs(drift[0]/drift[1]+mp.mpf(842)/369), abs((369*a+842*b)/2-504))
        assert error < mp.mpf("1e-85")
    print("Single odd prime in the denominator: exact cover values 3/88 and "
          "5/1944; primitive monomials have weights 440 and 504.")


def symbolic_branch():
    q, t = sp.symbols("q t")
    root = (q*q - 1)/4
    sigma = (root**3 - 3*root - 2 + q*(root-2))/root
    lower = root - sigma/root
    assert sp.factor(lower + 4*(q-5)/(q-1)**2) == 0
    assert sp.factor(lower*root-3 + (q*q-q-8)/(q-1)) == 0
    assert sp.factor(sigma.subs(q, -3-t) -
                     t*(t+2)*(t+6)*(t*t+8*t+24)/(16*(t+4))) == 0
    assert sp.limit(1/sigma, q, -sp.oo) == 0
    assert sp.limit(1/sigma, q, -3, dir="-") == sp.oo
    print("The full negative-direction branch covers every positive real area.")


def covers_by_distance_bound(max_den):
    # From D >= 3 j b^4 / 16. Enumerate distances to poles, independently
    # of the bound on the quadratic used by enumerate_by_box.
    areas = set()
    b = 1
    while 3*b**4 <= 16*max_den:
        max_distance = 16*max_den // (3*b**4)
        for pole in (-3*b, -b, 3*b):
            for offset in range(1, max_distance+1):
                for a in (pole-offset, pole+offset):
                    if gcd(a, b) != 1:
                        continue
                    area = original_measurements(a, b)
                    if area is not None and area.denominator <= max_den:
                        areas.add(area)
        b += 1
    return areas


def count_physical(max_den, cutoff):
    covers = covers_by_distance_bound(max_den)
    box = {row[2] for row in enumerate_by_box(max_den)}
    assert covers == box
    by_degree = set()
    by_divisors = set()
    for area in covers:
        for degree in range(1, int(area/cutoff) + 1):
            physical = area/degree
            if physical.denominator <= max_den:
                by_degree.add(physical)
        for numerator in sp.divisors(area.numerator):
            largest = min(max_den, int(numerator/cutoff))
            for den in range(area.denominator, largest+1, area.denominator):
                if gcd(numerator, den) == 1:
                    by_divisors.add(Fraction(numerator, den))
    assert by_degree == by_divisors
    assert all(distinguished_part(x.denominator) >= 11 for x in by_degree)
    assert {x for x in by_degree if x.denominator == 88} == {Fraction(1, 88), Fraction(3, 88)}
    print("Denominator bound", max_den, "and cutoff", cutoff, "give", len(covers),
          "distinct cover areas before cutoff and", len(by_degree), "physical candidates.")


if __name__ == "__main__":
    check_congruences()
    small_parts()
    single_odd_prime()
    symbolic_branch()
    count_physical(800, Fraction(1, 100))
