"""Symbolic check of the centre identities used in the remark on the necessity of asymptotic flatness.

Near the regular centre Gamma = {u=v} (coordinates with r(u,u)=0) expand
    r   = (v-u) * a(u,v),    phi = phi(u,v) smooth,
and impose the wave equation d_u d_v (r phi) = (d_u d_v r) phi, i.e.
    r phi_uv + r_u phi_v + r_v phi_u = 0,
together with r_uv = r * k(u,v) (k smooth; true because m = O(r^3)).
We check on Gamma, with psi(u) = phi(u,u):
    phi_v = phi_u = psi'/2,
    d_u beta = d_v alpha = psi',  d_v beta = d_u alpha = 0,
    F_3 := phi_u d_v beta - phi_v d_u beta = -psi'^2/2,
    F_1 := d_v^2 (r phi) - (d_v lambda) phi = lambda psi'.
"""
import sys
import sympy as sp

h, u = sp.symbols('h u')           # v = u + h
# Taylor coefficients in h at fixed u, as functions of u
N = 4
a = [sp.Function(f'a{i}')(u) for i in range(N)]
p = [sp.Function(f'p{i}')(u) for i in range(N)]
# f(u,v) = F(u,h), h=v-u : d_v = d_h, d_u = d_u|_h - d_h
R = h*sum(a[i]*h**i for i in range(N))
P = sum(p[i]*h**i for i in range(N))
dv = lambda F: sp.diff(F, h)
du = lambda F: sp.diff(F, u) - sp.diff(F, h)
wave = sp.expand(R*du(dv(P)) + du(R)*dv(P) + dv(R)*du(P))
ruv = sp.expand(du(dv(R)))
# r_uv = O(h): coefficient of h^0 vanishes -> relation for a1
c0 = ruv.coeff(h, 0)
sol_a1 = sp.solve(c0, a[1])[0]
print('a1 =', sol_a1)
w0 = wave.coeff(h, 0)
sol_p1 = sp.solve(w0, p[1])[0]
print('p1 =', sp.simplify(sol_p1), ' (= psi\'/2 expected)')
def sub(expr):
    expr = expr.subs(p[1], sol_p1).doit()
    expr = expr.subs(a[1], sol_a1).doit()
    return expr
w1 = sub(wave).expand().coeff(h, 1)
sol_p2 = sp.solve(w1, p[2])[0]
def sub2(expr):
    expr = expr.subs(p[2], sol_p2).doit()
    return sub(expr)
lam, nu = dv(R), du(R)
alpha = dv(R*P)/lam
beta = du(R*P)/nu
at0 = lambda e: sp.simplify(sub2(sp.series(sp.together(e), h, 0, 1).removeO()).subs(h, 0).doit())
psi1 = sp.diff(p[0], u)
res = {
 'phi_v - psi\'/2': at0(dv(P)) - psi1/2,
 'phi_u - psi\'/2': at0(du(P)) - psi1/2,
 'd_v beta': at0(dv(beta)),
 'd_u alpha': at0(du(alpha)),
 'd_u beta - psi\'': at0(du(beta)) - psi1,
 'd_v alpha - psi\'': at0(dv(alpha)) - psi1,
 'F3 + psi\'^2/2': at0(du(P)*dv(beta) - dv(P)*du(beta)) + psi1**2/2,
 'F1 - lambda psi\'': at0(dv(dv(R*P)) - dv(lam)*P) - a[0]*psi1,
}
ok = True
for k, e in res.items():
    e = sp.simplify(e)
    ok &= (e == 0)
    print(f'{k:22s} -> {e}')
print('ALL OK' if ok else 'FAILED'); sys.exit(0 if ok else 1)
