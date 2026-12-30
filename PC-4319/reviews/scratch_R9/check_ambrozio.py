"""Leading order of Ambrozio's inequality sum_i kappa_i (Lambda |S_i| - 4 pi) < 0
(quoted in arXiv:2611.32478 from Ambrozio 2017, Theorem C) for the solutions of Theorem 1.2:
Lambda = 3, cosmological horizon: kappa=1, area -> 4 pi; n black holes: kappa=1/(4m), area 16 pi m^2."""
import sympy as sp
m, n = sp.symbols('m n', positive=True)
expr = (3*4*sp.pi - 4*sp.pi) + n*(1/(4*m))*(3*16*sp.pi*m**2 - 4*sp.pi)
print(sp.expand(expr), '; limit of m*expr for m->0:', sp.limit(m*expr, m, 0))
# unstable horizon larger than all others together; Lambda |S| <= 4 pi for the small ones
print('16 pi m^2 n < 4 pi  <=>  m <', sp.solve(sp.Eq(16*m**2*n, 4), m))
