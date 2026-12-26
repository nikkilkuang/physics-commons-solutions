"""An integer elimination certificate for every synchronized Pomeransky–Sen'kov contact."""
from math import isqrt
from pathlib import Path

from flint import fmpz_mpoly_ctx, fmpz_poly, nmod_poly


HERE = Path(__file__).resolve().parent
RING = fmpz_mpoly_ctx.get(("d", "r", "c", "Y"))
d, r, c, Y = RING.gens()


def quotient(numerator, denominator):
    result, remainder = divmod(numerator, denominator)
    assert not remainder
    return result


def undivided_levels():
    # Y=lambda*z, r=sqrt(nu), lambda^2=A/B. Multiply all angular
    # numerators and their common denominator by B^3*(lambda^2)^2.
    nu = r*r
    E = 1-nu
    h = 1-d*r
    A = r*E**2
    B = (d-r)*h
    alpha = nu*(A-B*Y**2)*(
        -A*(B*(1+nu*E)+A) + A*B*Y*(2-3*nu) - B*(B-A)*Y**2)
    beta = (A**2*(B+A+B*Y*(1+E**2))
            - nu*A*B*Y**2*(2*A+B*nu*E)
            - nu**2*A*B**2*Y**3*(3-2*nu)
            - nu**2*B**2*Y**4*(B-A+B*nu*E))
    gamma = r*A*(A-B*Y**2)*(A-B*(1-nu**2)*Y-B*nu*Y**2)
    denominator = B*E**2*(A-B*Y**2)*(A*(1+Y)+B*nu*Y**2)
    return (beta-2*d*gamma-d**2*alpha-c*denominator,
            alpha+2*d*gamma-d**2*beta+c*denominator)


def normalized_discriminants():
    first_level, second_level = undivided_levels()
    angular = quotient(first_level, r*(d*r-1))
    radial = quotient(second_level, ((1-d*r)*Y+1-r*r)*r*(d-r))
    assert angular.degrees()[3] == 4 and radial.degrees()[3] == 3
    first = quotient(angular.discriminant("Y"),
                     r*(d*r-1)**2*(d-r)**8*(r*r-1)**12)
    second = quotient(radial.discriminant("Y"),
                      r*(d-r)**2*(d*r-1)**4*(r*r-1)**6)
    assert first.degrees()[2] == 6 and second.degrees()[2] == 4
    return first, second


def contact_polynomials():
    angular, radial = normalized_discriminants()
    resultant = angular.resultant(radial, "c")
    exterior_factors = (r**15*(r*r-1)**104*(d*d-1)**6*((d-r)*(1-d*r))**10
                        *(d*(r*r+1)-2*r)**3*(r**4+1-d*(r**3+r))**6)
    reciprocal = quotient(resultant, exterior_factors)
    reciprocal = quotient(reciprocal, reciprocal.content())
    assert tuple(reciprocal.degrees()) == (51,84,0,0)
    coefficients = [{} for _ in range(85)]
    for (i,j,_,_), value in reciprocal.terms():
        coefficients[j][(i,0,0,0)] = value
    coefficients = [RING.from_dict(row) for row in coefficients]
    assert coefficients == coefficients[::-1]
    # In the following polynomial r occupies the w slot, w=r_phys+1/r_phys.
    last, current = RING.constant(2), r
    curve = coefficients[42]+coefficients[43]*current
    for j in range(2,43):
        last, current = current, r*current-last
        curve += coefficients[42+j]*current

    if curve(2,4,0,0) < 0:
        curve = -curve
        reciprocal = -reciprocal
    assert tuple(curve.degrees()) == (51,42,0,0) and len(curve) == 867
    archived = {}
    for line in (HERE/"ring_contact_curve.txt").read_text().splitlines():
        if line and not line.startswith("#"):
            i,j,v = map(int,line.split())
            assert (i,j,0,0) not in archived
            archived[i,j,0,0] = v
    assert RING.from_dict(archived) == curve
    rows = [[0]*52 for _ in range(43)]
    for (i,j,_,_),value in archived.items():
        rows[j][i] = value
    common = fmpz_poly()
    for row in rows:
        common = common.gcd(fmpz_poly(row))
    assert common == 1
    print("Level degrees 4 and 3, critical-value degrees 6 and 4.")
    print("Exact resultant quotient has degrees (51,84); reciprocal reduction gives (51,42) and 867 coefficients.")
    return curve, reciprocal


def check_signs(curve):
    shifted = curve.compose(d+1,2*(d+1)+r,c,Y)
    counts = [0,0]
    for (_,j,_,_),value in shifted.terms():
        assert (value > 0) == (j < 2)
        counts[j >= 2] += 1
    assert {int(k[1]) for k,_ in shifted.terms()} == set(range(43))
    assert sum(counts) == 1629
    print("Descartes coefficient counts on d=1+h, w=2d+v:", *counts,
          "(positive on v degrees 0,1; negative on degrees 2 through 42).")


def check_modular_degree(poly, variable):
    # For n=84, prime divisors 2,3,7 give the three proper-subfield tests.
    prime = 1811
    assert all(prime%k for k in range(2,isqrt(prime)+1))
    coeffs = [0]*85
    for monomial,value in poly.terms():
        coeffs[int(monomial[variable])] = int(value)
    modulus = nmod_poly(coeffs, prime)
    assert modulus.degree() == 84
    x = nmod_poly([0,1],prime)
    frobenius = x
    for i in range(1,85):
        frobenius = frobenius.pow_mod(prime,modulus)
        if i in (12,28,42):
            assert (frobenius-x).gcd(modulus).degree() == 0
    assert frobenius == x


def check_ratio_two(reciprocal):
    rho_poly = reciprocal.compose(RING.constant(2),r,c,Y)
    rho_poly = quotient(rho_poly,rho_poly.content())
    t_poly = rho_poly.resultant(r**2-2*(1+c)*r+c, "r")
    t_poly = quotient(t_poly,t_poly.content())
    assert t_poly.degrees()[2] == 84
    check_modular_degree(rho_poly,1)
    check_modular_degree(t_poly,2)
    print("At ratio 2 both sqrt(nu) and t have degree 84 over Q; modular irreducibility at 1811.")


if __name__ == "__main__":
    curve, reciprocal = contact_polynomials()
    check_signs(curve)
    check_ratio_two(reciprocal)
