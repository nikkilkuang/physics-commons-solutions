"""Flux at infinity of the explicit extreme Kerr-Newman map (used in [A 8.1, (F5)], hence in [A 13.4]; see map.md).

The slice t = const of extreme Kerr-Newman has q = (Sigma/r^2)(dr^2 + r^2 dtheta^2), b^2 = P sin^2(theta)/Sigma with r = |x| the coordinate of (8.1),
so exp(2U) = r^2 Sigma/P and exp(2 alpha) = Sigma^2/P.  Claims: U = -m/r + O(r^-2), alpha = -a^2 sin^2(theta)/(2 r^2) + O(r^-3), and the flux of
X = 4 dU - 2 d alpha + 2 alpha d log rho through |x| = r tends to 16 pi m.
Run: python3 check_f5_flux.py     (about 2 s)
"""
import sympy as sp
m, a, e, X = sp.symbols('m a epsilon X', positive=True)      # epsilon = 1/r, X = cos(theta)
r = 1/e; rt = r + m
Sig = rt**2 + a**2*X**2; P = (rt**2 + a**2)**2 - a**2*r**2*(1 - X**2)
U = sp.log(sp.simplify(r**2*Sig/P))/2; al = sp.log(sp.simplify(Sig**2/P))/2
serU = sp.series(U, e, 0, 3).removeO(); serA = sp.series(al, e, 0, 4).removeO()
ok = []
def chk(name, c): ok.append(bool(c)); print(("PASS " if c else "FAIL ") + name)
chk("U = -m/r + O(r^-2)", sp.simplify(serU.coeff(e, 0)) == 0 and sp.simplify(serU.coeff(e, 1) + m) == 0)
chk("alpha = -a^2 sin^2/(2 r^2) + O(r^-3)", all(sp.simplify(serA.coeff(e, k)) == 0 for k in (0, 1)) and sp.simplify(serA.coeff(e, 2) + a**2*(1 - X**2)/2) == 0)
# r-component of X times r^2: d/dr = -e^2 d/de, and (d log rho)_r = 1/r
Xr = 4*(-e**2)*sp.diff(U, e) - 2*(-e**2)*sp.diff(al, e) + 2*al*e
lim = sp.limit(sp.simplify(Xr/e**2), e, 0)
flux = 2*sp.pi*sp.integrate(sp.simplify(lim), (X, -1, 1))
chk(f"flux through |x| = r tends to {sp.simplify(flux)} = 16 pi m", sp.simplify(flux - 16*sp.pi*m) == 0)
print("ALL PASS" if all(ok) else "SOME FAILED")
