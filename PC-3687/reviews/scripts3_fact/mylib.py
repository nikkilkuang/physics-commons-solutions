"""Independent evaluation of N_I and N_II (written for the review; the author's code is not imported).
All sums are written out here; python-flint is only used for complex ball arithmetic, Gamma and digamma.

N_A(s,t)  = sum_n (-s)_n (-t)_n / (n! 4^n) / Gamma(1-w+n)
N_B(s,t)  = 3/4 sum_n (1-s)_n (1-t)_n / (n! 4^n) / Gamma(2-w+n)
N_I       = [(s+1/2)(t+1/2)+1] N_A + N_B
N_II      = (s+1/2)(t+1/2)[ rg(w) + b(s) rg(t)/4 + rg(s) b(t)/4 ] + [phi(s) rg(t) + rg(s) phi(t) - f(-1/2) rg(s) rg(t)]/100
            rg(x)=1/Gamma(1-x), b(x)=beta(x) rg(x), phi(x)=f(x) rg(x)=U(1-x,7/2,1)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import cmath, math
from flint import acb, arb, ctx, fmpq

def setprec(bits):
    ctx.prec = bits

def C(z):
    return z if isinstance(z, acb) else acb(z)

HALF = lambda: acb(1) / 2

# ---------- N_I ----------
def _sum2f1(a, b, c, nterms):
    """sum_n (a)_n (b)_n/(n! 4^n) / Gamma(c+n), 1/Gamma by downward recursion (no division)."""
    N = nterms
    g = (c + N).rgamma()
    G = [None] * (N + 1)
    G[N] = g
    for n in range(N - 1, -1, -1):
        g = g * (c + n)
        G[n] = g
    p = acb(1)
    S = acb(0)
    for n in range(N + 1):
        S += p * G[n]
        p = p * (a + n) * (b + n) / (4 * (n + 1))
    return S

def nterms_for(s, t):
    return int(ctx.prec / 2 + 3 * (abs(complex(s)) + abs(complex(t)))) + 20

def N_A(s, t):
    s, t = C(s), C(t)
    return _sum2f1(-s, -t, 1 - s - t, nterms_for(s, t))

def N_B(s, t):
    s, t = C(s), C(t)
    return _sum2f1(1 - s, 1 - t, 2 - s - t, nterms_for(s, t)) * 3 / 4

def N_I(s, t):
    s, t = C(s), C(t)
    h = HALF()
    return ((s + h) * (t + h) + 1) * N_A(s, t) + N_B(s, t)

# ---------- N_II ----------
def rg(x):
    return (1 - C(x)).rgamma()

def beta(x):
    x = C(x)
    return ((1 - x / 2).digamma() - (HALF() - x / 2).digamma()) / 2

def b_ent(x):
    return beta(x) * rg(x)

def _M(a, b, nterms):
    """1F1(a;b;1)"""
    p = acb(1); S = acb(0)
    for n in range(nterms):
        S += p
        p = p * (a + n) / ((b + n) * (n + 1))
    return S

def phi(x):
    """U(1-x,7/2,1) via the connection formula to 1F1."""
    x = C(x)
    a = abs(complex(x))
    nt = int(ctx.prec / 3 + 8 * math.sqrt(a + 1)) + 40
    g1 = acb(fmpq(-5, 2)).gamma(); g2 = acb(fmpq(5, 2)).gamma()
    q = acb(fmpq(3, 2)); r = acb(fmpq(7, 2)); m = acb(fmpq(-3, 2))
    return g1 * (-x - q).rgamma() * _M(1 - x, r, nt) + g2 * (1 - x).rgamma() * _M(-x - q, m, nt)

def f_fun(x):
    return phi(x) * (1 - C(x)).gamma()

_fmh = {}
def f_mhalf():
    if ctx.prec not in _fmh:
        _fmh[ctx.prec] = f_fun(acb(fmpq(-1, 2)))
    return _fmh[ctx.prec]

class NII_t:
    """N_II(., t) with the t-dependent parts cached."""
    def __init__(self, t):
        self.t = C(t); self.rt = rg(self.t); self.bt = b_ent(self.t); self.pt = phi(self.t); self.f0 = f_mhalf()
    def __call__(self, s):
        s = C(s); t = self.t; h = HALF(); rs = rg(s)
        return (s + h) * (t + h) * (rg(s + t) + (b_ent(s) * self.rt + rs * self.bt) / 4) + (phi(s) * self.rt + rs * self.pt - self.f0 * rs * self.rt) / 100

def N_II(s, t):
    return NII_t(t)(s)

# ---------- zeros ----------
def newton(F, z, tol=None, maxit=60, maxstep=None):
    tol = tol or 2.0 ** (-ctx.prec * 0.45)
    h = acb(2.0) ** (-ctx.prec // 3)
    z = C(z)
    for _ in range(maxit):
        z = acb(z.real.mid(), z.imag.mid())
        v = F(z); d = (F(z + h) - F(z - h)) / (2 * h)
        st = v / d
        a = abs(complex(st))
        if maxstep and a > maxstep:
            st = st * (maxstep / a)
        z = z - st
        if a < tol:
            return acb(z.real.mid(), z.imag.mid())
    return None

def _phase(F, z):
    v = F(C(z))
    return complex(v / abs_acb(v))

def abs_acb(v):
    return acb(abs(v))

def winding(F, pts, maxphase=0.9, depth=30):
    """winding number of F along the closed polygon pts, adaptive."""
    tot = 0.0
    vals = [_phase(F, p) for p in pts]
    n = len(pts)
    for i in range(n):
        a, b = pts[i], pts[(i + 1) % n]
        stack = [(a, b, vals[i], vals[(i + 1) % n], 0)]
        while stack:
            p, q, vp, vq, d = stack.pop()
            m = (p + q) / 2; vm = _phase(F, m)
            d1 = cmath.phase(vm / vp); d2 = cmath.phase(vq / vm); dd = cmath.phase(vq / vp)
            if (abs(d1) < maxphase and abs(d2) < maxphase and abs(d1 + d2 - dd) < 1e-6) or d > depth:
                tot += d1 + d2
            else:
                stack.append((m, q, vm, vq, d + 1)); stack.append((p, m, vp, vm, d + 1))
    return tot / (2 * math.pi)

def rect_pts(x0, x1, y0, y1, step):
    P = []
    nx = max(2, int((x1 - x0) / step) + 1); ny = max(2, int((y1 - y0) / step) + 1)
    P += [complex(x0 + (x1 - x0) * i / nx, y0) for i in range(nx)]
    P += [complex(x1, y0 + (y1 - y0) * i / ny) for i in range(ny)]
    P += [complex(x1 - (x1 - x0) * i / nx, y1) for i in range(nx)]
    P += [complex(x0, y1 - (y1 - y0) * i / ny) for i in range(ny)]
    return P

def count_rect(F, x0, x1, y0, y1, step=0.25):
    w = winding(F, rect_pts(x0, x1, y0, y1, step))
    n = round(w)
    if abs(w - n) > 1e-3:
        raise RuntimeError("winding not integer %r" % w)
    return n

def zeros_rect(F, x0, x1, y0, y1, step=0.25, n=None, minsize=1e-6):
    """all zeros in a rectangle by subdivision with the argument principle, polished by Newton."""
    if n is None:
        n = count_rect(F, x0, x1, y0, y1, step)
    if n == 0:
        return []
    if n == 1:
        z = newton(F, complex((x0 + x1) / 2, (y0 + y1) / 2), maxstep=max(x1 - x0, y1 - y0) / 2)
        if z is not None:
            zz = complex(z)
            if x0 - 1e-12 <= zz.real <= x1 + 1e-12 and y0 - 1e-12 <= zz.imag <= y1 + 1e-12:
                return [z]
    if max(x1 - x0, y1 - y0) < minsize:
        z = newton(F, complex((x0 + x1) / 2, (y0 + y1) / 2))
        return [z] * n
    # split at a slightly irrational position to avoid zeros on the cut
    if x1 - x0 >= y1 - y0:
        c = x0 + (x1 - x0) * 0.4871
        a = zeros_rect(F, x0, c, y0, y1, step, None, minsize)
        return a + zeros_rect(F, c, x1, y0, y1, step, n - len(a), minsize)
    c = y0 + (y1 - y0) * 0.4871
    a = zeros_rect(F, x0, x1, y0, c, step, None, minsize)
    return a + zeros_rect(F, x0, x1, c, y1, step, n - len(a), minsize)
