"""Sec. 8: logarithms of R at zeroth order in the tide (exact, sympy).
(a) Hartle-Hawking: free energy of the thermal gas around the hole, -g (pi^2/90) T^4 int 4 pi r^2 dr (1-r_h/r)^(-2) (local temperature T/sqrt(1-r_h/r), T = 1/(4 pi r_h), hbar = 1; r >> r_h).
(b) Unruh: Killing energy of a radial flux of luminosity L between r_h and R:  L int dr/(1-r_h/r).
(c) change of (a), (b) when r_h -> r_h (1 + c r_h^4 T2), T2 = E_ij E_ij: a term r_h^3 T2 ln R appears, of the same form as eq. (3).
(d) Boulware: leading terms hbar (GM)^k / r^(k+1) with k >= 0; they vanish at large r, no term dr/r at order hbar/r_h."""
import sympy as sp
r, rh, L, g, c, T2, k = sp.symbols('r r_h L g c T2 k', positive=True)
def coeff_log(f, order=6):                   # coefficient of 1/r in the expansion for r >> r_h
    x = sp.Symbol('x', positive=True); s = sp.series(f.subs(r, 1/x), x, 0, order).removeO(); return sp.simplify(sp.expand(s).coeff(x, 1))
a = coeff_log(-g*sp.pi**2/90/(4*sp.pi*rh)**4*4*sp.pi*r**2/(1-rh/r)**2); b = coeff_log(L/(1-rh/r))
print('(a) thermal gas:   coefficient of ln R =', a); assert sp.simplify(a+g/(1440*sp.pi*rh)) == 0
print('(b) radial flux:   coefficient of ln R =', b); assert b == L*rh
kap = sp.Symbol('kappa_H', positive=True)
for n, f in (('(c) thermal gas', a), ('(c) radial flux', b.subs(L, kap/rh**2))):
    t = sp.series(f.subs(rh, rh*(1+c*rh**4*T2)), T2, 0, 2).removeO().expand().coeff(T2, 1); print(n+': change of the coefficient of T2 ln R under r_h -> r_h (1 + c r_h^4 T2):', sp.simplify(t)); assert sp.simplify(t/(c*rh**3)).free_symbols <= {g, kap}
E = [sp.integrate(r**(-j-2), r) for j in range(4)]; print('(d) vacuum, density ~ hbar (GM)^k/r^(k+2) in dr, k = 0..3:', E); assert all(not e.has(sp.log) for e in E)
