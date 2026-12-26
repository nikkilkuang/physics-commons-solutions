"""Exact one-variable root isolation and a uniform shape approximation."""
from fractions import Fraction as F
from functools import cache
from math import comb, factorial
from pathlib import Path

from flint import fmpz_mat, fmpz_mpoly_ctx


DATA = Path(__file__).with_name("ring_contact_curve.txt")
RING = fmpz_mpoly_ctx.get(("x","y"))
x,y = RING.gens()
DEN = 10**12
APPROXIMATION = 65808660359+755544592*x+27119307*x**2+1401094*x**3+107968*x**4


def coefficients():
    return [tuple(map(int,line.split())) for line in DATA.read_text().splitlines()
            if line and not line.startswith("#")]


def normalized_curve(data):
    # x=1-d^(-2), y=(w-2d)/(dx). The polynomial is d^(-68) Q / x^29,
    # up to a positive integer content.
    lifted = RING.constant(0)
    for i,j,a in data:
        assert (i+j)%2 == 0 and i+j <= 68
        lifted += a*(1-x)**((68-i-j)//2)*(2+x*y)**j
    p,rem = divmod(lifted,x**29)
    assert not rem
    p //= p.content()
    assert tuple(p.degrees()) == (19,42) and len(p) == 555
    return p


@cache
def bernstein_matrix(n):
    # Scaling the degree-n coefficient transform by n! makes it integral.
    return fmpz_mat([[comb(k,i)*factorial(i)*factorial(n-i) if i<=k else 0
                      for i in range(n+1)] for k in range(n+1)])


def sign_certificate(poly, sign):
    m,n = map(int,poly.degrees())
    a = fmpz_mat(m+1,n+1)
    for (i,j),coefficient in poly.terms():
        a[int(i),int(j)] = coefficient
    net = bernstein_matrix(m)*a*bernstein_matrix(n).transpose()
    assert all(sign*v > 0 for v in net)
    return (m+1)*(n+1)


def check_uniform_strip(p):
    # The second argument is v in [0,1], parameterizing the whole strip.
    pscaled = RING.from_dict({(i,j):a*DEN**(42-int(j)) for (i,j),a in p.terms()})
    strip = pscaled.compose(x,APPROXIMATION-1000+2000*y)
    strip //= strip.content()
    c0, c1 = RING.constant(0), RING.constant(1)
    lower = sign_certificate(strip.compose(x,c0),1)
    upper = sign_certificate(strip.compose(x,c1),-1)
    fx, fv = strip.derivative(0),strip.derivative(1)
    vertical = sign_certificate(fv,-1)
    first = [sign_certificate(fx+m*fv,sign) for m,sign in ((-50,1),(50,-1))]
    fxx,fxv,fvv = fx.derivative(0),fx.derivative(1),fv.derivative(1)
    second = []
    for a,b in ((-50,-50),(-50,50),(50,50)):
        base = fxx+(a+b)*fxv+a*b*fvv
        second.extend([sign_certificate(base-5000*fv,1),sign_certificate(base+5000*fv,-1)])
    assert (lower,upper,vertical) == (186,186,7644)
    assert first == [7955]*2 and second == [7912]*6
    # y=APPROXIMATION/DEN+2e-9*(v-1/2). Bound its first two derivatives.
    for order,err,lo,hi in [(1,F(1,10**7),F(".0007"),F(".0009")),
                             (2,F(1,10**5),F(".00004"),F(".00008"))]:
        deriv = APPROXIMATION.derivative(0)
        if order == 2:
            deriv = deriv.derivative(0)
        assert all(v>0 for _,v in deriv.terms())
        assert F(int(deriv(0,0)),DEN)-err > lo
        assert F(int(deriv(1,0)),DEN)+err < hi
    assert F(int(APPROXIMATION(0,0))-1000,DEN) > F(".065")
    assert F(int(APPROXIMATION(1,0))+1000,DEN) < F(".067")
    b, bp, bpp = F(".067"), F(".0009"), F(".00008")
    dmax = 4+4*b+b*b
    dp = 4*bp+b*b+2*b*bp
    dpp = (4+2*b)*bpp+4*b*bp+2*bp**2
    assert F(".065")**2 > F(".031")**2*dmax
    assert bp/2+b*dp/16 < F(".0005")
    assert bpp/2+bp*dp/8+b*dpp/16+3*b*dp**2/128 < F(".00005")
    assert F(".031") > max(2*F(".0005"),4*(F(".0005")+F(".00005")))
    print("Compact polynomial degrees (19,42); 555 terms.")
    print("Strict Bernstein signs:",lower,upper,vertical,*first,*second)
    print("Uniform quartic error < 1e-9 in y. First derivative in (.0007,.0009); second in (.00004,.00008).")


def sign_at(integer_coeffs, at):
    # num^(i)*den^(n-i) evaluates an ordinary power polynomial homogeneously.
    n = len(integer_coeffs)-1
    a,b = at.numerator,at.denominator
    value = sum(v*a**i*b**(n-i) for i,v in enumerate(integer_coeffs))
    return (value>0)-(value<0)


def root_bracket(coeffs,lo,hi):
    s = sign_at(coeffs,lo)
    assert s and s*sign_at(coeffs,hi) == -1
    for _ in range(240):
        mid=(lo+hi)/2
        test = sign_at(coeffs,mid)
        assert test
        if test == s:
            lo=mid
        else:
            hi=mid
    return lo,hi


def check_endpoint_and_seed(p,data):
    # At x=0 use the continuous root selected by the strict strip signs.
    edge = p.compose(RING.constant(0),y)
    assert edge.degrees()[1] == 29
    coeffs = [int(edge.to_dict().get((0,i),0)) for i in range(30)]
    assert all((v>0)==(i<2) and v for i,v in enumerate(coeffs))
    lo,hi = root_bracket(coeffs,F(".065"),F(".067"))
    amin,amax = F(".09014848354886890649"),F(".09014848354886890650")
    assert 2*lo**2/(1+lo)>amin**2 and 2*hi**2/(1+hi)<amax**2
    # Specialize w=r+1/r and multiply by r^42. No radical is evaluated.
    rho_coeffs=[0]*85
    for i,j,v in data:
        for k in range(j+1):
            rho_coeffs[42-j+2*k] += v*(2**i)*comb(j,k)
    rlo,rhi = root_bracket(rho_coeffs,F(".25"),F(".265"))
    shape=lambda r: r*(2-r)/(1-2*r)
    tlo=F(".945850540797048463206139246797884698619391229235994424790573")
    thi=F(".945850540797048463206139246797884698619391229235994424790575")
    assert tlo<shape(rlo)<shape(rhi)<thi
    print("d near 1: sqrt(d-1) coefficient in (.09014848354886890649,.09014848354886890650).")
    print("d=2: .945850540797048463206139246797884698619391229235994424790573 < t_* < .945850540797048463206139246797884698619391229235994424790575.")


if __name__ == "__main__":
    data = coefficients()
    p = normalized_curve(data)
    check_uniform_strip(p)
    check_endpoint_and_seed(p,data)
