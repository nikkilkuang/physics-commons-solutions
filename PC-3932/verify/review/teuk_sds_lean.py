# Lean independent check of (G1) at a=0 (Schwarzschild-de Sitter, Lambda=3*lam).
# Static axisymmetric l=2 polar perturbation in Regge-Wheeler gauge; linearized Ric = Lambda g;
# U = r^4 * dPsi4 with BGL (1.6) tetrad at a=0; test the stationary axisymmetric s=-2 operator.
import sympy as sp

t, r, th, ph = sp.symbols('t r theta phi')
M, lam, eps = sp.symbols('M lam epsilon')
X = [t, r, th, ph]
f = 1 - 2*M/r - lam*r**2
H0, H2, K = [sp.Function(n)(r) for n in ('H0', 'H2', 'K')]
c = sp.cos(th); s = sp.sin(th)
P = (3*c**2 - 1)/2
g0 = sp.diag(-f, 1/f, r**2, r**2*s**2)
h = sp.diag(f*H0*P, H2*P/f, r**2*K*P, r**2*s**2*K*P)
g0i = g0.inv()
g = g0 + eps*h
gi = g0i - eps*g0i*h*g0i

def tr1(e):
    e = sp.expand(e)
    return e.coeff(eps, 0) + eps*e.coeff(eps, 1)

Gam = [[[tr1(sum(gi[a, d]*(sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b]) - sp.diff(g[b, cc], X[d])) for d in range(4))/2)
         for cc in range(4)] for b in range(4)] for a in range(4)]

def Rup(a, b, cc, d):
    e = sp.diff(Gam[a][b][d], X[cc]) - sp.diff(Gam[a][b][cc], X[d])
    e += sum(Gam[a][cc][k]*Gam[k][b][d] - Gam[a][d][k]*Gam[k][b][cc] for k in range(4))
    return tr1(e)

# Ricci R_bd = R^a_{bad}
Ric = sp.zeros(4)
for b in range(4):
    for d in range(b, 4):
        Ric[b, d] = tr1(sum(Rup(a, b, a, d) for a in range(4)))
        Ric[d, b] = Ric[b, d]
Lam = 3*lam
E = (Ric - Lam*g).applyfunc(tr1)
E0 = E.applyfunc(lambda e: sp.simplify(e.coeff(eps, 0)))
print('background Einstein residual zero:', all(e == 0 for e in E0))
E1 = E.applyfunc(lambda e: sp.simplify(e.coeff(eps, 1)))

# Lowered Riemann components needed: R_{a b c d} with a,c in {t,r}, b,d in {th,ph}
def Rdn(a, b, cc, d):
    return tr1(sum(g[a, k]*Rup(k, b, cc, d) for k in range(4)))

Delta = r**2*f
nvec = {0: sp.Rational(1, 2), 1: -Delta/(2*r**2)}
mbar = {2: 1/(sp.sqrt(2)*r), 3: -sp.I/(sp.sqrt(2)*r*s)}
psi4 = 0
for a, na in nvec.items():
    for cc, nc in nvec.items():
        for b, mb in mbar.items():
            for d, md in mbar.items():
                psi4 += na*mb*nc*md*Rdn(a, b, cc, d)
psi4 = sp.expand(psi4)
print('background Riemann psi4:', sp.simplify(psi4.coeff(eps, 0)))
U = sp.simplify(r**4*psi4.coeff(eps, 1))
print('U (on-shell psi4 = Riemann part) =', sp.factor(U))

# Print linearized Einstein equations (angular dependence factored)
for i in range(4):
    for j in range(i, 4):
        if E1[i, j] != 0:
            print('E1[%d,%d] =' % (i, j), sp.factor(E1[i, j]))

# Reduction: from the theta-theta minus phi-phi/sin^2 combination get H2=H0.
comb = sp.simplify(E1[2, 2] - E1[3, 3]/s**2)
print('trace-free angular combination:', sp.factor(comb))
Ucur = U.subs(H2, H0).doit()
E1r = E1.applyfunc(lambda e: sp.simplify(e.subs(H2, H0).doit()))
# r-theta equation gives K' in terms of H0', H0
Krt = sp.solve(sp.simplify(E1r[1, 2]/sp.diff(P, th)), sp.diff(K, r))
print('Kprime =', Krt)
Kp = sp.simplify(Krt[0])
# t-t equation (divided by P) gives a relation; use it to get H0'' etc.
eq_tt = sp.simplify((E1r[0, 0]/P).subs(sp.diff(K, r, 2), sp.diff(Kp, r)).subs(sp.diff(K, r), Kp))
eq_rr = sp.simplify((E1r[1, 1]/P).subs(sp.diff(K, r, 2), sp.diff(Kp, r)).subs(sp.diff(K, r), Kp))
eq_th = sp.simplify(((E1r[2, 2] + E1r[3, 3]/s**2)).subs(sp.diff(K, r, 2), sp.diff(Kp, r)).subs(sp.diff(K, r), Kp))
print('eq_tt:', sp.factor(eq_tt))
print('eq_rr:', sp.factor(eq_rr))
H0pp = sp.solve(eq_tt, sp.diff(H0, r, 2))
print('H0pp from tt:', H0pp)

def reduce(expr):
    # replace derivatives of K by Kp recursively and H0 derivatives >=2 by H0pp recursively
    rules_done = False
    for _ in range(12):
        expr = expr.doit()
        new = expr
        for n in range(6, 1, -1):
            new = new.subs(sp.diff(K, r, n), sp.diff(Kp, r, n-1))
        new = new.subs(sp.diff(K, r), Kp)
        if H0pp:
            for n in range(6, 2, -1):
                new = new.subs(sp.diff(H0, r, n), sp.diff(H0pp[0], r, n-2))
            new = new.subs(sp.diff(H0, r, 2), H0pp[0])
        new = sp.expand(new)
        if new == expr:
            break
        expr = new
    return sp.simplify(expr)

if H0pp:
    print('eq_rr reduced (should be 0 or a constraint):', sp.factor(reduce(eq_rr)))
    print('eq_th reduced:', sp.factor(reduce(eq_th)))
    Delta = r**2*f
    def teuk(Uexpr, sign):
        V = 4*sp.cot(th)**2 + 2 + sign*6*lam*r**2
        return -Delta**2*sp.diff(sp.diff(Uexpr, r)/Delta, r) - sp.diff(s*sp.diff(Uexpr, th), th)/s + V*Uexpr
    for sign in (1, -1):
        T = reduce(teuk(Ucur, sign))
        print('Teukolsky residual with sign %+d of 6 lam r^2 term:' % sign, sp.factor(T))
