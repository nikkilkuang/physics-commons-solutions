"""Near-zone coefficients as closed functions of the dimension.   F(d) = N(d) [ cT(d) T(d)^3 + cK(d) K3(d) ] ,  T = Gamma(1-d/2), K3 = G11(d) Kgen(d,1,1,2-d/2) (integrals.py),
N = f1^3 pi^(3d/2)/(2 pi)^(3d), f1 = 4 pi^(d/2)/Gamma(d/2-1).   cT and cK are rational functions of d.  They are reconstructed from exact evaluations at NP rational points
(numerators by interpolation, denominators from a fixed list of linear factors) and checked at further points, which include eps = +-1e-6 of data/ .  The limit d -> 3 is then taken exactly.
usage: closed_form.py [nworkers] [E|B|EB] [spins: 0,12,1,3,2]        results: ../data/closed_form.json"""
import sys, os, json, io, glob, contextlib, sympy as sp, mpmath as mp
from flint import fmpq, fmpz, fmpq_poly
import driver, mag_driver, spinor
NP, NC = 28, 2                                       # interpolation points, additional check points
UT = {-2: 1, 0: 3, 1: 1, 2: 4, 3: 1, 4: 1, 5: 2, 6: 1, 7: 1}; UK = {-2: 1, 0: 2, 1: 1, 2: 5, 3: 1, '7/2': 1, 4: 1, '9/2': 1, 5: 1, '11/2': 1, 6: 1}      # root: multiplicity
DATA = driver.OUT; WORK = os.path.join(__import__('formrun').WORK, 'closed'); Q = lambda s: fmpq(*[int(x) for x in str(s).split('/')]); x = fmpq_poly([0, 1])
def U(t):
    r = fmpq_poly([1])
    for k, v in t.items(): r = r*(x-Q(k))**v
    return r
UT, UK = U(UT), U(UK)
def words_sum(fn):
    T = K = fmpq(0)
    for v in json.load(open(fn))['words'].values(): T += Q(v[0]); K += Q(v[1])
    return T, K
def value(tide, s, d, nw):
    """exact (cT, cK) at rational d"""
    eps = (3-sp.Rational(d))/2; driver.OUT = mag_driver.OUT = spinor.OUT = WORK
    e = str(eps).replace('/', 'o'); fn = os.path.join(WORK, ('F32_s%d_eps%s_e0_g0.json' if s != 12 else 'F32_s%d_eps%s_g0.json') % (s, e) if tide == 'E' else 'magF32_s%d_eps%s_g0_0_0.json' % (s, e))
    if not os.path.exists(fn):
        with contextlib.redirect_stdout(io.StringIO()): spinor.main(tide, str(eps), '0' if tide == 'E' else '0,0,0', nw) if s == 12 else driver.main(s, str(eps), '0', nw) if tide == 'E' else mag_driver.main(s, str(eps), '0,0,0', nw, verbose=False)
    return words_sum(fn)
def interpolate(xs, ys):                             # Newton form, exact
    c = list(ys)
    for j in range(1, len(xs)):
        for i in range(len(xs)-1, j-1, -1): c[i] = (c[i]-c[i-1])/(xs[i]-xs[i-j])
    p = fmpq_poly([c[-1]])
    for i in range(len(xs)-2, -1, -1): p = p*(x-xs[i])+c[i]
    return p
def reduce(p, u):
    g = p.gcd(u) if p.degree() >= 0 else u; return p//g, u//g
def show(p, u):
    P = sp.Symbol('d'); f = lambda q: sp.factor(sum(sp.Rational(int(q[i].p), int(q[i].q))*P**i for i in range(q.degree()+1)))
    return f(p)/f(u) if p.degree() >= 0 else sp.Integer(0)
