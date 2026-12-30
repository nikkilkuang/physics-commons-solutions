"""Checks the steps of Appendices A and B of solution.md (the text derives them by hand; this is a second check).
Part 1: the geometric identities for metrics N^2 dtau^2 + u^2 dr^2 + rho^2 Omega with ARBITRARY functions N, u, rho of (r, theta), against the
        Ricci tensor computed from Christoffel symbols (exact, not linearised).
Part 2: the first variations and the assembly of E_tautau, E_rr, E_rtheta for arbitrary f(r).
Part 3: the odd case: second fundamental form, Codazzi, div Lie_{*dY} Omega = (2 - L) *dY.
Part 4: the eliminations with f = 1 - 2/r.
Part 5: Appendix B, conformally flat metrics u^4|dx|^2 with lapse P/u for arbitrary functions u, P of x."""
import sympy as sp
t, r, th, ph, e, L = sp.symbols('tau r theta phi epsilon L'); X4 = (t, r, th, ph); d = sp.diff; ok = []
def check(name, z): z = sp.simplify(z); ok.append(z == 0); print(f'{name}: {"OK" if z == 0 else "FAILED " + str(z)[:200]}', flush=True)
def ricci(g, X):
    n = len(X); gi = g.inv(); G = [[[sum(gi[k, l]*(d(g[l, i], X[j]) + d(g[l, j], X[i]) - d(g[i, j], X[l])) for l in range(n))/2 for j in range(n)] for i in range(n)] for k in range(n)]
    return sp.Matrix(n, n, lambda i, j: sum(d(G[k][i][j], X[k]) - d(G[k][i][k], X[j]) + sum(G[k][k][l]*G[l][i][j] - G[k][j][l]*G[l][i][k] for l in range(n)) for k in range(n)))
