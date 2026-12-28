"""Arb enclosures of the exact ADM polynomials of the seeds for a parameter ball t (python-flint).
Seed(tlo, thi): coefficient matrices (arb_mat, rows = powers of x, columns = powers of j) of every polynomial of ringadm.py, valid for all real t in
[tlo, thi], obtained from a second-order Taylor form in t (exact midpoint values, first derivative at the midpoint, second derivative on the ball)."""
import os, sys
import flint
from flint import arb, arb_mat, arb_series, fmpq
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ringadm
flint.ctx.prec = 128
_POLY = ringadm.load()
def ball(lo, hi):
    """smallest convenient arb ball containing the real interval [lo, hi]"""
    lo, hi = arb(lo), arb(hi); m = ((lo+hi)/2).mid(); r = arb.max(abs(hi-m), abs(m-lo)).upper()
    return m+arb(0, r)
def usym(z):  return arb(0, abs(z).upper())           # [-|z|, |z|]
def fold(op, seq):
    """arb.max or arb.min of a sequence; stops if an entry is not finite (nan would otherwise be skipped by comparisons)"""
    out = None
    for v in seq:
        if not v.is_finite(): raise ArithmeticError("non-finite enclosure")
        out = v if out is None else op(out, v)
    return out
def _dec(v, d, up):
    from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
    with localcontext() as ctx:
        ctx.prec = 60; x = Decimal((v.upper() if up else v.lower()).mid().str(40, radius=False))
        if x == 0: return "0"
        x += (1 if up else -1)*abs(x)*Decimal("1e-30"); return str(x.quantize(Decimal(1).scaleb(x.adjusted()-d+1), ROUND_CEILING if up else ROUND_FLOOR))
def dn(v, d=9): return _dec(v, d, False)              # decimal lower bound of v (rounded down)
def up(v, d=9): return _dec(v, d, True)               # decimal upper bound of v (rounded up)
class Seed:
    def __init__(self, tlo, thi, names=None):
        tlo, thi = arb(tlo), arb(thi); T = ball(tlo, thi); tm = T.mid(); tm = arb(tm); r = arb((T-tm).abs_upper()) if hasattr(T, 'abs_upper') else abs(T-tm).upper()
        self.tlo, self.thi, self.tm, self.rad = tlo, thi, tm, r
        old = flint.ctx.cap; flint.ctx.cap = 3
        def tables(t0):
            t = arb_series([t0, 1], prec=3); w = t.sqrt(); one = arb_series([1], prec=3); q = 2*(one+t); u = (2*w)/(q+(q*q-4*t).sqrt())
            pu, pw = [one], [one]
            for _ in range(17): pu.append(pu[-1]*u); pw.append(pw[-1]*w)
            return t, w, u, pu, pw, [[None]*18 for _ in range(18)]
        A, B = tables(tm), tables(T)
        def mono(tab, k, m):
            c = tab[5][k][m]
            if c is None:
                s = tab[3][k]*tab[4][m]; c = tuple(s[i] for i in range(3)); tab[5][k][m] = c
            return c
        dT = arb(0, r); dT2 = ball(arb(0), r*r)
        self._comb = lambda a, b: a[0]+a[1]*dT+b[2]*dT2
        self.coef = {}; self.pair = {}                          # pair[nm] = (C0, C1): coefficient = C0 + S C1, |S| <= 1, t = tm + rad S (C0 is a ball containing the S^2 part)
        for nm in (names or _POLY):
            tb, e = _POLY[nm]; nx = max(i for i, l in tb)+1; nj = max(l for i, l in tb)+1; M = [[arb(0)]*nj for _ in range(nx)]; M0 = [[arb(0)]*nj for _ in range(nx)]; M1 = [[arb(0)]*nj for _ in range(nx)]
            inva = 1/A[3][1]**e if e else None; invb = 1/B[3][1]**e if e else None
            for (i, l), L in tb.items():
                a0 = a1 = a2 = b0 = b1 = b2 = arb(0)
                for k, m, c in L:
                    z = mono(A, k, m); a0 += c*z[0]; a1 += c*z[1]
                    z = mono(B, k, m); b0 += c*z[0]; b1 += c*z[1]; b2 += c*z[2]
                if e:
                    sa = arb_series([a0, a1], prec=2)*inva; sb = arb_series([b0, b1, b2], prec=3)*invb; av = (sa[0], sa[1]); bv = (0, 0, sb[2])
                else: av = (a0, a1); bv = (0, 0, b2)
                M[i][l] = self._comb(av, bv); M0[i][l] = av[0]+bv[2]*dT2; M1[i][l] = av[1]*r
            self.coef[nm] = arb_mat(M); self.pair[nm] = (arb_mat(M0), arb_mat(M1))
        def scal(f):                                            # scalar functions of t with the same second-order form
            sa, sb = f(*A[:3]), f(*B[:3]); return self._comb((sa[0], sa[1]), (0, 0, sb[2]))
        def scal2(f):
            sa, sb = f(*A[:3]), f(*B[:3]); return (sa[0]+sb[2]*dT2, sa[1]*r)
        self.scal2 = scal2
        one = arb_series([1], prec=3)
        self.t = T; self.w = scal(lambda t, w, u: w); self.u = scal(lambda t, w, u: u); self.c = scal(lambda t, w, u: (one-u)/u)
        self.scal = scal
        self.s = scal(lambda t, w, u: ((one-u*u)*(one-u*u*t*t)).sqrt()); self.n = scal(lambda t, w, u: one-u*u*t); self.d = scal(lambda t, w, u: (one-u)*(one-u*t))
        self.k = scal(lambda t, w, u: one/u)                    # scale k_PS = 1/u used in all certificates
        self.C0 = scal(lambda t, w, u: u*(one+t)*((one-u*u)*(one-u*u*t*t)).sqrt()*u)
        self.ut = scal(lambda t, w, u: u*t)
        flint.ctx.cap = old
def shifted(M, xc, hx, jc, hj, _cache={}):
    """coefficient table c_ab of p(xc+hx X, jc+hj Y) = sum c_ab X^a Y^b"""
    nx, nj = M.nrows(), M.ncols()
    px = [arb(1)]; pj = [arb(1)]; qx = [arb(1)]; qj = [arb(1)]
    for _ in range(nx): px.append(px[-1]*xc); qx.append(qx[-1]*hx)
    for _ in range(nj): pj.append(pj[-1]*jc); qj.append(qj[-1]*hj)
    from math import comb
    Sx = arb_mat([[comb(i, a)*px[i-a]*qx[a] if i >= a else arb(0) for i in range(nx)] for a in range(nx)])
    Sj = arb_mat([[comb(l, b)*pj[l-b]*qj[b] if l >= b else arb(0) for b in range(nj)] for l in range(nj)])
    return Sx*M*Sj
