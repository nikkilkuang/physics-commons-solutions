# Independent evaluators, written from the definitions in solution.md (Sec. 0, 3).
# No import from the author's code.
import mpmath as mp
from flint import acb, arb, ctx

def A(z):
    """python/mpmath complex -> acb"""
    if isinstance(z, acb): return z
    if isinstance(z, (mp.mpf, mp.mpc)):
        z = mp.mpc(z)
        return acb(arb(mp.nstr(z.real, mp.mp.dps+5)), arb(mp.nstr(z.imag, mp.mp.dps+5)))
    z = complex(z)
    return acb(z.real, z.imag)

def C(z):
    return complex(z)

HALF = acb(1)/2
def beta(s):
    s = A(s)
    return ((1-s/2).digamma() - (HALF-s/2).digamma())/2

def rg(x):            # 1/Gamma(1-x), entire
    return (1-A(x)).rgamma()

def Uf(s):            # f(s)/Gamma(1-s) = U(1-s,7/2,1), entire
    s = A(s)
    return acb(1).hypgeom_u(1-s, acb(7)/2)

def f(s):
    s = A(s)
    return (1-s).gamma()*Uf(s)

_cache = {}
def fmh():
    p = ctx.prec
    if p not in _cache: _cache[p] = f(-HALF)
    return _cache[p]

def V(s,t):
    s=A(s); t=A(t)
    return (1-s).gamma()*(1-t).gamma()*(1-s-t).rgamma()

def M2(s,t):
    s=A(s); t=A(t)
    return (s+HALF)*(t+HALF)*(V(s,t)+(beta(s)+beta(t))/4) + (f(s)+f(t)-fmh())/100

def N2(s,t):
    """entire numerator M_II/(Gamma(1-s)Gamma(1-t)); s,t not integers"""
    s=A(s); t=A(t)
    gs, gt = rg(s), rg(t)
    return (s+HALF)*(t+HALF)*((1-s-t).rgamma() + gs*gt*(beta(s)+beta(t))/4) + (Uf(s)*gt+Uf(t)*gs-fmh()*gs*gt)/100

def cdiff(F, z, h=1e-6):
    return (F(z+h)-F(z-h))/(2*h)
