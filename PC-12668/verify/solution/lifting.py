"""Exact contractions and moduli projection on the Kunduri-Lucietti throat."""
import sympy as sp


def compute():
    p, k = sp.symbols('p k', positive=True)
    # Work at r=1 in arclength on the orbit interval.
    slope2 = 4 * (p-1/k) * (k-p) / p**2
    log_a = 1/p
    log_b = (1/(p-1/k) - 1/p)/2
    log_c = (1/(p-k) - 1/p)/2

    def radial(f):
        return sp.factor(-slope2*(sp.diff(f,p) + f**2) - sp.diff(slope2,p)*f/2)

    def cross(f, g):
        return sp.factor(-slope2*f*g)

    sa, sb, sc = map(radial, (log_a, log_b, log_c))
    aa = sp.factor(-4/p**2 + cross(log_a, log_a))
    ab, ac, bc = (cross(log_a, log_b), cross(log_a, log_c), cross(log_b, log_c))
    ric = list(map(sp.factor, (2*sa+sb+sc, sa+aa+ab+ac, sb+2*ab+bc, sc+2*ac+bc)))
    assert ric == [2/p**4, -4/p**4, 2/p**4, 2/p**4]
    ric_s, ric_a, ric_b, ric_c = ric
    scalar = ric_s + 2*ric_a + ric_b + ric_c
    riem2 = 4*(2*sa**2+sb**2+sc**2+aa**2+2*ab**2+2*ac**2+bc**2)
    field2 = -6/p**4
    invariants = [scalar**2, ric_s**2+2*ric_a**2+ric_b**2+ric_c**2, riem2,
                  scalar*field2, ric_a*field2, 2*aa*field2, field2**2, field2**2/2]

    def average(expr):
        primitive = sp.integrate(sp.cancel(p**2 * expr).expand(), p)
        return sp.factor((primitive.subs(p,k)-primitive.subs(p,1/k))/(k-1/k))

    assert average(p**-4) == 1  # angular mean of p^-2, the charge integral
    s, z, X = sp.symbols('s z X')
    c = sp.symbols('c1:9')
    weights = (2,2,2,4,4,4,8,8)
    moments = [average(item) for item in invariants]
    W = 12*s*average(1) + z*sum(ci*w*v for ci,w,v in zip(c, weights, moments))
    c0 = (c[0]+11*c[1]+31*c[2])/2 + 3*c[3] + 6*(c[4]+c[5]) + 9*(2*c[6]+c[7])
    J = c0 + 7*c[2] - 3*c[5]
    # Verify the representative (11) and the Gauss-Bonnet example invariant by invariant.
    gb = moments[2]-4*moments[1]+moments[0]
    rep = 2*c[2]*gb+4*c[5]*moments[5]+sp.Rational(4,9)*(c0+6*c[2]-6*c[5])*moments[6]
    assert sp.cancel(rep-sum(ci*w*v for ci,w,v in zip(c,weights,moments))) == 0
    check_gb = dict(zip(c,[1,-4,1,0,0,0,0,0]))
    assert c0.subs(check_gb) == -6 and J.subs(check_gb) == 1
    lift = 8*(s+4*z*c0)*X + sp.Rational(64,5)*z*J*X**2
    shape = (k-1/k)**2/2
    assert sp.cancel(W-W.subs(k,1)-lift.subs(X, shape)) == 0
    return moments, lift, X


if __name__ == '__main__':
    moments, lift, X = compute()
    print('Averages of p^2 times the eight invariants in R-F^2 conventions:')
    for j, v in enumerate(moments, 1):
        print(j, sp.expand(v))
    print('Coefficients of W(X)-W(0):')
    for degree in (1, 2):
        print(degree, sp.factor(lift.expand().coeff(X, degree)))
