"""Three-loop vacuum integrals needed for the universal Love-number logarithm.

I(a1,a2,a3;b1,b2,b3) = int d^dk1 d^dk2 d^dk3 / pi^(3d/2)
      1/( A1^a1 A2^a2 A3^a3 B1^b1 B2^b2 B3^b3 ),
A_i = k_i^2 + 1,  B1=(k2-k3)^2, B2=(k3-k1)^2, B3=(k1-k2)^2.

Two-loop:  K(a1,a2;s) = int d^dk1 d^dk2/pi^d 1/(A1^a1 A2^a2 ((k1-k2)^2)^s), any s.

Every I with integer indices is reduced *exactly* (rational arithmetic at a given rational d) to
      I = cT * T^3 + cK * K3 ,
 T  = Gamma(1-d/2),
 K3 = I(1,1,0;1,1,0).
"""
from flint import fmpq
from functools import lru_cache
from math import comb, factorial
import mpmath as mp

def poch(x, n):
    """(x)_n for integer n (also negative)"""
    r = fmpq(1)
    if n >= 0:
        for i in range(n): r *= (x + i)
        return r
    for i in range(1, -n + 1): r *= (x - i)
    return 1 / r

class Red:
    def __init__(self, d):
        self.d = fmpq(d) if not isinstance(d, fmpq) else d
        self.h = self.d / 2
        self.memo = {}
        self.memoG = {}

    # ---- one loop ----
    def tad(self, a):
        """T(a)/T(1)"""
        if a <= 0: return fmpq(0)
        return poch(1 - self.h, a - 1) / factorial(a - 1)

    # ---- two loop, integer s : K(a1,a2;s)/T^2
    def Kint(self, a1, a2, s):
        if a1 <= 0 or a2 <= 0: return fmpq(0)
        h, d = self.h, self.d
        # G(a1+s-h)G(a2+s-h)G(h-s)G(a1+a2+s-d)/(G(a1)G(a2)G(h)G(a1+a2+2s-d)) / G(1-h)^2
        r = poch(1 - h, a1 + s - 1) * poch(1 - h, a2 + s - 1)
        r /= factorial(a1 - 1) * factorial(a2 - 1)
        r *= poch(h, -s)
        r *= 1 / poch(a1 + a2 + s - d, s)
        return r

    # ---- two loop with s = s0+n, s0 = 2-d/2 : K(a1,a2;2-d/2+n)/K(1,1;2-d/2)
    def Khalf(self, a1, a2, n):
        if a1 <= 0 or a2 <= 0: return fmpq(0)
        d, h = self.d, self.h
        s0 = 2 - h
        # factors relative to reference a1=a2=1, n=0
        r = poch(1 + s0 - h, a1 - 1 + n) * poch(1 + s0 - h, a2 - 1 + n)
        r *= poch(h - s0, -n)
        r *= poch(2 + s0 - d, a1 + a2 - 2 + n)
        r /= poch(2 + 2 * s0 - d, a1 + a2 - 2 + 2 * n)
        r /= factorial(a1 - 1) * factorial(a2 - 1)
        return r

    # ---- tensor massless bubble coefficient relative to G(1,1)
    # int d^dp/pi^(d/2) (2 u.p)^j /(p^2)^al ((p-q)^2)^be
    #  = sum_r Gc(al,be,j,r) (q^2)^(d/2-al-be+r) (u^2)^r (2u.q)^(j-2r) * G(1,1)
    def Gc(self, al, be, j, r):
        key = (al, be, j, r)
        if key in self.memoG: return self.memoG[key]
        h, d = self.h, self.d
        if al <= 0 or be <= 0:
            res = fmpq(0)
        else:
            # G(h-al+j-r) G(h-be+r) G(al+be-h-r) /(G(al)G(be)G(d-al-be+j))   ; ref G(h-1)^2 G(2-h)/G(d-2)
            x = poch(h - 1, 1 - al + j - r) * poch(h - 1, 1 - be + r) * poch(2 - h, al + be - 2 - r)
            x /= factorial(al - 1) * factorial(be - 1) * poch(d - 2, 2 - al - be + j)
            # combinatorics: number of pairings j!/(r!(j-2r)!2^r) * (1/2)^r (g per pair) * 2^j -> powers of (2u.q)
            x *= fmpq(factorial(j), factorial(r) * factorial(j - 2 * r))
            res = x
        self.memoG[key] = res
        return res

    # ---- general reduction
    def I(self, a1, a2, a3, b1, b2, b3):
        key = (a1, a2, a3, b1, b2, b3)
        m = self.memo.get(key)
        if m is not None: return m
        r = self._I(*key)
        self.memo[key] = r
        return r

    def _I(self, a1, a2, a3, b1, b2, b3):
        Z = (fmpq(0), fmpq(0))
        na = (a1 <= 0) + (a2 <= 0) + (a3 <= 0)
        if na >= 2: return Z           # two loop momenta without mass -> scaleless
        d = self.d
        if na == 1:
            # bring the non-positive a to slot 3
            if a1 <= 0: return self.I(a3, a2, a1, b3, b2, b1)     # swap 1<->3
            if a2 <= 0: return self.I(a1, a3, a2, b1, b3, b2)     # swap 2<->3
            return self._bub(a1, a2, -a3, b1, b2, b3)
        # all a > 0
        nb = (b1 <= 0) + (b2 <= 0) + (b3 <= 0)
        if nb == 0:
            # triangle rule from d/dk1.(k1-k2)
            c = d - a1 - b2 - 2 * b3
            t = self._comb([(a1, (a1 + 1, a2, a3, b1, b2, b3 - 1)), (-a1, (a1 + 1, a2 - 1, a3, b1, b2, b3)),
                            (b2, (a1, a2, a3, b1, b2 + 1, b3 - 1)), (-b2, (a1, a2, a3, b1 - 1, b2 + 1, b3))])
            return (t[0] / c, t[1] / c)
        if nb == 1:
            # move non-positive b to slot 3
            if b1 <= 0: return self.I(a3, a2, a1, b3, b2, b1)
            if b2 <= 0: return self.I(a1, a3, a2, b1, b3, b2)
            # b3<=0, b1,b2>0 : d/dk2.(k2-k3): (d-a2-b3-2b1) = a2 2+(B1-A3) + b3 3b+(B1-B2)
            c = d - a2 - b3 - 2 * b1
            t = self._comb([(a2, (a1, a2 + 1, a3, b1 - 1, b2, b3)), (-a2, (a1, a2 + 1, a3 - 1, b1, b2, b3)),
                            (b3, (a1, a2, a3, b1 - 1, b2, b3 + 1)), (-b3, (a1, a2, a3, b1, b2 - 1, b3 + 1))])
            return (t[0] / c, t[1] / c)
        # at least two b's <=0 : one momentum is a tadpole with numerators. Put it in slot 2 (B1,B3 numerators)
        if b1 <= 0 and b3 <= 0: return self._tadnum(a1, a2, a3, -b1, b2, -b3)
        if b1 <= 0 and b2 <= 0: return self.I(a1, a3, a2, b1, b3, b2)  # k3 is free -> swap 2<->3
        return self.I(a2, a1, a3, b2, b1, b3)                          # k1 is free -> swap 1<->2

    def _comb(self, lst):
        x = fmpq(0); y = fmpq(0)
        for c, idx in lst:
            if c == 0: continue
            u, v = self.I(*idx)
            x += c * u; y += c * v
        return (x, y)

    # A3^n numerator, massless bubble b1,b2 in k3
    def _bub(self, a1, a2, n, b1, b2, b3):
        if b1 <= 0 or b2 <= 0: return (fmpq(0), fmpq(0))
        # k3 = k1+p ; p^2=B2, (p-q)^2=B1, q=k2-k1 ; A3 = A1 + 2k1.p + p^2 ; 2k1.q = A2-A1-B3 ; k1^2=A1-1
        res = fmpq(0)
        for j in range(n + 1):
            for l in range(n - j + 1):
                i = n - j - l
                cm = factorial(n) // (factorial(i) * factorial(j) * factorial(l))
                al, be = b2 - l, b1
                if al <= 0: continue
                for r in range(j // 2 + 1):
                    g = self.Gc(al, be, j, r)
                    if g == 0: continue
                    # A1^i (A1-1)^r (A2-A1-B3)^(j-2r) (q^2)^(h-al-be+r)
                    jj = j - 2 * r
                    for u in range(r + 1):
                        cu = comb(r, u) * (-1) ** (r - u)
                        for v in range(jj + 1):
                            for w in range(jj - v + 1):
                                z = jj - v - w
                                cv = factorial(jj) // (factorial(v) * factorial(w) * factorial(z)) * (-1) ** (w + z)
                                # A2^v A1^w B3^z
                                aa1 = a1 - i - u - w; aa2 = a2 - v
                                if aa1 <= 0 or aa2 <= 0: continue
                                # s = b3 - z - (h-al-be+r) = (2-h) + (b3 - z + al+be - r -2)
                                k = self.Khalf(aa1, aa2, b3 - z + al + be - r - 2)
                                res += cm * g * cu * cv * k
        return (fmpq(0), res)

    # B1^m B3^n numerators, k2 tadpole, line b2 between k1,k3
    def _tadnum(self, a1, a2, a3, m, b2, n):
        res = fmpq(0)
        # B1=k2^2+k3^2-2k2.k3 ; B3=k1^2+k2^2-2k1.k2
        for i in range(m + 1):           # (-2 k2.k3)^i
            for i2 in range(m - i + 1):  # (k2^2)^i2 (k3^2)^(m-i-i2)
                c1 = factorial(m) // (factorial(i) * factorial(i2) * factorial(m - i - i2)) * (-2) ** i
                for j in range(n + 1):
                    if (i + j) % 2: continue
                    N = (i + j) // 2
                    ang = poch(fmpq(1, 2), N) / poch(self.h, N) / comb(2 * N, i)
                    for j2 in range(n - j + 1):
                        c2 = factorial(n) // (factorial(j) * factorial(j2) * factorial(n - j - j2)) * (-2) ** j
                        # (k2^2)^(i2+j2+N) / A2^a2
                        e2 = i2 + j2 + N
                        t2 = fmpq(0)
                        for u in range(e2 + 1):
                            t2 += comb(e2, u) * (-1) ** (e2 - u) * self.tad(a2 - u)
                        if t2 == 0: continue
                        # coefficient alpha^i beta^j in (al^2 k3^2 + 2 al be k1.k3 + be^2 k1^2)^N
                        for w in range(min(i, j) + 1):
                            if (i - w) % 2: continue
                            p3 = (i - w) // 2; p1 = (j - w) // 2
                            cw = factorial(N) // (factorial(p3) * factorial(p1) * factorial(w))
                            # (2k1.k3)^w = (A1+A3-2-B2)^w ; (k3^2)^(p3+m-i-i2) ; (k1^2)^(p1+n-j-j2)
                            e3 = p3 + m - i - i2; e1 = p1 + n - j - j2
                            res += c1 * c2 * ang * t2 * cw * self._K13(a1, a3, b2, e1, e3, w)
        return (res, fmpq(0))

    def _K13(self, a1, a3, b2, e1, e3, w):
        res = fmpq(0)
        for x in range(w + 1):
            for y in range(w - x + 1):
                for z in range(w - x - y + 1):
                    o = w - x - y - z
                    c = factorial(w) // (factorial(x) * factorial(y) * factorial(z) * factorial(o)) * (-1) ** z * (-2) ** o
                    for u in range(e1 + 1):
                        for v in range(e3 + 1):
                            cc = comb(e1, u) * (-1) ** (e1 - u) * comb(e3, v) * (-1) ** (e3 - v)
                            res += c * cc * self.Kint(a1 - x - u, a3 - y - v, b2 - z)
        return res

def T_num(d):
    return mp.gamma(1 - mp.mpf(d) / 2)
def Kgen(d, a1, a2, s):
    g = mp.gamma; h = mp.mpf(d) / 2; d = mp.mpf(d)
    return g(a1 + s - h) * g(a2 + s - h) * g(h - s) * g(a1 + a2 + s - d) / (g(a1) * g(a2) * g(h) * g(a1 + a2 + 2 * s - d))
def G11(d):
    g = mp.gamma; h = mp.mpf(d) / 2
    return g(h - 1) ** 2 * g(2 - h) / g(2 * h - 2)
def K3_num(d):
    return G11(d) * Kgen(d, 1, 1, 2 - mp.mpf(d) / 2)
