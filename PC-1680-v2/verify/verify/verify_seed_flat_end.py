"""Flat end: a^2 = L^2 (y^2-1)/(x-y)^2 (phi-plane), b^2 = L^2 (1-x^2)/(x-y)^2 (psi-plane), L^2 = 2(1-lam+nu)/(1-nu), k=1.
With x+1 = e X, -1-y = e Y and e -> 0 (r^2 = a^2+b^2 ~ 2 L^2/(e(X+Y))), the rescaled metric tends to the flat one:
G_phiphi/a^2 -> 1, G_psipsi/b^2 -> 1, G_tt -> -1 and the meridional metric -> da^2+db^2."""
import os, sympy as sp, pickle, time
from ps_metric import *
T0 = time.time()
d = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "seed_gram.pkl"), "rb"))
nuf = (1-nu)**2; e, X, Y = sp.symbols('e X Y', positive=True)
L2 = 2*(1-lam+nu)/(1-nu); sub = {x: -1+e*X, y: -1-e*Y}
Hxy, Hyx = Hf(x, y), Hf(y, x); D = Hxy*(x-y)**2*nuf
def lead(num, den, k):      # coefficient of e^k in num over coefficient of e^0.. in den, assuming den(0) != 0
    n = sp.Poly(sp.expand(num.subs(sub)), e); return n
def low(expr):
    p = sp.Poly(sp.expand(expr.subs(sub)), e); c = [(m[0], cf) for m, cf in p.terms()]; m = min(c, key=lambda z: z[0]); return m
n1 = low(d["Aphph"]); a2 = low((y**2-1)); 
# G_phiphi/a^2 = Aphph/(Hxy (x-y)^2 nuf den^2) * (x-y)^2/(L2 (y^2-1))
r = sp.simplify(n1[1]/(low(Hxy)[1]*nuf*den_phi**2*L2*a2[1])); print("G_phiphi/a^2 ->", r, " order", n1[0]-a2[0]-low(Hxy)[0]); assert r == 1
n2 = low(d["Apsps"]); b2 = low(1-x**2)
r = sp.simplify(n2[1]/(low(Hxy)[1]*nuf*L2*b2[1])); print("G_psipsi/b^2 ->", r, " order", n2[0]-b2[0]-low(Hxy)[0]); assert r == 1
r = sp.simplify(low(Hyx)[1]/low(Hxy)[1]); print("-G_tt ->", r); assert r == 1
# meridional: Lambda/G(x) dx^2 - Lambda/G(y) dy^2 with dx = e dX, dy = -e dY; compare with da^2+db^2
A = sp.sqrt(L2*2*Y/e)/(X+Y); B = sp.sqrt(L2*2*X/e)/(X+Y)     # leading a, b
flat = sp.simplify(sp.Matrix([[sp.diff(A, X)**2+sp.diff(B, X)**2, sp.diff(A, X)*sp.diff(A, Y)+sp.diff(B, X)*sp.diff(B, Y)],
                              [0, sp.diff(A, Y)**2+sp.diff(B, Y)**2]]))
Lam0 = 2*low(Hxy)[1]/((e*(X+Y))**2*nuf)
gxx = sp.simplify(Lam0/(low(Gf(x))[1]*e)*e**2); gyy = sp.simplify(-Lam0/(low(Gf(y))[1]*e)*e**2)
print("ratio XX:", sp.simplify(gxx/flat[0, 0]), " ratio YY:", sp.simplify(gyy/flat[1, 1]), " cross:", sp.simplify(flat[0, 1]))
assert sp.simplify(gxx/flat[0, 0]) == 1 and sp.simplify(gyy/flat[1, 1]) == 1 and sp.simplify(flat[0, 1]) == 0
print("orders of G_tphi, G_tpsi numerators (in e):", low(o_phi)[0], low(o_psi)[0]); assert low(o_phi)[0] == 1 and low(o_psi)[0] == 1
print("flat end verified in %.1f s" % (time.time()-T0))
