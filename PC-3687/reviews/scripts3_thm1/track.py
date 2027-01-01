"""Path following of zeros s(t) of a function given through jets(fun,s,t) (predictor-corrector with a
step size controlled by the distance |2 N_s/N_ss| to the nearest other zero)."""
import cmath, math
from flint import acb, arb, ctx
from nz import NA, NB, NI, jets, mid

class Lost(Exception): pass

def newton(fun, s, t, it=30, tol=None):
    s = acb(s); t = acb(t)
    tol = tol or arb(2)**(-ctx.prec*3//5)
    first = None
    for i in range(it):
        j = jets(fun, s, t)
        ds = j[0]/j[1]
        if first is None: first = float(abs(ds).mid())
        s = mid(s - ds)
        if abs(ds) < tol: return s, first, jets(fun, s, t)
    raise Lost(f"newton no convergence at t={complex(t)} s={complex(s)}")

def follow(path, s, fun=NI, frac=0.08, h0=1e-2, hmin=1e-24, record=None, maxsteps=20000):
    """path: function [0,1] -> acb (exact enough), piecewise smooth; returns the end value"""
    x = 0.0
    X = arb(0)
    t = path(X)
    s, _, j = newton(fun, s, t)
    h = h0
    steps = 0
    while X < 1:
        steps += 1
        if steps > maxsteps: raise Lost('too many steps')
        Xn = X + arb(h)
        if Xn > 1: Xn = arb(1)
        Xn = Xn.mid()
        tn = path(Xn)
        dt = tn - t
        sp = -j[2]/j[1]
        gap = float(abs(2*j[1]/j[3]).mid())
        move = float(abs(sp*dt).mid())
        if move > frac*gap or move > 0.2:
            h *= max(0.2, 0.7*min(frac*gap, 0.2)/move)
            if h < hmin: raise Lost(f'step too small at t={complex(t)} s={complex(s)} gap={gap}')
            continue
        # second-order predictor
        spp = -(j[5] + 2*j[4]*sp + j[3]*sp*sp)/j[1]
        pred = s + sp*dt + spp*dt*dt/2
        try:
            sn, corr, jn = newton(fun, pred, tn)
        except Lost:
            h *= 0.3; continue
        gapn = float(abs(2*jn[1]/jn[3]).mid())
        if corr > 0.05*min(gap, gapn):
            h *= 0.4
            if h < hmin: raise Lost('step too small (corr)')
            continue
        s, t, j, X = sn, mid(tn), jn, Xn
        if record is not None: record(t, s)
        h *= 1.6
    return s

def arc(center, r, a0, a1):
    c = acb(center); r = arb(r); a0 = arb(a0); a1 = arb(a1)
    return lambda x: c + acb(0, a0 + (a1 - a0)*x).exp()*r
def seg(p, q):
    p, q = acb(p), acb(q)
    return lambda x: p + (q - p)*x

def f0_real(t):
    """f_0(t) for real -1/2<t<0: the unique zero of F on (-inf,0] (F increasing there), bisection"""
    t = arb(t); tau = t + arb(1)/2
    F = lambda s: ((s + arb(1)/2)*tau + 1 + (NB(acb(s), acb(t))/NA(acb(s), acb(t))).real)
    lo = (-arb(1)/2 - (1 + 1)/tau).mid(); hi = (-arb(1)/2 - 1/tau).mid()
    # (f0+1/2) tau in (-1-3/|f0|,-1), and G<=1: so f0 in (-1/2-2/tau, -1/2-1/tau)
    assert F(lo) < 0 and F(hi) > 0
    for _ in range(60):
        m = ((lo + hi)/2).mid()
        if F(m) > 0: hi = m
        else: lo = m
    s, _, _ = newton(NI, m, t)
    return acb(s.real)
