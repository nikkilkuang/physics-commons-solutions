"""Independent evaluators (referee code) for the functions of the manuscript.
   All with python-flint balls (acb); nothing is taken from the authors' code.
   N_I  : entire numerator M_I/(Gamma(1-s)Gamma(1-t))   (series (2.1) and closed 2F1 form)
   f    : Gamma(1-s) U(1-s,7/2,1)
   N_II : entire numerator of M_II
"""
from flint import acb, arb, ctx
_p=ctx.prec; ctx.prec=8192
EPS = arb(1)/4
DEL = arb(1)/100
ctx.prec=_p

def A_(z):
    if isinstance(z, acb): return z
    if isinstance(z, complex): return acb(z.real, z.imag)
    return acb(z)

def j_series(s, t, tol_bits=None):
    """j(s,t) of (2.1), straight summation"""
    s, t = A_(s), A_(t); w = s+t
    tot = acb(0); pref = acb(1)
    k = 0; big = 0
    lim = arb(2)**(-(tol_bits or ctx.prec))
    smallrun = 0
    while True:
        term = pref*(acb(2*k+2)-w).rgamma()
        tot += term
        # ratio -> -1/8; stop when many consecutive tiny terms
        if k > abs(float(s.real.mid()))+abs(float(t.real.mid()))+abs(float(s.imag.mid()))+abs(float(t.imag.mid()))+20 and abs(term) < lim:
            smallrun += 1
            if smallrun > 5: break
        else: smallrun = 0
        pref = pref*(-(1-s+k)*(1-t+k)/2)
        k += 1
        if k > 200000: raise RuntimeError
    return tot/2

def N1_series(s, t):
    s, t = A_(s), A_(t)
    return (1-s-t).rgamma() - EPS*j_series(s, t)

def N1(s, t):
    """closed form: 1/Gamma(1-w) - eps/3 [ 2F1reg(1,1-s;2-w;-1) + 2F1reg(1,1-t;2-w;-1) ]"""
    s, t = A_(s), A_(t); w = s+t
    F = acb(-1)
    a = F.hypgeom_2f1(acb(1), 1-s, 2-w, regularized=True)
    b = F.hypgeom_2f1(acb(1), 1-t, 2-w, regularized=True)
    return (1-w).rgamma() - EPS/3*(a+b)

def M1(s, t):
    s, t = A_(s), A_(t)
    return N1(s, t)*(1-s).gamma()*(1-t).gamma()

def e_(s):
    """e(s)=f(s)/Gamma(1-s)=U(1-s,7/2,1), entire"""
    s = A_(s)
    return acb(1).hypgeom_u(1-s, acb(7)/2)

def f_(s):
    s = A_(s)
    return (1-s).gamma()*e_(s)

HALF = arb(1)/2
def N2(s, t, dele=DEL):
    s, t = A_(s), A_(t)
    fm = f_(acb(-HALF))
    return (s+HALF)*(t+HALF)*N1(s, t) + dele*(e_(s)*(1-t).rgamma()+e_(t)*(1-s).rgamma()-fm*(1-s).rgamma()*(1-t).rgamma())

def M2(s, t):
    s, t = A_(s), A_(t)
    return (s+HALF)*(t+HALF)*M1(s, t)+DEL*(f_(s)+f_(t)-f_(acb(-HALF)))

def c(z):
    """acb -> python complex"""
    return complex(float(z.real.mid()), float(z.imag.mid()))

def dds(F, s, t, h=None):
    s, t = A_(s), A_(t)
    h = h or acb(2)**(-ctx.prec//4)
    return (F(s+h, t)-F(s-h, t))/(2*h)
def ddt(F, s, t, h=None):
    s, t = A_(s), A_(t)
    h = h or acb(2)**(-ctx.prec//4)
    return (F(s, t+h)-F(s, t-h))/(2*h)

def mid(z): return acb(z.real.mid(), z.imag.mid())