def limit3(cT, cK):
    """exact limit d -> 3 : Laurent expansion in e = (3-d)/2"""
    d, e = sp.symbols('d e'); h = d/2; G = sp.gamma
    T3 = G(1-h)**3; s = 2-h
    # ratio K3/T^3 as product of Gamma functions; expand log-derivative at d=3 (all arguments integer or half-integer)
    num = [h-1, h-1, 2-h, 1+s-h, 1+s-h, h-s, 2+s-d]; den = [2*h-2, h, 2+2*s-d]; K = [sp.expand(z.subs(d, 3-2*e)) for z in num]; D = [sp.expand(z.subs(d, 3-2*e)) for z in den]+[sp.expand((1-h).subs(d, 3-2*e))]*3
    def split(z):                                    # Gamma(a+b e) = e^p * c * (1 + psi e + ...) with p = 0 or -1
        a, b = z.subs(e, 0), z.coeff(e, 1)
        if a.is_integer and a <= 0:                  # Gamma(-n+x) = (-1)^n/(n! x) (1 + psi(n+1) x + ...)
            n = -a; return -1, sp.Integer(-1)**n/sp.factorial(n)/b, sp.digamma(n+1)*b
        return 0, G(a), sp.digamma(a)*b
    p, c, l = 0, sp.Integer(1), sp.Integer(0)
    for z in K: q = split(z); p, c, l = p+q[0], c*q[1], l+q[2]
    for z in D: q = split(z); p, c, l = p-q[0], c/q[1], l-q[2]
    c = sp.simplify(c); l = sp.simplify(sp.expand_func(l)); assert l.is_Rational, l      # K3/T^3 = c e^p (1 + l e + ...)
    R = sp.series(sp.together(cT.subs(d, 3-2*e)+cK.subs(d, 3-2*e)*c*e**p*(1+l*e)), e, 0, 1).removeO(); R = sp.expand(R)
    assert all(R.coeff(e, -k) == 0 for k in range(1, 5)), R                                 # the pole cancels
    N = (4*sp.pi**h/G(h-1))**3*sp.pi**(3*h)/(2*sp.pi)**(3*d)*T3
    return sp.simplify(sp.nsimplify(R.coeff(e, 0))*sp.simplify(N.subs(d, 3))), (c, p, l)
if __name__ == '__main__':
    nw = int(sys.argv[1]) if len(sys.argv) > 1 else 6; tides = sys.argv[2] if len(sys.argv) > 2 else 'EB'; spins = [int(z) for z in sys.argv[3].split(',')] if len(sys.argv) > 3 else [0, 12, 1, 3, 2]
    os.makedirs(WORK, exist_ok=True); pts = [fmpq(7*k+2, 7) for k in range(-9, NP+NC-9)]; fo = os.path.join(DATA, 'closed_form.json')
    for tide in tides:
        for s in spins:
            v = [value(tide, s, str(p), nw) for p in pts]; T = interpolate(pts[:NP], [a*UT(p) for (a, b), p in zip(v, pts)][:NP]); K = interpolate(pts[:NP], [b*UK(p) for (a, b), p in zip(v, pts)][:NP])
            chk = [(p, a, b) for (a, b), p in list(zip(v, pts))[NP:]]; pat = 'F32_s%d_eps*_e*_g0.json' % s if tide == 'E' and s != 12 else 'F32_s12_eps*_g*.json' if tide == 'E' else 'magF32_s%d_eps*_g*.json' % s
            for fn in sorted(glob.glob(os.path.join(DATA, pat))): e = Q(json.load(open(fn))['eps']); a, b = words_sum(fn); chk.append((3-2*e, a, b))
            ok = all(T(p) == a*UT(p) and K(p) == b*UK(p) for p, a, b in chk); assert ok, (tide, s, 'reconstruction failed'); dg = (T.degree(), K.degree())
            cT, cK = show(*reduce(T, UT)), show(*reduce(K, UK)); lim, _ = limit3(cT, cK); out = json.load(open(fo)) if os.path.exists(fo) else {}; out['%s_s%d' % (tide, s)] = dict(cT=str(cT), cK=str(cK), limit=str(lim), check_points=len(chk)); json.dump(out, open(fo, 'w'), indent=1)
            print('%s spin %-3s numerator degrees %s < %d ; %d check points exact ; limit d -> 3 : %s' % (tide, '1/2' if s == 12 else s, dg, NP, len(chk), lim), flush=True)