# ---- Part 1
N, u, w = (sp.Function(n)(r, th) for n in ('N', 'u', 'w')); s = sp.sin(th); c = sp.cos(th)          # w stands for the warped radius rho
g = sp.diag(N**2, u**2, w**2, w**2*s**2); Ric = ricci(g, X4); R = sum(Ric[i, i]/g[i, i] for i in range(4)); Ein = Ric - R*g/2
h = g[1:, 1:]; Rh3 = ricci(h, X4[1:]); Rh = sum(Rh3[i, i]/h[i, i] for i in range(3)); S = g[2:, 2:]; RS2 = ricci(S, X4[2:]); RS = sum(RS2[i, i]/S[i, i] for i in range(2))
lapS = lambda F: d(s*d(F, th), th)/(s*w**2)                                                           # Laplacian of rho^2 Omega (conformal in dimension 2), F = F(theta)
k0, k1 = d(N, r)/(u*N), d(w, r)/(u*w)
check('Ein_tautau = -(1/2) N^2 R_h', Ein[0, 0] + N**2*Rh/2)
check('R_h = R_S - 6 k1^2 - 4 k1_r/u - 2 Lap_S u/u', Rh - (RS - 6*k1**2 - 4*d(k1, r)/u - 2*lapS(u)/u))
check('Ein(nu,nu) = 2 k0 k1 + k1^2 - R_S/2 + Lap_S N/N', Ein[1, 1]/u**2 - (2*k0*k1 + k1**2 - RS/2 + lapS(N)/N))
check('Ric(nu,X) = -X(k0+k1) - (k0-k1) X(log N)', Ric[1, 2]/u + d(k0 + k1, th) + (k0 - k1)*d(sp.log(N), th))
hessS = lambda F: (d(F, th, 2) - d(w, th)/w*d(F, th), (s*c + s**2*d(w, th)/w)*d(F, th))               # Hess of rho^2 Omega: thth and phph
tf = lambda a, b: a - b/s**2                                                                           # vanishes on multiples of Omega
check('trace-free part of Ric on TS^2 = that of -Hess_S N/N - Hess_S u/u', tf(Ric[2, 2], Ric[3, 3]) + tf(*hessS(N))/N + tf(*hessS(u))/u)
# ---- Part 2
f = sp.Function('f', positive=True)(r); A, B, J = (sp.Function(n)(r) for n in ('A', 'B', 'J')); Y = sp.Function('Y')(th); fp = d(f, r); red = lambda z: sp.simplify(sp.expand(z.doit()).subs(d(Y, th, 2), -c/s*d(Y, th) - L*Y))
lin = lambda F: red(d(F.subs({N: sp.sqrt(f*(1 + 2*e*A*Y)), u: sp.sqrt((1 + e*B*Y)/f), w: r*sp.sqrt(1 + e*J*Y)}).doit(), e).subs(e, 0))
sf = sp.sqrt(f)
check('delta k0', lin(k0) - sf*(d(A, r) - fp/(4*f)*B)*Y); check('delta k1', lin(k1) - sf*(d(J, r)/2 - B/(2*r))*Y); check('delta R_S', lin(RS) - (L - 2)/r**2*J*Y)
check('delta(Lap_S N/N)', lin(lapS(N)/N) + L/r**2*A*Y); check('delta(Lap_S u/u)', lin(lapS(u)/u) + L/(2*r**2)*B*Y)
Ett = f*d(J, r, 2) + (3*f/r + fp/2)*d(J, r) - (L - 2)/(2*r**2)*J - f/r*d(B, r) - (f/r**2 + fp/r + L/(2*r**2))*B
Err = 2*f/r*d(A, r) - L/r**2*A + (f/r + fp/2)*d(J, r) - (L - 2)/(2*r**2)*J - (f/r**2 + fp/r)*B
Ert = -d(A, r) + (1/r - fp/(2*f))*A + (1/(2*r) + fp/(4*f))*B - d(J, r)/2
check('-(1/2) delta R_h = E_tautau Y', -lin(RS - 6*k1**2 - 4*d(k1, r)/u - 2*lapS(u)/u)/2 - Ett*Y)
check('delta Ein(nu,nu) = E_rr Y', lin(2*k0*k1 + k1**2 - RS/2 + lapS(N)/N) - Err*Y)
check('delta Ric(nu,.)/sqrt f = E_rtheta dY', lin(-d(k0 + k1, th) - (k0 - k1)*d(sp.log(N), th))/sf - Ert*d(Y, th))
# ---- Part 3 (axisymmetric representative *dY = sin(theta) Y' dphi)
P = sp.Function('P')(r); om = s*d(Y, th); go = sp.Matrix([[f, 0, 0, 0], [0, 1/f + e**2*(P*om)**2/(r**2*s**2), 0, e*P*om], [0, 0, r**2, 0], [0, e*P*om, 0, r**2*s**2]])
beta = P*om/(r**2*s**2); nu = [0, sf, 0, -e*sf*beta]                                                   # unit normal, to first order in e also exactly
check('nu is a unit normal of r = const (exact)', sum((go[i, j]*nu[i]*nu[j]) for i in range(4) for j in range(4)) - 1); check('nu orthogonal to phi', sum(go[3, j]*nu[j] for j in range(4)))
lieg = lambda i, j: sum(nu[k]*d(go[i, j], X4[k]) + go[k, j]*d(nu[k], X4[i]) + go[i, k]*d(nu[k], X4[j]) for k in range(4))/2
Wtp = d(om, th) - 2*c/s*om                                                                             # (Lie_{*dY} Omega)_{theta phi}
check('delta A_(theta phi) = -(1/2) sqrt f P (Lie_{*dY} Omega)_(theta phi)', d(lieg(2, 3), e).subs(e, 0) + sf*P*Wtp/2)
check('delta A: other components on T(r = const) vanish', sum(sp.simplify(d(lieg(i, j), e).subs(e, 0))**2 for i, j in ((0, 0), (0, 2), (0, 3), (2, 2), (3, 3))))
check('div_Omega Lie_{*dY} Omega = (2-L) *dY', red(sp.simplify((d(s*Wtp, th)/s).doit().subs(d(Y, th, 3), d(-c/s*d(Y, th) - L*Y, th)))) - (2 - L)*om)
f0 = 1 - 2/r; at = lambda F: F.subs(f, f0).doit(); Rico = ricci(sp.Matrix(4, 4, lambda i, j: at(go[i, j])), X4)
z = d(Rico[1, 3], e).subs(e, 0).doit(); z = sp.expand(sp.simplify(z)); z = z.subs(d(Y, th, 3), d(-c/s*d(Y, th) - L*Y, th)).doit().subs(d(Y, th, 2), -c/s*d(Y, th) - L*Y)
check('D Ric(k)_(r phi) = (L-2)/(2 r^2) P *dY for f = 1 - 2/r', z - (L - 2)/(2*r**2)*P*om)
# ---- Part 4
q = lambda F: sp.simplify(F.subs(f, f0).doit()); F0, Fp = f0, d(f0, r)
Bb = sp.Function('B')(r); Jp = d(Bb, r) + Fp/F0*Bb; Jr = (r**2*Fp*d(Bb, r) + (L - 2*F0 + r**2*Fp**2/F0)*Bb)/(L - 2)
check('eliminations, l>=2: E_rtheta = 0', q(Ert.subs(A, -B/2).doit().subs(d(J, r), Jp)))
check('eliminations, l>=2: E_rr = 0', q(Err.subs(A, -B/2).doit().subs(d(J, r), Jp).subs(J, Jr)))
check('eliminations, l>=2: E_tautau = (r^2 f B\')\'/r^2 - (L/r^2 + f\'^2/f) B', q(Ett.subs(d(J, r, 2), d(Jp, r)).subs(d(J, r), Jp).subs(J, Jr)) - (d(r**2*F0*d(Bb, r), r)/r**2 - (L/r**2 + Fp**2/F0)*Bb))
B1 = (2*r*(r - 2)*d(A, r) - 2*(r - 3)*A)/(r - 1)
check('eliminations, l=1: E_rtheta = 0', q(Ert.subs({J: 0}).doit().subs(B, B1))); check('eliminations, l=1: E_rr', q(Err.subs({J: 0, L: 2}).doit().subs(B, B1)) + 2*((r - 2)*d(A, r) + 2*A)/(r**2*(r - 1)))
check('eliminations, l=0: E_tautau', q(Ett.subs({J: 0, L: 0}).doit()) + d((r - 2)*Bb, r)/r**2); check('eliminations, l=0: E_rr', q(Err.subs({J: 0, L: 0}).doit()) - (2*F0/r*d(A, r) - Bb/r**2))
# ---- Part 5
xs = sp.symbols('x1:4'); U = sp.Function('U', positive=True)(*xs); PP = sp.Function('P', positive=True)(*xs); dl = lambda F: [d(F, x) for x in xs]; dot = lambda a, b: sum(p*q for p, q in zip(a, b)); lap = lambda F: sum(d(F, x, 2) for x in xs)
aa, bb = dl(sp.log(U)), dl(sp.log(PP)); hU = U**4*sp.eye(3); Rc = ricci(hU, xs); NN = PP/U; hi = hU.inv(); kd = sp.eye(3)
hess = lambda F, i, j: d(F, xs[i], xs[j]) - sum(sum(hi[k, l]*(d(hU[l, i], xs[j]) + d(hU[l, j], xs[i]) - d(hU[i, j], xs[l])) for l in range(3))/2*d(F, xs[k]) for k in range(3))
for i, j in ((0, 0), (0, 1)):
    check(f'Appendix B: Ric_h, component {i}{j}', Rc[i, j] - (-2*d(U, xs[i], xs[j])/U + 6*aa[i]*aa[j] - 2*(lap(U)/U + dot(aa, aa))*kd[i, j]))
    check(f'Appendix B: Hess_h N/N, component {i}{j}', hess(NN, i, j)/NN - (d(PP, xs[i], xs[j])/PP - d(U, xs[i], xs[j])/U + 6*aa[i]*aa[j] - 3*(aa[i]*bb[j] + aa[j]*bb[i]) + 2*(dot(aa, bb) - dot(aa, aa))*kd[i, j]))
check('Appendix B: R_h', sum(Rc[i, i] for i in range(3))/U**4 + 8*lap(U)/U**5); check('Appendix B: Lap_h N/N', sum(hess(NN, i, i) for i in range(3))/U**4/NN - (lap(PP)/PP - lap(U)/U)/U**4)
Phi = 1 + dot(xs, xs)/4; check('Appendix B: 3 + 4 Phi^(5/2) Lap Phi^(-1/2) = 0', 3 + 4*Phi**sp.Rational(5, 2)*lap(Phi**sp.Rational(-1, 2)))
print('ALL STEPS OF APPENDICES A AND B:', 'OK' if all(ok) else 'FAILED')
