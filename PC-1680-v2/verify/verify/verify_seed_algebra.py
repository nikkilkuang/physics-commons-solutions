"""Exact checks of the seed facts used in Part 1 (all parameters symbolic: u, w=sqrt(t)).
(a) Orbit Gram coefficients G_IJ are (polynomial)/(H(x,y)(x-y)^2 * parameter factor): the poles at H(y,x)=0 cancel.
(b) G(m,.) vanishes on the rod of the collapsing field m.
(c) det G = -rho^2 with rho^2 = -4 G(x)G(y)/((x-y)^4(1-nu)^2).
Run:  python3 verify_seed_algebra.py"""
import sympy as sp, time
from ps_metric import *
T0 = time.time()
Hxy, Hyx = Hf(x, y), Hf(y, x)
P = lambda e: sp.Poly(sp.expand(e), x, y, u, w)
HyxP = P(Hyx)
def divide(num, name):
    q, r = sp.div(P(num), HyxP)
    print(f"{name}: divisible by H(y,x): {r.is_zero}", flush=True)
    assert r.is_zero
    return q.as_expr()
nuf = (1-nu)**2
# G_tt = -H(y,x)/H(x,y);  G_ti = -(H(y,x)/H(x,y)) Om_i = 2 lam s o_i /H(x,y) (/den_phi for phi)
# G_phiphi = -(4 lam^2 S2 o_phi^2/den^2)/(H(x,y)H(y,x)) - 2 Fnum(x,y)/((x-y)^2 nuf H(y,x))
Nphph = -(4*lam**2*S2*o_phi**2*(x-y)**2*nuf + 2*den_phi**2*Fnum(x, y)*Hxy)
Nphps = -(4*lam**2*S2*o_phi*o_psi*(x-y)**2*nuf + 2*den_phi*Jnum(x, y)*(x-y)*Hxy)
Npsps = -(4*lam**2*S2*o_psi**2*(x-y)**2*nuf - 2*Fnum(y, x)*Hxy)
Aphph = divide(Nphph, "G_phiphi"); Aphps = divide(Nphps, "G_phipsi"); Apsps = divide(Npsps, "G_psipsi")
# denominators: Hxy (x-y)^2 nuf den^2 ; Hxy (x-y)^2 nuf den ; Hxy (x-y)^2 nuf
for nm, e, sub in [("G_phiphi at y=-1", Aphph, {y: -1}), ("G_phipsi at y=-1", Aphps, {y: -1}), ("G_tphi at y=-1", o_phi, {y: -1}),
                   ("G_psipsi at x=1", Apsps, {x: 1}), ("G_phipsi at x=1", Aphps, {x: 1}), ("G_tpsi at x=1", o_psi, {x: 1}),
                   ("G_psipsi at x=-1", Apsps, {x: -1}), ("G_phipsi at x=-1", Aphps, {x: -1}), ("G_tpsi at x=-1", o_psi, {x: -1})]:
    v = sp.expand(e.subs(sub)); print(nm, "=", v); assert v == 0
# det G: use G_IJ = -w0 Om Om + block; det = -(Hyx/Hxy) * det(angular block without Omega)
B11 = -2*Fnum(x, y); B22 = 2*Fnum(y, x); B12 = -2*Jnum(x, y)*(x-y)   # all over (x-y)^2 nuf Hyx
lhs = sp.expand(B11*B22 - B12**2)           # over ((x-y)^2 nuf Hyx)^2
# claim: det G = -(Hyx/Hxy) (B11 B22-B12^2)/((x-y)^4 nuf^2 Hyx^2) = 4 G(x)G(y)/((x-y)^4 (1-nu)^2)
rhs = -4*Gf(x)*Gf(y)*nuf*Hxy*Hyx
print("det identity:", sp.expand(lhs-rhs) == 0); assert sp.expand(lhs-rhs) == 0
# the other scripts read these numerators from seed_gram.pkl: compare with an existing file, then (re)write it atomically
import pickle, os
HERE = os.path.dirname(os.path.abspath(__file__)); path = os.path.join(HERE, "seed_gram.pkl"); new = dict(Aphph=Aphph, Aphps=Aphps, Apsps=Apsps)
if os.path.exists(path):
    with open(path, "rb") as fh: old = pickle.load(fh)
    same = set(old) == set(new) and all(sp.expand(old[k]-new[k]) == 0 for k in new); print("existing seed_gram.pkl agrees with the metric:", same); assert same
tmp = path+".%d" % os.getpid()
with open(tmp, "wb") as fh: pickle.dump(new, fh)
os.replace(tmp, path)
print("all seed algebra checks passed in %.1f s" % (time.time()-T0))
