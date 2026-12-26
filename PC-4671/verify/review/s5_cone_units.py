"""Reviewer script: check the run's right-ordered representation of the full (unequal) cone operator,
I_{n+1} = sum a_{jp} Y^j P^p, Y = G d/dz, P = n^2 + d/dz G d/dz   (solution.md lines 426-437),
against an independent computation of E'_{g0}[r^m f(z)] from (2) with generic f and symbolic m.
This is the cone part of the 'four units' structure (24) used in (25)-(27)."""
import sys; sys.path.insert(0, '.')
from sympy import symbols, Function, Matrix, diff, expand, simplify, Rational, together, cancel, Derivative
import s2_corner_operator as M

r, w, z = M.r, M.w, M.z
a0, dd = M.a0, M.dd
m = symbols('m')
f = Function('f')
Gz = (1 - z**2) * (a0 + dd * z)
U0 = M.U0_matrix(Gz)
phi = r**m * f(w / r)
H1 = Matrix([[diff(phi, r, 2), diff(phi, r, w)], [diff(phi, r, w), diff(phi, w, 2)]])
U = M.series_U(U0, H1, 1)
E1 = M.E_series(U, 1)[1]
lhs = expand(simplify(E1.subs(w, z * r) / r**(m - 4)))
# table operator
n = m - 1
G = Gz; d1 = diff(G, z); h = diff(G, z, 2); c = diff(G, z, 3)
def P(F): return expand(n**2 * F + diff(G * diff(F, z), z))
def Y(F): return expand(G * diff(F, z))
a = {(0, 0): n**4 * ((h - 1)**2 / 2 - c * d1) + 2 * n**2 * (h - 1 - c * d1) / 3,
     (0, 1): n**2 * (14 * c * d1 - 3 * h**2 - h + 4) / 3,
     (0, 2): h**2 / 2 - 3 * c * d1 + 5 * n**2 * (h - 1) / 3,
     (0, 3): -h, (0, 4): Rational(1, 2),
     (1, 0): -c * n**2 / 3, (1, 1): 10 * c * n**2 / 3, (1, 2): -3 * c}
Pp = [f(z)]
for p in range(4):
    Pp.append(P(Pp[-1]))
rhs = 0
for (j, p), coef in a.items():
    term = Pp[p]
    for _ in range(j):
        term = Y(term)
    rhs += coef * term
diffr = expand(lhs - expand(rhs))
# compare derivative by derivative
ok = True
for i in range(0, 9):
    ci = diffr.coeff(Derivative(f(z), (z, i))) if i > 0 else None
for i in range(8, -1, -1):
    D = Derivative(f(z), (z, i)) if i > 0 else f(z)
    ci = expand(diffr.coeff(D))
    diffr = expand(diffr - ci * D)
    print(f"coefficient of f^({i}) in lhs - table: {simplify(ci)}")
    ok &= simplify(ci) == 0
print("remaining:", simplify(diffr))
print("TABLE MATCHES INDEPENDENT LINEARIZATION:", ok and simplify(diffr) == 0)
