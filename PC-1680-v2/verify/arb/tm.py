"""Taylor models in three variables X, Y (position in a box) and S (parameter t), all in [-1,1], with Arb coefficients.
f = sum c_{abs} X^a Y^b S^s + remainder, retained terms: a+b+s <= D, s <= 1.  The remainder is a power series whose l^1-norm (sum of |coefficients|) is at most `r`.
All norms are l^1 norms on the closed unit polydisc, so sums, products and Neumann reciprocals are enclosed as in a Banach algebra."""
from flint import arb
Z = arb(0)
def setup(d):
    global D, IDX, POS, PAIRS, CLS, NC, NK, HIGH, IX, IY, IS
    D = d; IDX = [(k-b, b, 0) for k in range(d+1) for b in range(k+1)]+[(k-b, b, 1) for k in range(d) for b in range(k+1)]; POS = {q: i for i, q in enumerate(IDX)}; NC = len(IDX)
    PAIRS = [[(i, POS[(a-p, b-q, s-r)]) for i, (p, q, r) in enumerate(IDX) if p <= a and q <= b and r <= s and (a-p, b-q, s-r) in POS] for a, b, s in IDX]
    CLS = [(a+b) if s == 0 else (d+1+a+b) for a, b, s in IDX]; NK = 2*d+1; kind = [(k, 0) for k in range(d+1)]+[(k, 1) for k in range(d)]
    HIGH = [(m, n) for m, (k, s) in enumerate(kind) for n, (l, r) in enumerate(kind) if k+l+s+r > d or s+r > 1]
    IX, IY, IS = POS[(1, 0, 0)], POS[(0, 1, 0)], POS[(0, 0, 1)]
setup(3)
class TM:
    __slots__ = ('c', 'r', '_n')
    def __init__(self, c, r=Z): self.c = c; self.r = r; self._n = None
    @staticmethod
    def const(v): return TM([v if isinstance(v, arb) else arb(v)]+[Z]*(NC-1))
    @staticmethod
    def var(c0, hx, hy, hs=Z): c = [Z]*NC; c[0] = c0; c[IX] = hx; c[IY] = hy; c[IS] = hs; return TM(c)
    def norms(self):                                                         # graded norms (upper bounds)
        if self._n is None:
            n = [Z]*NK
            for z, k in zip(self.c, CLS): n[k] = n[k]+abs(z)
            self._n = [z.upper() for z in n]
        return self._n
    def norm(self):  return (sum(self.norms(), Z)+self.r).upper()
    def __add__(a, b):
        if isinstance(b, TM): return TM([p+q for p, q in zip(a.c, b.c)], (a.r+b.r).upper())
        return TM([a.c[0]+b]+a.c[1:], a.r)
    __radd__ = __add__
    def __neg__(a): return TM([-p for p in a.c], a.r)
    def __sub__(a, b):
        if isinstance(b, TM): return TM([p-q for p, q in zip(a.c, b.c)], (a.r+b.r).upper())
        return TM([a.c[0]-b]+a.c[1:], a.r)
    def __rsub__(a, b): return (-a)+b
    def __mul__(a, b):
        if not isinstance(b, TM): return TM([p*b for p in a.c], (a.r*abs(b)).upper() if a.r != 0 else Z)
        A, B = a.c, b.c; out = []
        for pr in PAIRS:
            s = Z
            for i, j in pr: s = s+A[i]*B[j]
            out.append(s)
        na, nb = a.norms(), b.norms(); r = Z
        for k, l in HIGH: r = r+na[k]*nb[l]
        if a.r != 0 or b.r != 0: r = r+a.r*(sum(nb, Z)+b.r)+b.r*sum(na, Z)
        return TM(out, r.upper())
    __rmul__ = __mul__
    def inv(a):
        """reciprocal: polynomial approximation b by Neumann iteration; rho = ||1 - a b|| < 1; 1/a = b + b(1-ab) + E, ||E|| <= ||b|| rho^2/(1-rho)"""
        i0 = 1/arb(a.c[0].mid()); e = TM.const(arb(1))-a*i0; ee = TM([arb(z.mid()) for z in e.c], Z); b = TM.const(arb(1))
        for _ in range(D): b = TM([arb(z.mid()) for z in (b*ee).c], Z)+arb(1)
        b = TM([arb((z*i0).mid()) for z in b.c], Z); d = TM.const(arb(1))-a*b; rho = d.norm(); assert rho < 1, "reciprocal: rho >= 1"
        out = b+b*d; return TM(out.c, (out.r+b.norm()*rho*rho/(1-rho)).upper())
    def rng(a):
        """enclosure on the whole cube"""
        rad = a.r
        for z in a.c[1:]: rad = rad+abs(z).upper()
        return a.c[0]+arb(0, rad.upper())
    def at(a, X, Y, S=Z):
        px, py = [arb(1)], [arb(1)]
        for _ in range(D): px.append(px[-1]*X); py.append(py[-1]*Y)
        s = Z
        for z, (i, j, k) in zip(a.c, IDX): s = s+(z*px[i]*py[j] if k == 0 else z*px[i]*py[j]*S)
        return s+arb(0, a.r)
    def beyond(a, keep):
        """l^1 norm of everything except the coefficients with index in `keep`"""
        s = a.r
        for i, z in enumerate(a.c):
            if i not in keep: s = s+abs(z).upper()
        return s.upper()
def _load(C, c, s, da, db):
    r = Z; nx, nj = C.nrows(), C.ncols()
    for i in range(da, nx):
        fi = 1
        for q in range(da): fi *= i-q
        for l in range(db, nj):
            fl = fi
            for q in range(db): fl *= l-q
            z = C[i, l] if fl == 1 else fl*C[i, l]
            p = POS.get((i-da, l-db, s))
            if p is not None: c[p] = z
            else: r = r+abs(z)
    return r
def from_table(T, da=0, db=0, scale=None):
    """TM of d_X^da d_Y^db of the polynomial T = (C0, C1): sum (C0+S C1)_ab X^a Y^b, times `scale`"""
    c = [Z]*NC; r = _load(T[0], c, 0, da, db)+_load(T[1], c, 1, da, db)
    if scale is not None: return TM([z*scale for z in c], (r*abs(scale)).upper())
    return TM(c, r.upper())
