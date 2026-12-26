import sympy as sp
c, z = sp.symbols('c z', positive=True)
Pz = 12*c**2*(5 - 12*c) + z*(576*c**2 - 720*c + 200) + z**2*(80*c - 60)
Pt = 5*(24*c**2 - 33*c + 10 + z*(3 - 8*c))
print(sp.factor(Pz.subs(z, 0)), '|', sp.factor(Pz.subs(z, 3*c)), '|', sp.factor(Pt.subs(z, 0)), '|', sp.factor(Pt.subs(z, 3*c)), '| d2Pz/dz2 =', sp.diff(Pz, z, 2))
for e in [Pz.subs(z, 0)/c**2, Pz.subs(z, 3*c)/c, Pt.subs(z, 0), Pt.subs(z, 3*c)]:
    print(sp.real_roots(sp.Poly(sp.expand(e), c)))
