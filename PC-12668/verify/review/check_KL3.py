# Faster independent check of metric (4): coordinates (T, rho, x=cos^2 theta, phi, psi), rational functions only.
import sympy as sp
T, rho, x, ph, ps = sp.symbols('T rho x phi psi', positive=True)
import sys
k = sp.Rational(sys.argv[1])
p = k*x + (1 - x)/k
coords = [T, rho, x, ph, ps]
gd = [-(p**2/4)*rho**2, (p**2/4)/rho**2, p**2/(4*x*(1 - x)), x/(k**3*p), k**3*(1 - x)/p]
n = 5
g = sp.diag(*gd); gi = [sp.cancel(1/v) for v in gd]
C = sp.cancel
Gam = {}
for a in range(n):
    for b in range(n):
        for c in range(n):
            val = 0
            if a == b: val += sp.diff(gd[a], coords[c])
            if a == c: val += sp.diff(gd[a], coords[b])
            if b == c: val -= sp.diff(gd[b], coords[a])
            Gam[a, b, c] = C(gi[a]*val/2)
def Rup(a, b, c, d):
    e = sp.diff(Gam[a, b, d], coords[c]) - sp.diff(Gam[a, b, c], coords[d])
    e += sum(Gam[a, c, e_]*Gam[e_, b, d] - Gam[a, d, e_]*Gam[e_, b, c] for e_ in range(n))
    return C(e)
Rd = {}
for a in range(n):
    for b in range(n):
        for c in range(n):
            for d in range(c + 1, n):
                v = C(gd[a]*Rup(a, b, c, d))
                if v != 0:
                    Rd[a, b, c, d] = v; Rd[a, b, d, c] = -v
Ric = sp.zeros(n)
for b in range(n):
    for d in range(n):
        Ric[b, d] = C(sum(gi[a]*Rd.get((a, b, a, d), 0) for a in range(n)))
E = sp.sqrt(3)/4
I = C(2*E**2*gi[0]*gi[1])                      # F_{01}F^{01}*2
FF = sp.zeros(n); FF[0, 0] = C(E**2*gi[1]); FF[1, 1] = C(E**2*gi[0])   # F_{mu l}F_nu^l
EOM = [C(Ric[a, b] - 2*FF[a, b] + I*g[a, b]/3) for a in range(n) for b in range(n)]
print('I =', sp.factor(I), '; Einstein-Maxwell residuals all zero:', all(e == 0 for e in EOM))
sqrtg = (p**2/4)*sp.Rational(1, 2)            # sqrt(-g) in (x,phi,psi) coords: (p^2/4) * cos sin * |dtheta/dx| = p^2/8
Fup01 = C(E*gi[0]*gi[1])
maxw = [C(sp.diff(sqrtg*Fup01, coords[0])), C(sp.diff(sqrtg*Fup01, coords[1]))]
print('Maxwell residual (rho-independent density, x-independent):', maxw, C(sp.diff(sqrtg*Fup01, x)))
Rsc = C(sum(gi[a]*Ric[a, a] for a in range(n)))
Ric2 = C(sum((gi[a]*Ric[a, a])**2 for a in range(n)))
Riem2 = C(sum(v**2*gi[a]*gi[b]*gi[c]*gi[d] for (a, b, c, d), v in Rd.items()))
O6 = C(sum(v*(E*gi[a]*gi[b]*(1 if (a, b) == (0, 1) else -1 if (a, b) == (1, 0) else 0))
             *(E*gi[c]*gi[d]*(1 if (c, d) == (0, 1) else -1 if (c, d) == (1, 0) else 0)) for (a, b, c, d), v in Rd.items()))
print('R =', sp.factor(Rsc), ' Ric^2 =', sp.factor(Ric2))
avg = lambda f: sp.simplify(sp.integrate(sp.apart(C(f), x), (x, 0, 1)))
res = {nm: avg(p**2*O) for nm, O in (('R^2', Rsc**2), ('Ric^2', Ric2), ('Riem^2', Riem2), ('RFF', O6), ('I^2', I**2), ('1', 1))}
tt = sp.symbols('t', positive=True)
C2 = sp.cosh(2*tt); C4 = sp.cosh(4*tt); M = (1 + 2*C2 + 2*C4)/5
claims = {'R^2': 4*M, 'Ric^2': 44*M, 'Riem^2': 44 - 40*C2 + 72*C4, 'RFF': (72 + 144*C2 + 24*C4)/5, 'I^2': 36*M, '1': (1 + 2*C2)/3}
for nm in claims:
    ok = abs(sp.N(res[nm] - claims[nm].subs(tt, sp.log(k)), 30)) < 1e-20
    print('k =', k, nm, ': <p^2 O> =', sp.nsimplify(res[nm]), '| matches table at t=log k:', ok)
