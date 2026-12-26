"""Exact PS seed polynomials for estimates in a frame regular at the horizon."""
from functools import lru_cache
from flint import fmpz_mpoly_ctx


PARAM = fmpz_mpoly_ctx.get(("u", "t", "x", "j"))
U, T, X, J = PARAM.gens()
GRAM = fmpz_mpoly_ctx.get(("lambda", "nu", "X", "Y"))
LAM, NU, XX, YY = GRAM.gens()


def quotient(numerator, denominator):
    value, remainder = divmod(numerator, denominator)
    assert remainder.is_zero()
    return value


class Ratio:
    def __init__(self, p, q=1):
        self.p, self.q = PARAM.constant(p) if isinstance(p, int) else p, PARAM.constant(q) if isinstance(q, int) else q
        common = self.p.gcd(self.q)
        self.p, self.q = quotient(self.p, common), quotient(self.q, common)
        if self.q.leading_coefficient() < 0:
            self.p, self.q = -self.p, -self.q

    @classmethod
    def as_ratio(cls, value):
        return value if isinstance(value, cls) else cls(value)

    def __add__(self, other):
        other = self.as_ratio(other)
        return Ratio(self.p*other.q + other.p*self.q, self.q*other.q)

    __radd__ = __add__

    def __neg__(self):
        return Ratio(-self.p, self.q)

    def __sub__(self, other):
        return self+(-self.as_ratio(other))

    def __rsub__(self, other):
        return self.as_ratio(other)-self

    def __mul__(self, other):
        other = self.as_ratio(other)
        return Ratio(self.p*other.p, self.q*other.q)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = self.as_ratio(other)
        return Ratio(self.p*other.q, self.q*other.p)

    def __rtruediv__(self, other):
        return self.as_ratio(other)/self

    def __pow__(self, n):
        assert n>=0
        return Ratio(self.p**n, self.q**n)


def original_polynomials():
    l, n, x, y = GRAM.gens()
    sep, a, b = x-y, 1-x*x, -1-y
    dl, pl = 1-l+n, 1+l+n
    def G(z):
        return (1-z*z)*(1+l*z+n*z*z)
    def H(a,b):
        return 1+l*l-n*n+2*l*n*(1-a*a)*b+2*a*l*(1-n*n*b*b)+a*a*b*b*n*(1-l*l-n*n)
    def F(a,b):
        return (G(a)*(1-b*b)*(((1-n)**2-l*l)*(1+n)+b*l*(1-l*l+2*n-3*n*n))
                +G(b)*(2*l*l+a*l*((1-n)**2+l*l)+a*a*((1-n)**2-l*l)*(1+n)
                +a**3*l*(1-l*l-3*n*n+2*n**3)-a**4*(1-n)*n*(-1+l*l+n*n)))
    h,hb=H(x,y),H(y,x)
    c1=1+l-n+x*x*y*n*(1-l-n)+2*n*x*(1-y)
    sj=1+l*l-n*n+2*(x+y)*l*n-x*y*n*(1-l*l-n*n)
    factor=2*l*l*dl*pl*(1-n)**2
    q1=quotient(-dl*h*F(x,y)-2*l*l*pl*(1-n)**2*sep**2*(1+y)**2*c1**2, hb*b)
    q2=quotient(dl*(h*F(y,x)-factor*sep**2*a**2*y*y*n), hb*a)
    q12=quotient(-dl*h*l*a*(1-y*y)*sep*sj-factor*sep**2*(1+y)*c1*a*y,hb*a*b)
    det=q1*q2-a*b*n*q12**2
    sn1=q2*c1+a*n*q12*dl*y
    sn2=-b*q12*c1-q1*dl*y
    return h,q1,q2,q12,det,sn1,sn2


def transform(poly):
    """Substitute the shape parameters and y=-1-((1-u)/u)j."""
    deg=int(poly.degrees()[3])
    homogenized=fmpz_mpoly_ctx.get(("l","n","x","yn","yd"))
    table={tuple(map(int,e))+(deg-int(e[3]),):c for e,c in poly.terms()}
    value=homogenized.from_dict(table).compose(U*(1+T), U**2*T, X, -U-(1-U)*J, U)
    return Ratio(value,U**deg)


@lru_cache(maxsize=1)
def rational_data():
    # Square-root factors depend on shape alone. The returned functions give
    # F12/sqrt(nu), W1/sqrt(delta), W2/sqrt(delta*nu), and the same Y factors.
    h,q1,q2,q12,det,sn1,sn2=map(transform,original_polynomials())
    u,t,x,j=(Ratio(v) for v in PARAM.gens())
    c=(1-u)/u
    y=-1-c*j
    sep=x-y
    lam,nu=u*(1+t),u**2*t
    dl,pl=1-lam+nu,1+lam+nu
    c0=2/(u**2*(1-nu)**2)
    pref=c0/(dl*h)
    w1=lam*u*(1-nu)**2*sn1/det
    w2=lam*u*(1-nu)**2*sn2/det
    # Divisibility removes the co-rotating radial lapse zero exactly.
    y1=(sep**2*w1-u/(2*pl))/(1-j)
    y2=(sep**2*w2-(1+u**2)/(2*pl*u*(1+t)))/(1-j)
    for z in (y1,y2):
        assert not z.q.subs({"j":1}).is_zero()
    s0=(1+u*x)*(1+u*t*x)
    s1=(2+c*j)*(1-u)*(1+u*t*y)
    lb=(1-nu)**2*dl**2*h**2*s0*s1/det
    from verify_ring_frame import metric_polynomial
    separated = PARAM.from_dict({tuple(map(int,e)):int(v) for e,v in metric_polynomial().terms()})
    phase = Ratio(separated)/(lam**2*c*(2+c*j)*s0*(1+u*t*y)*c0*h)
    return dict(phase=phase, f1=pref*c*q1, f2=pref*q2, f12=pref*c*q12,
                a=c0*h/s0, b=4*c*c0*h/s1,
                w1=w1, w2=w2, y1=y1, y2=y2, lapse=lb)


if __name__ == "__main__":
    for key,val in rational_data().items():
        print(key, tuple(val.p.degrees()), tuple(val.q.degrees()), len(val.p),len(val.q))
