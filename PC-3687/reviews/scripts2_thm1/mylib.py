"""Independent evaluator for the functions in Theorem 1, written from the definitions in the text.
   N_A = 2F1(-s,-t;1-w;1/4)/Gamma(1-w),  N_B = (3/4) 2F1(1-s,1-t;2-w;1/4)/Gamma(2-w),
   N_I = [(s+1/2)(t+1/2)+1] N_A + N_B.
   Everything here is done by the plain power series in 1/4 with 1/Gamma(c+n) (entire in all parameters),
   in Arb ball arithmetic (no use of any library 2F1), and jets in s (derivatives) by power series arithmetic.
"""
import flint
from flint import acb, arb, acb_series, ctx
from fractions import Fraction

def setprec(p):
    ctx.prec = p

Q = acb(1)/4

def _reg2F1(a, b, c, z=None):
    """sum_n (a)_n (b)_n / (n! Gamma(c+n)) z^n, tail bounded crudely by stopping when terms are tiny"""
    z = Q if z is None else z
    # start
    tot = acb(0)
    p = acb(1)
    n = 0
    small = 0
    # rgamma computed directly for every n while c+n may be near a pole of Gamma, then by recursion
    r = None
    while True:
        cn = c + n
        re = float(cn.real.mid())
        if r is None or re < 2.0:
            r_n = cn.rgamma()
        else:
            r_n = r / (cn - 1)
        term = p * r_n
        tot += term
        r = r_n
        p = p * (a + n) * (b + n) / (n + 1) * z
        n += 1
        t = abs(term)
        if n > 20 and re > 3 and (t.upper() <= abs(tot).upper() * arb(2)**(-ctx.prec - 10)):
            small += 1
            if small > 3:
                break
        else:
            small = 0
        if n > 5000:
            raise RuntimeError("no conv")
    return tot

def NA(s, t):
    s = acb(s); t = acb(t)
    return _reg2F1(-s, -t, 1 - s - t)

def NB(s, t):
    s = acb(s); t = acb(t)
    return acb(3)/4 * _reg2F1(1 - s, 1 - t, 2 - s - t)

def NI(s, t):
    s = acb(s); t = acb(t)
    h = acb(1)/2
    return ((s + h)*(t + h) + 1) * NA(s, t) + NB(s, t)

# library version (Arb's own 2F1) as a cross check
def NI_lib(s, t):
    s = acb(s); t = acb(t); h = acb(1)/2
    na = Q.hypgeom_2f1(-s, -t, 1 - s - t, regularized=True)
    nb = acb(3)/4 * Q.hypgeom_2f1(1 - s, 1 - t, 2 - s - t, regularized=True)
    return ((s + h)*(t + h) + 1) * na + nb

def norm_factor(s, t):
    """pi/Gamma(w): used only to normalise for large Re w"""
    w = acb(s) + acb(t)
    return acb.pi() * w.rgamma()

def c(z):
    return complex(z)
