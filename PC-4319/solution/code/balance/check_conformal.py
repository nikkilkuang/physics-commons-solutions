"""Exact check of the formulas printed in Lemma 5.2(c) of solution.md.  Usage: python3 check_conformal.py PART, PART = 1..5
All quantities depend only on 2-jets at a point, so u, P, H are replaced by quadratic polynomials with SYMBOLIC coefficients
and everything is evaluated at x = 0; each identity becomes an exact identity of rational functions of the jet variables.
(1) Ein+3g for N^2 dtau^2 + u^4 |dx|^2, P = N u, arbitrary jets of u, P: both conformal formulas.
(2) g_0 (u = Phi^(-1/2), P = N_0 Phi^(-1/2)) gives zero.
(3) phi psi F_ij = 2 mu_+ mu_- [ (H-c) H_ij - 3 H_i H_j + delta_ij |grad H|^2 ] for harmonic H.
(4) (Ein+3g)_tautau / N^2 = 3 (1-psi^-4) - 4 psi^-5 Phi grad psi . grad Phi  at an arbitrary point of the ball.
(5) the one-centre bracket vanishes."""
import sys, itertools, sympy as sp
part = sys.argv[1]
x = sp.symbols('x1:4', real=True); zero = {s: 0 for s in x}
def jet(n, harmonic=False):
    c0 = sp.Symbol(n + '0', positive=True); c1 = sp.symbols(n + '_1:4', real=True)
    c2 = {(i, j): sp.Symbol(f'{n}_{i+1}{j+1}', real=True) for i in range(3) for j in range(i, 3)}
    if harmonic: c2[(2, 2)] = -c2[(0, 0)] - c2[(1, 1)]
    return c0 + sum(a*b for a, b in zip(c1, x)) + sum((sp.Rational(1, 2) if i == j else 1)*c*x[i]*x[j] for (i, j), c in c2.items())
at0 = lambda e: e.subs(zero); gr = lambda F: [sp.diff(F, s) for s in x]; dot = lambda a, b: sum(p*q for p, q in zip(a, b)); lap = lambda F: sum(sp.diff(F, s, 2) for s in x)
is0 = lambda e: sp.numer(sp.together(e)).expand() == 0
def spatial(u, P, lam=3):
    a = [d/u for d in gr(u)]; b = [d/P for d in gr(P)]
    return [[-(sp.diff(u, x[i], x[j])/u + sp.diff(P, x[i], x[j])/P) + 3*(a[i]*b[j] + a[j]*b[i]) + (lap(u)/u + lap(P)/P - 2*dot(a, b) + lam*u**4 if i == j else 0) for j in range(3)] for i in range(3)]
if part == '1':
    u, P = jet('u'), jet('P'); N2 = (P/u)**2; g = [N2, u**4, u**4, u**4]; X = (None,) + x; n = range(4)
    d = lambda e, i: sp.Integer(0) if i == 0 else sp.diff(e, X[i])
    dg = [[d(g[a], i) for i in n] for a in n]                                  # dg[a][i] = d_i g_aa
    Ga = [[[(( dg[k][i] if k == j else 0) + (dg[k][j] if k == i else 0) - (dg[i][k] if i == j else 0))/(2*g[k]) for j in n] for i in n] for k in n]
    G0 = [[[at0(e) if e != 0 else sp.Integer(0) for e in row] for row in m] for m in Ga]
    D = lambda k, i, j, l: at0(d(Ga[k][i][j], l)) if Ga[k][i][j] != 0 else sp.Integer(0)
    Ric = {(i, j): sum(D(k, i, j, k) - D(k, i, k, j) + sum(G0[k][k][l]*G0[l][i][j] - G0[k][j][l]*G0[l][i][k] for l in n) for k in n) for i in n for j in n if i <= j}
    g0 = [at0(e) for e in g]; R = sum(Ric[i, i]/g0[i] for i in n)
    E = lambda i, j: Ric[min(i, j), max(i, j)] - (g0[i]*(R/2 - 3) if i == j else 0)
    T = spatial(u, P); ok = all(is0(E(i+1, j+1) - at0(T[i][j])) for i in range(3) for j in range(i, 3)) and is0(E(0, 0) - at0(N2*(3 + 4*lap(u)/u**5))) and all(is0(E(0, i)) for i in (1, 2, 3))
    print('(1) conformal formulas for arbitrary jets of u, P:', 'OK' if ok else 'FAILED')
if part == '2':
    rr = dot(x, x); Phi = 1 + rr/4; h = sp.Rational(-1, 2); N0 = (1 - rr/4)/Phi
    ok = all(sp.simplify(e) == 0 for row in spatial(Phi**h, N0*Phi**h) for e in row) and sp.simplify(3 + 4*lap(Phi**h)*Phi**sp.Rational(5, 2)) == 0
    print('(2) de Sitter solves both equations:', 'OK' if ok else 'FAILED')
if part in '35':
    br = lambda H, c: [[(H - c)*sp.diff(H, x[i], x[j]) - 3*sp.diff(H, x[i])*sp.diff(H, x[j]) + (dot(gr(H), gr(H)) if i == j else 0) for j in range(3)] for i in range(3)]
if part == '3':
    H = jet('H', True); mu, c = sp.symbols('mu c', positive=True); mp, mm = mu/(1 - mu*c), mu/(1 + mu*c); psi, phi = 1 + mp*H, 1 - mm*H
    F, B = spatial(psi, phi, 0), br(H, c); print('(3) formula for F, arbitrary harmonic jet:', 'OK' if all(is0(at0(phi*psi*F[i][j] - 2*mp*mm*B[i][j])) for i in range(3) for j in range(3)) else 'FAILED')
if part == '4':
    # point (p1,p2,p3) of the ball: Phi = 1+|p+x|^2/4; powers of Phi handled through q = Phi^(-1/2), using dPhi^(-1/2) formulas
    p = sp.symbols('p1:4', real=True); q = sp.Symbol('q', positive=True); psi = jet('s', True); Phi = 1 + sum((a + b)**2 for a, b in zip(p, x))/4
    U = psi*Phi**sp.Rational(-1, 2); e = 3 + 4*lap(U)/U**5 - (3*(1 - psi**-4) - 4*psi**-5*Phi*dot(gr(psi), gr(Phi)))
    print('(4) formula for E_tautau at an arbitrary point:', 'OK' if sp.simplify(at0(e)) == 0 else 'FAILED')
if part == '5':
    Ha = 1/(2*sp.sqrt(dot(x, x))); print('(5) one-centre bracket vanishes:', 'OK' if all(sp.simplify(e) == 0 for row in br(Ha, 0) for e in row) else 'FAILED')
