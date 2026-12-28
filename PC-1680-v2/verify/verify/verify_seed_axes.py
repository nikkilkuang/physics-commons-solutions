"""Exact cone regularity: on each axis rod, (derivative of the collapsing Gram entry)*|G'|/(4 Lambda) = 1.
Meridional metric: Lambda (dx^2/G(x) - dy^2/G(y)), Lambda = 2 H(x,y)/((x-y)^2 (1-nu)^2)  (k = 1)."""
import os, sympy as sp, pickle, time
from ps_metric import *
T0 = time.time()
d = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "seed_gram.pkl"), "rb"))
nuf = (1-nu)**2
Hxy = Hf(x, y); Lam_num = 2*Hxy                      # over (x-y)^2 nuf
Gp = lambda a: sp.diff(Gf(x), x).subs(x, a)
# x = +-1: f_psipsi ~ d_x f * (x-x0), a^2 = 4 Lambda |x-x0|/|G'(x0)|
for x0 in (1, -1):
    num = sp.expand(sp.diff(d["Apsps"], x).subs(x, x0)*Gp(x0))     # over Hxy (x-y)^2 nuf at x0
    den = sp.expand(4*Lam_num.subs(x, x0)*Hxy.subs(x, x0))         # Lambda * Hxy (x-y)^2 nuf
    print("x=%d cone identity:" % x0, sp.expand(num-den) == 0); assert sp.expand(num-den) == 0
num = sp.expand(sp.diff(d["Aphph"], y).subs(y, -1)*Gp(-1).subs(x, -1))
den = sp.expand(4*Lam_num.subs(y, -1)*Hxy.subs(y, -1)*den_phi**2)
print("y=-1 cone identity:", sp.expand(num+den) == 0); assert sp.expand(num+den) == 0     # sign: y < -1 outside the axis, so d_y f_phiphi < 0 < G'(-1)
print("cone regularity on all three axis rods verified in %.1f s" % (time.time()-T0))
