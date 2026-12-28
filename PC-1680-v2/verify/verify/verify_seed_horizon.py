"""Exact horizon facts at y_h = -1/u for the two-parameter balanced family:
K = T + Om_phi d_phi + Om_psi d_psi satisfies G(K,.) = 0 at y_h for all x, kappa^2 is constant in x,
Om_psi/Om_phi = w(1+u^2)/(u(1+w^2))."""
import os, sympy as sp, pickle, time
from ps_metric import *
T0 = time.time()
d = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "seed_gram.pkl"), "rb"))
nuf = (1-nu)**2; yh = -1/u
Hxy, Hyx = Hf(x, y), Hf(y, x)
den = den_phi
# G entries as numerators over a common denominator D = Hxy (x-y)^2 nuf den^2
Gtt = -Hyx*(x-y)**2*nuf*den**2
Gtph = 2*lam*s*o_phi*(x-y)**2*nuf*den
Gtps = 2*lam*s*o_psi*(x-y)**2*nuf*den**2
Gphph = d["Aphph"]; Gphps = d["Aphps"]*den; Gpsps = d["Apsps"]*den**2
at = lambda e: sp.factor(sp.together(e.subs(y, yh)))
r1 = at(Gphph); r2 = at(Gphps); r3 = at(Gpsps); q1 = at(Gtph); q2 = at(Gtps)
det = sp.factor(sp.simplify(r1*r3-r2**2))
Om_phi = sp.factor(sp.simplify(-(q1*r3-q2*r2)/det)); Om_psi = sp.factor(sp.simplify(-(r1*q2-r2*q1)/det))
print("Om_phi =", Om_phi); print("Om_psi =", Om_psi)
assert not Om_phi.has(x) and not Om_psi.has(x)
dr = sp.simplify(Om_psi/Om_phi - w*(1+u**2)/(u*(1+w**2))); print("ratio - w(1+u^2)/(u(1+w^2)) =", dr); assert dr == 0
assert sp.simplify(Om_phi - s/(2*(1+u)*(1+u*w**2))) == 0
nullK = sp.simplify((at(Gtt) + q1*Om_phi + q2*Om_psi).subs(s**2, S2))
nullK = sp.simplify(sp.expand(nullK).subs(s**2, S2)); print("G(T,K) at horizon:", nullK); assert nullK == 0
GKK = Gtt + 2*Om_phi*Gtph + 2*Om_psi*Gtps + Om_phi**2*Gphph + 2*Om_phi*Om_psi*Gphps + Om_psi**2*Gpsps
dG = sp.diff(GKK, y).subs(y, yh)
dG = sp.factor(sp.simplify(sp.expand(sp.together(dG)).subs(s**2, S2)))
Gph = sp.diff(Gf(y), y).subs(y, yh)
kap2 = sp.factor(sp.simplify(dG*Gph/(4*2*Hxy.subs(y, yh)*den**2)/Hxy.subs(y, yh)))
print("kappa^2 (k=1) =", kap2); assert not kap2.has(x)
closed = ((1-u)*(1-w**2)*(1-u**2*w**2)/(4*u*(1+w**2)*(1+u*w**2)))**2; same = sp.simplify(kap2-closed) == 0; print("kappa = (1-u)(1-t)(1-u^2 t)/(4u(1+t)(1+ut)), as in (S3):", same); assert same
W2 = sp.factor(sp.simplify((Om_phi**2).subs(s**2, S2)/kap2)); print("(Om_phi/kappa)^2 =", W2)
print("horizon checks done in %.1f s" % (time.time()-T0))
