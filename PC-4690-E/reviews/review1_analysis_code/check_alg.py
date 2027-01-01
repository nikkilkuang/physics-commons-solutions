import sympy as sp
t, mu, M0, u, e, c, k, L, a, T = sp.symbols('t mu M0 u epsilon c k L alpha T', positive=True)
# Lemma 2.1: explicit solution of u' = mu(u+u^2), u(0) = M0, its Taylor coefficients satisfy (n+1)u_{n+1} = mu(u_n + sum u_j u_{n-j})
U = M0*sp.exp(mu*t)/(1+M0-M0*sp.exp(mu*t)); assert sp.simplify(sp.diff(U, t)-mu*(U+U**2)) == 0 and U.subs(t, 0) == M0
co = [sp.simplify(sp.diff(U, t, n).subs(t, 0)/sp.factorial(n)) for n in range(6)]
assert all(sp.simplify((n+1)*co[n+1]-mu*(co[n]+sum(co[j]*co[n-j] for j in range(n+1)))) == 0 for n in range(5)); print('Lemma 2.1 majorant: ok')
# Section 5.2 exponent identity
g = c*(1+e); assert sp.expand(-c*e*(u-1)-c*(u-e)-(-g*(u-e)+c*e*(1-e))) == 0; print('exponent identity: ok')
# Lemma 2.3 algebra
r = 1-k*T; Lx = T/r; assert sp.simplify(1+k*Lx-1/r) == 0; Tk = L/(1+k*L); assert sp.simplify(1/Tk-(k+1/L)) == 0 and sp.simplify(1-k*Tk-1/(1+k*L)) == 0; print('Lemma 2.3 / Section 8 algebra: ok')
# v -> primitive of I'(w) = exp(-c e (w-1)) and concavity of log(u/e)-c(u-e)
w = sp.symbols('w', positive=True); assert sp.simplify(sp.integrate(sp.exp(-c*e*(w-1)), (w, 1, u))-(1-sp.exp(-c*e*(u-1)))/(c*e)) == 0; print('lower bound for I: ok')
# (4.2) against the equation tau y' + y(.-om)(1+y): modes |j| <= 3, coefficient by coefficient
tau, s, om, th = sp.symbols('tau s omega theta', positive=True); z = {j: sp.Symbol('z_%s%d' % ('m' if j < 0 else 'p', abs(j))) for j in (-3, -2, 2, 3)}; z[1] = z[-1] = sp.Integer(1); X = sp.Symbol('X')
wt = lambda j: sp.sqrt(s) if j % 2 else s; Y = {j: wt(j)*z[j] for j in z}
for q in range(-6, 7):
    if q == 0: continue
    direct = (sp.I*q*tau+sp.exp(-sp.I*q*om))*Y.get(q, 0)+sum(Y[j]*sp.exp(-sp.I*j*om)*Y[q-j] for j in Y if q-j in Y)
    H = (sp.I*q*tau+sp.exp(-sp.I*q*om))*z.get(q, 0)+sum((1 if j % 2 and (q-j) % 2 else s)*sp.exp(-sp.I*j*om)*z[j]*z[q-j] for j in z if q-j in z)
    assert sp.simplify(sp.expand(direct/wt(q)-H)) == 0
print('(4.2) = Fourier coefficient / sqrt(s) or s: ok')
z2 = (2-sp.I)/5; assert sp.simplify((2*sp.I+sp.exp(-sp.I*sp.pi))*z2+sp.exp(-sp.I*sp.pi/2)) == 0 and sp.I+sp.exp(-sp.I*sp.pi/2) == 0; print('(4.6): ok')
